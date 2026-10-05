"""T185 (2026-10-02): 32-bit-seeded Mersenne Twister (Python 3/2, Ruby, PHP 7, PHP 5) plus glibc random() and MSVC rand(), reseeded at each of
the 9 LP2 red-heading starts; first 11-13 key draws must reproduce a T183 heading crib (31,823) under the exact collision rule (0-2 redraws,
coin models cm0-cm3, 3 signs). Survivors are decoded 300 runes; pass = score > 0.00 and full crib (same rule as T183).
Usage: python3 t185.py controls | time KIND | run | verify"""
import sys, os, json, time, ctypes, random, glob
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/book-seeded-prng/scripts')
import bsplib as B
OUT = '/mnt/project-files/image-key/t185/'
L = ctypes.CDLL('/mnt/project-files/image-key/scripts/libt185.so')
C = json.load(open('/mnt/project-files/image-key/t183/cribs.json'))
HEADS = sorted(int(a) for a in C)
KINDS = {0: [('py3', p) for p in B.programs('py3')] + [('ruby', p) for p in B.programs('ruby') if p[0] == 6],
         1: [('php7', p) for p in B.programs('php7')] + [('rubyg', p) for p in B.programs('rubyg')],
         2: [('php5', p) for p in B.programs('php5')], 3: [('glibc', p) for p in B.programs('glibc')], 4: [('msvc', p) for p in B.programs('msvc')]}
def kfn(mode, c, p): return (c - p) % 29 if mode == 0 else ((p - c) % 29 if mode == 1 else (c + p) % 29)
def build(ct):
    byk, byv, kv, vs, term, roots, meta = [], [], [], [], [], [], []
    def new(k, v):
        byk.append([-1] * 29); byv.append([-1] * 29); kv.append(k); vs.append(v); term.append(-1); return len(kv) - 1
    gid = 0; cribs = []
    for at in HEADS:
        d = C[str(at)]; n = d['n']; c = [int(x) for x in ct[at:at + n]]; prev0 = int(ct[at - 1]) if at > 0 else -1
        for mode in range(3):
            r = new(-1, -1); roots.append(r); meta.append((at, mode))
            for j, (txt, runes) in enumerate(d['cribs']):
                node = r
                for i, p in enumerate(runes):
                    k = kfn(mode, c[i], p); pv = prev0 if i == 0 else c[i - 1]; v = kfn(mode, pv, p) if pv >= 0 else -1
                    ch = byk[node][k]
                    if ch < 0:
                        ch = new(k, v); byk[node][k] = ch
                        if v >= 0: byv[node][v] = ch
                    node = ch
                if mode == 0: cribs.append((at, txt))
                term[node] = gid + j
        gid += len(d['cribs'])
    # BFS renumbering so shallow trie levels sit together in cache
    order = list(roots); seen = set(order); q = 0
    while q < len(order):
        u = order[q]; q += 1
        for ch in byk[u]:
            if ch >= 0 and ch not in seen: seen.add(ch); order.append(ch)
    nid = {o: i for i, o in enumerate(order)}; rm = lambda x: nid[x] if x >= 0 else -1
    byk = [[rm(x) for x in byk[o]] for o in order]; byv = [[rm(x) for x in byv[o]] for o in order]
    kv = [kv[o] for o in order]; vs = [vs[o] for o in order]; term = [term[o] for o in order]; roots = [nid[r] for r in roots]
    A = lambda x: np.ascontiguousarray(np.array(x, dtype=np.int32).ravel())
    arrs = [A(byk), A(byv), A(kv), A(vs), A(term), A(roots)]
    L.t185_set(len(kv), *[a.ctypes.data_as(ctypes.c_void_p) for a in arrs], len(roots))
    return arrs, meta, cribs
STATE = {}
def setup(ct=None):
    ct = B.REAL if ct is None else ct
    STATE['arrs'], STATE['meta'], STATE['cribs'] = build(ct)
def sweep(kind, lo, hi, cap=200000):
    P = [p for _, p in KINDS[kind]]; a = lambda i: np.array([p[i] for p in P], dtype=np.int32)
    maps, cfs, cms = a(0), a(1), a(2); hits = np.zeros(6 * cap, dtype=np.int32)
    nh = L.t185_range(kind, ctypes.c_uint32(lo), ctypes.c_uint32(hi), maps.ctypes.data_as(ctypes.c_void_p), cfs.ctypes.data_as(ctypes.c_void_p),
                      cms.ctypes.data_as(ctypes.c_void_p), len(P), hits.ctypes.data_as(ctypes.c_void_p), cap)
    out = []
    for h in hits[:6 * min(nh, cap)].reshape(-1, 6):
        fam, prog = KINDS[kind][h[1]]; at, mode = STATE['meta'][h[2]]
        out.append(dict(seed=int(np.uint32(h[0])), fam=fam, prog=list(prog), at=at, mode=mode, crib=STATE['cribs'][h[3]][1], events=int(h[4])))
    return out, nh
def verify(h, ct=None):
    B.setup(ct); W = B.raw(h['fam'], B.init_words(h['fam'], h['seed']))
    d = B.decode(tuple(h['prog']), h['mode'], W, h['at'], 300)
    return dict(h, score=d['score'], plain=B.lat(d['plain'][:60]))
def plant(rng, kind):
    fam, prog = rng.choice(KINDS[kind]); at = rng.choice(HEADS); txt, runes = rng.choice(C[str(at)]['cribs']); mode = rng.randrange(3)
    seed = rng.randrange(1 << 32)
    for _ in range(1000):
        pl = B.plain_aligned(at, 300, rng).copy(); pl[:len(runes)] = runes
        W = B.raw(fam, B.init_words(fam, seed)); ext = np.array([rng.random() for _ in range(320)])
        c, used = B.encrypt(prog, mode, W, pl, 0.8, ext)
        ct = B.REAL.copy(); ct[at:at + 300] = c
        if at > 0: ct[at - 1] = (int(c[0]) + 1) % 29
        return ct, dict(seed=seed, fam=fam, prog=list(prog), at=at, mode=mode, crib=txt)
def controls():
    rng = random.Random(185); res = []
    for kind in KINDS:
        for rep in range(4):
            ct, tr = plant(rng, kind); setup(ct)
            lo = max(0, tr['seed'] - 5000); hits, nh = sweep(kind, lo, min(1 << 32, lo + 10000))
            good = [verify(h, ct) for h in hits if h['seed'] == tr['seed'] and h['prog'] == tr['prog'] and h['at'] == tr['at'] and h['mode'] == tr['mode']]
            ok = any(g['score'] > 0.0 for g in good)
            res.append(dict(tr, kind=kind, n_hits_window=nh, found=len(good), passed=ok, score=good[0]['score'] if good else None))
            print('CONTROL', kind, tr, 'hits in 10k window', nh, 'found', len(good), 'PASS' if ok else 'FAIL', good and round(good[0]['score'], 3), flush=True)
    json.dump(res, open(OUT + 'controls.json', 'w'), indent=1); print('controls %d/%d' % (sum(r['passed'] for r in res), len(res)))
CH = 1 << 24
def _init(): setup()
def _job(item):
    kind, lo = item; fn = OUT + 'chunks/k%d_%08x.json' % (kind, lo)
    if os.path.exists(fn): return kind, lo, json.load(open(fn))['nh']
    t = time.time(); hits, nh = sweep(kind, lo, lo + CH)
    json.dump(dict(kind=kind, lo=lo, nh=nh, secs=time.time() - t, hits=hits), open(fn + '.tmp', 'w')); os.replace(fn + '.tmp', fn)
    return kind, lo, nh
def run(kinds):
    os.makedirs(OUT + 'chunks', exist_ok=True); items = [(k, lo) for k in kinds for lo in range(0, 1 << 32, CH)]
    t = time.time()
    with Pool(4, initializer=_init) as pool:
        for i, (k, lo, nh) in enumerate(pool.imap_unordered(_job, items)):
            if i % 16 == 0: print('  %d/%d chunks %.0fs (kind %d lo %08x nh %d)' % (i + 1, len(items), time.time() - t, k, lo, nh), flush=True)
def verify_all():
    setup(); hits = []
    for f in sorted(glob.glob(OUT + 'chunks/*.json')): hits += json.load(open(f))['hits']
    V = [verify(h) for h in hits]; V.sort(key=lambda h: -h['score'])
    passed = [v for v in V if v['score'] > 0.0]
    json.dump(dict(n_chunks=len(glob.glob(OUT + 'chunks/*.json')), n_crib_hits=len(V), passed=passed, top=V[:30]), open(OUT + 'real.json', 'w'), indent=1)
    print('chunks', len(glob.glob(OUT + 'chunks/*.json')), 'crib hits', len(V), 'passed', len(passed), 'best', V[0]['score'] if V else None)
    for v in V[:10]: print(v)
if __name__ == '__main__':
    a = sys.argv[1]
    if a == 'controls': controls()
    elif a == 'time':
        setup(); k = int(sys.argv[2]); t = time.time(); h, nh = sweep(k, 1 << 30, (1 << 30) + 200000); dt = time.time() - t
        print('kind', k, 'seeds/s %.0f' % (200000 / dt), 'full 2^32 on 4 cores: %.1f min' % ((1 << 32) / (200000 / dt) / 4 / 60), 'hits', nh)
    elif a == 'run': run([int(x) for x in sys.argv[2].split(',')])
    elif a == 'verify': verify_all()
