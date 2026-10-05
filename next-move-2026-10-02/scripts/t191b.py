import sys, json, numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/next-move-2026-10-02/scripts')
import t191 as K
T = K.T
NAMED = 'DIVINITY FIRFUMFERENFE CIRCUMFERENCE INSTAR PARABLE KOAN PILGRIM PRIMES TOTIENT CICADA LIBERPRIMUS INSTRUCTION WISDOM EMERGENCE SHED DEATH SELF DIVINE CONSUMPTION ENLIGHTENMENT'.split()
RMAX = {'text': 60, 'page': 30, 'clause': 12}
def rail(n, k):
    """printed[j] = plain[o[j]]: plaintext written in zigzag over k rails, read rail by rail"""
    cyc = 2 * (k - 1); rr = [min(i % cyc, cyc - i % cyc) for i in range(n)]
    return np.array(sorted(range(n), key=lambda i: (rr[i], i)))
def perms(n, unit):
    for k in range(2, RMAX[unit] + 1):
        if k < n: yield f'rail{k}', rail(n, k)
    for a in NAMED:
        for b in NAMED:
            ra, _ = K.ranks(a, 'lat'); rb, _ = K.ranks(b, 'lat')
            o1 = K.colorder(n, ra); o2 = K.colorder(n, rb); yield f'dbl_{a}_{b}', o1[o2]
def family(x):
    res = {}
    for unit, gs in T.UNITS.items():
        cand = {}
        for g in gs:
            n = len(g)
            if n < 3: continue
            for nm, o in perms(n, unit):
                for inv in (0, 1):
                    key = f'{unit}:{nm}:{"inv" if inv else "fwd"}'
                    cand.setdefault(key, np.arange(len(x)).copy())
                    cand[key][g] = g[np.argsort(o)] if not inv else g[o]
        for k, order in cand.items(): res[k] = T.score(x[order])
    return res
def _null(s): return T.zmax(family(T.shuffled(T.X, s)))[0]
if __name__ == '__main__':
    sc = np.array([T.score(T.shuffled(T.X, 10000 + i)) for i in range(1000)]); T.NULL_MU, T.NULL_SD = sc.mean(0), sc.std(0)
    e = np.array([t for t in T.chunks(T.corp['emerson'], 2896)[5] if t != T.B])[:len(T.X)]
    y = e.copy()
    for g in T.UNITS['page']:
        if len(g) >= 3: y[g] = e[g][rail(len(g), 7)]
    c1 = T.zmax(family(y))[:2]
    o = K.colorder(len(e), K.ranks('DIVINITY', 'lat')[0])[K.colorder(len(e), K.ranks('CIRCUMFERENCE', 'lat')[0])]
    c2 = T.zmax(family(e[o]))[:2]
    print('controls', c1, c2, flush=True)
    m, best, z, names = T.zmax(family(T.X))
    with Pool(4) as p: nl = p.map(_null, range(50))
    out = dict(controls=[c1, c2], n=len(names), real_max=m, real_best=best, null_max_mean=float(np.mean(nl)), null_max_sd=float(np.std(nl)),
               null_max_max=float(max(nl)), P=float((1 + sum(v >= m for v in nl)) / 51))
    print(json.dumps(out)); json.dump(out, open(K.OUT + 't191b.json', 'w'), indent=1)
