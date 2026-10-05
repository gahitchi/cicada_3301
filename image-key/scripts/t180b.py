"""T180b: the LP2 drawings read as a literal pad (binary raster at 5 resolutions; packed bits row/col-major; per-row/col ink counts; fwd/rev),
decoded with the T130 engine (exact collision rule, 3 coin models, byte/word maps, 61 starts, 3 signs, order-free score + IoC stage).
Usage: python3 t180b.py controls | real | nulls K"""
import sys, os, json, ctypes, random, time, numpy as np
from PIL import Image
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/cipher-design/scripts'); import cdz as Z
B = Z.B; OUT = '/mnt/project-files/image-key/'
DR = [d for d in json.load(open(OUT + 'results/drawings.json')) if d['img'] != 73]
SCALES = (400, 300, 150, 96, 72)
def streams():
    S = {}
    for d in DR:
        m0 = np.asarray(Image.open(OUT + 'crops/%s.png' % d['name'])) < 128
        for dpi in SCALES:
            if dpi == 400: m = m0
            else:
                h = max(1, round(m0.shape[0] * dpi / 400)); w = max(1, round(m0.shape[1] * dpi / 400))
                m = np.asarray(Image.fromarray(m0.astype(np.uint8) * 255).resize((w, h), Image.BOX)) >= 128
            for order, mm in (('row', m), ('col', m.T)):
                bits = np.packbits(mm.reshape(-1)).tobytes()
                cnt = mm.sum(axis=1).astype('>u4').tobytes()
                for kind, raw in (('bits', bits), ('count', cnt)):
                    for dirn in ('fwd', 'rev'):
                        r = raw if dirn == 'fwd' else (raw[::-1] if kind == 'bits' else np.frombuffer(raw, '>u4')[::-1].astype('>u4').tobytes())
                        S['%s|%d|%s|%s|%s' % (d['name'], dpi, order, kind, dirn)] = r
    return S
def progs_for(kind):
    if kind == 'bits': return Z._P
    idx = [i for i, p in enumerate(Z.PROGS) if p[0] == 'wbe']
    return {'wbe': Z._P['wbe']}
def sweep(name, raw):
    kind = name.split('|')[3]; best = ctypes.c_float(-9); bio = ctypes.c_float(0); ns = ctypes.c_long(0); hits = []; H = np.zeros(5 * 64, np.float32)
    for u, (idx, maps, cfs, cms) in progs_for(kind).items():
        W = np.ascontiguousarray(Z.units(raw, u))
        if len(W) < 340: continue
        nh = Z.lib.sweep_stream(W.ctypes.data_as(ctypes.c_void_p), len(W), maps.ctypes.data_as(ctypes.c_void_p), cfs.ctypes.data_as(ctypes.c_void_p),
                                cms.ctypes.data_as(ctypes.c_void_p), len(idx), Z.STARTS.ctypes.data_as(ctypes.c_void_p), len(Z.STARTS), Z.NRUN,
                                ctypes.c_float(Z.A40), Z.P40, Z.P100, ctypes.c_float(Z.THR), ctypes.c_float(Z.ITHR), H.ctypes.data_as(ctypes.c_void_p), 64,
                                ctypes.byref(best), ctypes.byref(bio), ctypes.byref(ns))
        for h in H[:5 * nh].reshape(-1, 5):
            hits.append(dict(score=float(h[0]), ioc=float(h[1]), start=int(Z.STARTS[int(h[2])]), sign=int(h[3]), prog=Z.PROGS[idx[int(h[4])]], stream=name))
    return best.value, bio.value, hits
_S = {}
def init(ct):
    Z.setup(ct); _S.update(streams())
def work(names):
    b, bi, H, n = -9, 0, [], 0
    for nm in names:
        x, xi, h = sweep(nm, _S[nm]); H += h
        if x > b: b, bk = x, nm
        if xi > bi: bi, bik = xi, nm
        n += 1
    return b, bk, bi, bik, H, n
def search(ct, procs=4):
    names = sorted(streams()); chunks = [names[i::procs * 4] for i in range(procs * 4)]
    with Pool(procs, initializer=init, initargs=(ct,)) as p: R = p.map(work, chunks)
    b = max(R, key=lambda r: r[0]); bi = max(R, key=lambda r: r[2]); H = sum((r[4] for r in R), [])
    H.sort(key=lambda h: -h['score'])
    return dict(n_streams=sum(r[5] for r in R), best=b[0], best_stream=b[1], bestioc=bi[2], bestioc_stream=bi[3], n_hits=len(H), top=H[:50], at=[(h['start'], h['score'], h['ioc'], h['stream']) for h in H])
def surrogate(k):
    rng = random.Random(18000 + k); pl = B.plain_aligned(0, B.N, rng); c = np.zeros(B.N, np.int8); prev = -1
    for i, p in enumerate(pl):
        while True:
            x = (int(p) + rng.randrange(29)) % 29
            if x != prev or rng.random() > 0.8: break
        c[i] = x; prev = x
    return c
def plant(raw, prog, sign, pl, rng):
    u, m, cf, cm = prog; W = np.ascontiguousarray(Z.units(raw, u)); Z.lib.set_keylimit(len(W))
    pl = np.asarray(pl, np.int8); c = np.zeros(len(pl), np.int8); ext = np.array([rng.random() for _ in range(len(pl) + 10)])
    used = Z.lib.encrypt(m, cf, cm, sign, ctypes.c_double(0.8), W.ctypes.data_as(ctypes.c_void_p), pl.ctypes.data_as(ctypes.c_void_p), len(pl),
                         ext.ctypes.data_as(ctypes.c_void_p), c.ctypes.data_as(ctypes.c_void_p))
    Z.lib.set_keylimit(6000); assert used > 0
    return c
if __name__ == '__main__':
    cmd = sys.argv[1]; t = time.time()
    if cmd == 'real':
        r = search(B.REAL); r['sec'] = round(time.time() - t); r.pop('at'); json.dump(r, open(OUT + 'results/t180b_real.json', 'w'), indent=1)
        print('real', r['n_streams'], 'best %.3f %s ioc %.3f %s hits %d' % (r['best'], r['best_stream'], r['bestioc'], r['bestioc_stream'], r['n_hits']), r['sec'], 's')
    elif cmd == 'nulls':
        res = []
        for k in range(int(sys.argv[2])):
            r = search(surrogate(k)); res.append(dict(k=k, best=r['best'], bestioc=r['bestioc'], n_hits=r['n_hits']))
            print('null', k, round(r['best'], 3), round(r['bestioc'], 3), r['n_hits'], flush=True)
        json.dump(res, open(OUT + 'results/t180b_nulls.json', 'w'), indent=1)
    elif cmd == 'controls':
        S = streams(); names = sorted(n for n in S if n.split('|')[3] == 'bits' and len(S[n]) >= 1400); rng = random.Random(180); res = []
        for j, kind in enumerate(['plain', 'plain', 'ana', 'sub', 'plain', 'sub+ana']):
            nm = rng.choice(names); prog = rng.choice(Z.PROGS); sign = rng.randrange(3); st = int(rng.choice(B.STARTS))
            pl = B.plain_aligned(st, Z.NRUN, rng, digraph=bool(j % 2)); pl = Z.transform(pl, st, kind, rng)
            c = plant(S[nm], prog, sign, pl, rng); ct = B.REAL.copy(); ct[st:st + Z.NRUN] = c
            r = search(ct); top = r['top'][0] if r['top'] else None
            topi = max(r['top'], key=lambda h: h['ioc']) if r['top'] else None
            same = [a for a in r['at'] if a[0] == st and (a[1] > Z.THR or a[2] >= Z.ITHR)]; other = [a for a in r['at'] if a[0] != st and (a[1] > Z.THR or a[2] >= Z.ITHR)]
            ok = bool(same) and any(a[3] == nm for a in same)
            res.append(dict(n_pass_at_start=len(same), n_pass_elsewhere=len(other), kind=kind, stream=nm, prog=prog, sign=sign, start=st, best=r['best'], bestioc=r['bestioc'], top=top, pass_=ok))
            print('control', j, kind, nm, prog, sign, st, 'pass' if ok else 'FAIL', 'hits at start', len(same), 'elsewhere', len(other), round(r['best'], 3), round(r['bestioc'], 3), top and top['stream'], flush=True)
        json.dump(res, open(OUT + 'results/t180b_controls.json', 'w'), indent=1)
    elif cmd == 'count':
        S = streams(); print(len(S), sum(len(v) for v in S.values()))
