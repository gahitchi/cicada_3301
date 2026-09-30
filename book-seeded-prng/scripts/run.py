"""T120 search driver.  python3 run.py real | null K | control J
real: the pre-registered seed list on the real LP2 stream.  null K: same search on surrogate ciphertext K (i.i.d. key + collision redraw q=0.8 on
held-out Holmes letter-level text with the real word lengths).  control J: a planted literal-program ciphertext at a random start, seed from the list."""
import sys, json, ctypes, random, time, numpy as np
from multiprocessing import Pool
sys.path.insert(0, '.'); import bsplib as B
SEEDS = json.load(open('../results/seeds.json'))
NUMS = [int(x) for x in SEEDS['numbers']]; STRS = list(SEEDS['strings'])
ABANDON, THR, WORC = -0.3, -0.35, 1.0
ST = np.array(B.STARTS, dtype=np.int32); LN = np.array([B.window_len(s) for s in B.STARTS], dtype=np.int32)
PROGS = {f: B.programs(f) for f in B.FAM}
def jobs_for(fams=None):
    J = []
    for fam in (fams or B.FAM):
        seeds = list(NUMS) + ([('str', s) for s in STRS] if fam in ('py3', 'py2') else [])
        if fam == 'py2': seeds = [('str', s) for s in STRS]                 # py2 int seeding == py3 int seeding; its map is in py3's list
        for a in range(0, len(seeds), 500): J.append((fam, seeds[a:a+500]))
    return J
_CT = [None]
def init(ct): _CT[0] = ct; B.setup(ct)
def work(job):
    fam, seeds = job; P = PROGS[fam]
    maps = np.array([p[0] for p in P], dtype=np.int32); cfs = np.array([p[1] for p in P], dtype=np.int32); cms = np.array([p[2] for p in P], dtype=np.int32)
    hits = np.zeros(7 * 2000, dtype=np.float32); best = -99.0; out = []
    for sd in seeds:
        w = B.init_words(fam, sd)
        if w is None: continue
        W = B.raw(fam, w); b = ctypes.c_float(-99)
        nh = B.lib.sweep_seed(W.ctypes.data_as(ctypes.c_void_p), maps.ctypes.data_as(ctypes.c_void_p), cfs.ctypes.data_as(ctypes.c_void_p),
                              cms.ctypes.data_as(ctypes.c_void_p), len(P), ST.ctypes.data_as(ctypes.c_void_p), LN.ctypes.data_as(ctypes.c_void_p), len(ST),
                              ctypes.c_float(ABANDON), ctypes.c_float(WORC), ctypes.c_float(THR), hits.ctypes.data_as(ctypes.c_void_p), 2000, ctypes.byref(b))
        best = max(best, b.value)
        for h in hits[:7 * nh].reshape(-1, 7):
            out.append(dict(score=float(h[0]), uni=float(h[1]), orc=float(h[2]), norc=int(h[3]), start=int(ST[int(h[4])]), mode=int(h[5]),
                            prog=list(P[int(h[6])]), fam=fam, seed=sd if not isinstance(sd, tuple) else 'str:' + sd[1]))
    return best, out, len(seeds) * len(P) * len(ST) * 3
def search(ct, fams=None, procs=4):
    t0 = time.time(); best = -99.0; hits = []; ncand = 0
    with Pool(procs, initializer=init, initargs=(ct,)) as pool:
        for b, o, n in pool.imap_unordered(work, jobs_for(fams)):
            best = max(best, b); hits += o; ncand += n
    hits.sort(key=lambda h: -h['score'])
    return dict(best=best, n_candidates=ncand, n_hits=len(hits), top=hits[:100], seconds=round(time.time() - t0))
def surrogate(k):
    rng = random.Random(1000 + k); pl = B.plain_aligned(0, B.N, rng)
    c = np.zeros(B.N, dtype=np.int8); prev = -1
    for i, p in enumerate(pl):
        while True:
            x = (int(p) + rng.randrange(29)) % 29
            if x != prev or rng.random() > 0.8: break
        c[i] = x; prev = x
    return c
def full_decode(h, ct):
    B.setup(ct); fam = h['fam']; sd = h['seed']; sd = ('str', sd[4:]) if isinstance(sd, str) else sd
    d = B.decode(tuple(h['prog']), h['mode'], B.raw(fam, B.init_words(fam, sd)), h['start'], 300)
    return d
if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'real':
        r = search(B.REAL); json.dump(r, open('../results/real.json', 'w'), indent=1)
        print('REAL best %.3f  candidates %d  hits %d  %ds' % (r['best'], r['n_candidates'], r['n_hits'], r['seconds']))
    elif what == 'null':
        k = int(sys.argv[2]); r = search(surrogate(k)); r['top'] = r['top'][:5]
        json.dump(r, open('../results/null_%03d.json' % k, 'w'), indent=1)
        print('NULL %d best %.3f candidates %d hits %d %ds' % (k, r['best'], r['n_candidates'], r['n_hits'], r['seconds']), flush=True)
    elif what == 'control':
        j = int(sys.argv[2]); rng = random.Random(5000 + j)
        fam = list(B.FAM)[j % len(B.FAM)]
        pool = [('str', s) for s in STRS] if fam == 'py2' else ([('str', s) for s in STRS] + NUMS if fam == 'py3' else NUMS)
        seed = rng.choice(pool); prog = rng.choice(PROGS[fam]); mode = rng.randrange(3); st = rng.choice(B.STARTS)
        ct, pl = B.plant_aligned(fam, seed, prog, mode, st, rng=rng, digraph=rng.random() < 0.3)
        r = search(ct, fams=[fam]); top = r['top'][0] if r['top'] else None
        truth = dict(fam=fam, seed=seed if not isinstance(seed, tuple) else 'str:' + seed[1], prog=list(prog), mode=mode, start=st)
        ok = bool(top and all(top[k] == truth[k] for k in ('fam', 'seed', 'mode', 'start')) and top['prog'][2] == prog[2] and top['prog'][0] == prog[0])
        json.dump(dict(truth=truth, top=r['top'][:5], best=r['best'], passed=ok), open('../results/control_%02d.json' % j, 'w'), indent=1)
        print('CONTROL %d %s %s prog %s mode %d start %d -> top %s score %.3f  %s' % (j, fam, truth['seed'] if len(str(truth['seed'])) < 40 else str(truth['seed'])[:40],
              prog, mode, st, (top['fam'], str(top['seed'])[:30], top['prog'], top['mode'], top['start']) if top else None, top['score'] if top else -99, 'PASS' if ok else 'FAIL'), flush=True)
