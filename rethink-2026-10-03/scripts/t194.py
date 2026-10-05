"""T194: per-rune affine cipher with two key draws per rune (c = a*p + b or a*(p+b), a in 1..28), book-seeded generators.
Part A: key from the generator's first unit, reseeded at T120's 61 starts. Part B: after the T193 whole-text shuffle offsets, start rune 0.
python3 t194.py real | control J | null K      (PREREG_T194_two_draws_per_rune.md)"""
import sys, json, ctypes, random, time, numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/rethink-2026-10-03/scripts')
import t193 as T
B = T.B
B.lib = ctypes.CDLL(T.HERE + 'scripts/libbsp194.so'); B.lib.decode.restype = ctypes.c_float; B.lib.decodeA.restype = ctypes.c_float
ST = np.array(B.STARTS, dtype=np.int32); LN = np.array([B.window_len(s) for s in B.STARTS], dtype=np.int32)
ST0 = np.array([0], dtype=np.int32); LN0 = np.array([300], dtype=np.int32)


def init(ct): B.setup(ct)


def run_one(W, offs, st, ln, P, best, out, fam, sd, part):
    maps = np.array([p[0] for p in P], dtype=np.int32); cfs = np.array([p[1] for p in P], dtype=np.int32); cms = np.array([p[2] for p in P], dtype=np.int32)
    hits = np.zeros(8 * 2000, dtype=np.float32); b = ctypes.c_float(-99); offs = np.array(offs, dtype=np.int32)
    nh = B.lib.sweepA(W.ctypes.data_as(ctypes.c_void_p), offs.ctypes.data_as(ctypes.c_void_p), len(offs), maps.ctypes.data_as(ctypes.c_void_p),
                      cfs.ctypes.data_as(ctypes.c_void_p), cms.ctypes.data_as(ctypes.c_void_p), len(P), st.ctypes.data_as(ctypes.c_void_p),
                      ln.ctypes.data_as(ctypes.c_void_p), len(st), ctypes.c_float(T.ABANDON), ctypes.c_float(T.WORC), ctypes.c_float(T.THR),
                      hits.ctypes.data_as(ctypes.c_void_p), 2000, ctypes.byref(b))
    for h in hits[:8 * nh].reshape(-1, 8):
        out.append(dict(score=float(h[0]), uni=float(h[1]), orc=float(h[2]), off=int(offs[int(h[3])]), start=int(st[int(h[4])]), variant=int(h[5]),
                        prog=list(P[int(h[6])]), fam=fam, part=part, seed=sd if not isinstance(sd, tuple) else 'str:' + sd[1]))
    return max(best, b.value), len(offs) * len(P) * len(st) * 8


def work(job):
    fam, seeds = job; P = T.PROGS[fam]; best = -99.0; out = []; nc = 0
    for sd in seeds:
        w = B.init_words(fam, sd)
        if w is None: continue
        W = T.raw(fam, w)
        best, n1 = run_one(W, [0], ST, LN, P, best, out, fam, sd, 'A')
        best, n2 = run_one(W, T.offsets(fam, W), ST0, LN0, P, best, out, fam, sd, 'B'); nc += n1 + n2
    return best, out, nc


def search(ct, J=None, procs=4):
    t0 = time.time(); best = -99.0; hits = []; nc = 0
    with Pool(procs, initializer=init, initargs=(ct,)) as pool:
        for b, o, n in pool.imap_unordered(work, J or T.jobs()):
            best = max(best, b); hits += o; nc += n
    hits.sort(key=lambda h: -h['score'])
    return dict(best=best, n_candidates=nc, n_hits=len(hits), top=hits[:50], seconds=round(time.time() - t0))


def encryptA(prog, v, W, pl, ext):
    m, cf, cm = prog; pl = np.asarray(pl, dtype=np.int8); c = np.zeros(len(pl), dtype=np.int8)
    B.lib.encryptA(m, cf, cm, v, ctypes.c_double(0.8), W.ctypes.data_as(ctypes.c_void_p), pl.ctypes.data_as(ctypes.c_void_p), len(pl),
                   ext.ctypes.data_as(ctypes.c_void_p), c.ctypes.data_as(ctypes.c_void_p))
    return c


if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'real':
        r = search(B.REAL); json.dump(r, open(T.HERE + 'results/t194_real.json', 'w'), indent=1)
        print('REAL best %.3f candidates %d hits %d %ds' % (r['best'], r['n_candidates'], r['n_hits'], r['seconds']), flush=True)
    elif what == 'null':
        k = int(sys.argv[2]); r = search(T.surrogate(k)); r['top'] = r['top'][:3]
        json.dump(r, open(T.HERE + 'results/t194_null_%02d.json' % k, 'w'), indent=1)
        print('NULL %d best %.3f %ds' % (k, r['best'], r['seconds']), flush=True)
    elif what == 'control':
        j = int(sys.argv[2]); rng = random.Random(9400 + j); fam = T.FAMS[j % len(T.FAMS)]
        pool = [('str', s) for s in T.STRS] if fam == 'py2' else ([('str', s) for s in T.STRS] + T.NUMS if fam == 'py3' else T.NUMS)
        seed = rng.choice(pool); prog = rng.choice(T.PROGS[fam]); v = rng.randrange(8)
        W = T.raw(fam, B.init_words(fam, seed)); part = 'A' if j % 2 == 0 else 'B'
        if part == 'A': st = rng.choice(B.STARTS); O = 0
        else: st = 0; O = rng.choice(T.offsets(fam, W))
        pl = B.plain_aligned(st, 300, rng); ext = np.array([rng.random() for _ in range(320)])
        c = encryptA(prog, v, np.ascontiguousarray(W[O:]), pl, ext)
        ct = B.REAL.copy(); ct[st:st + 300] = c
        r = search(ct, J=[(fam, [seed] + rng.sample(pool, 20))]); top = r['top'][0] if r['top'] else None
        tseed = seed if not isinstance(seed, tuple) else 'str:' + seed[1]
        ok = bool(top and top['seed'] == tseed and top['off'] == O and top['start'] == st and top['variant'] == v and top['prog'][0] == prog[0])
        json.dump(dict(fam=fam, seed=tseed, prog=list(prog), variant=v, off=O, start=st, top=r['top'][:3], passed=ok),
                  open(T.HERE + 'results/t194_control_%02d.json' % j, 'w'), indent=1)
        print('CONTROL %d %s part %s off %d start %d v %d prog %s -> %s score %.3f %s' % (j, fam, part, O, st, v, prog,
              (top['seed'], top['off'], top['start'], top['variant']) if top else None, top['score'] if top else -99, 'PASS' if ok else 'FAIL'), flush=True)
