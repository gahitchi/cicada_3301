"""T91 runner: fit q, generate copies, store feature arrays. usage: run_t91.py [copies] [pools...]"""
import sys, json, random, os, time, zlib
import numpy as np
from multiprocessing import Pool
import fplib as F, gen
OUT = F.HERE + '/results/matrix'
os.makedirs(OUT, exist_ok=True)
TARGET = float((F.REAL[1:] == F.REAL[:-1]).mean() * 29)
_pools = {}
def getpool(n):
    if n not in _pools: _pools[n] = F.pool(n)
    return _pools[n]
def dbl(c): return float((c[1:] == c[:-1]).mean() * 29)
def fitq(name, by, seed):
    if gen.REG[name][2] is None: return None
    rng = random.Random(seed)
    lo, hi = 0.0, 1.0
    hv = np.mean([dbl(gen.make(name, F.plaintext(by, rng), rng, 1.0)) for _ in range(2)])
    if hv > TARGET: return 1.0
    for _ in range(8):
        m = (lo + hi) / 2
        v = np.mean([dbl(gen.make(name, F.plaintext(by, rng), rng, m)) for _ in range(2)])
        if v > TARGET: lo = m
        else: hi = m
    return (lo + hi) / 2
def job(args):
    name, pool, copies = args
    fn = OUT + '/%s__%s.json' % (name.replace(' ', '_').replace('/', '-'), pool)
    if os.path.exists(fn): return name, pool, 'cached'
    by = getpool(pool); seed = zlib.crc32((name + pool).encode())
    q = fitq(name, by, seed)
    rng = random.Random(seed + 1); feats = []
    for _ in range(copies):
        c = gen.make(name, F.plaintext(by, rng), rng, q or 0.0); feats.append(F.features(c))
    keys = list(feats[0].keys())
    json.dump({'name': name, 'pool': pool, 'q': q, 'copies': copies, 'features': {k: [f[k] for f in feats] for k in keys}}, open(fn, 'w'))
    return name, pool, q
if __name__ == '__main__':
    copies = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    pools = sys.argv[2:] or ['pp', 'lp']
    jobs = [(n, p, copies) for p in pools for n in gen.REG]
    t = time.time()
    with Pool(4) as P:
        for i, r in enumerate(P.imap_unordered(job, jobs)):
            print(i, r, round(time.time() - t), flush=True)
