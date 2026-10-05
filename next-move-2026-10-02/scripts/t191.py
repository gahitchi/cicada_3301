import sys, json, numpy as np, pandas as pd
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/lp2-structure/scripts'); sys.path.insert(0, '/mnt/project-files/cipher-fingerprint/scripts')
import t175 as T
from fplib import runes_of
OUT = '/mnt/project-files/next-move-2026-10-02/results/'
w = pd.read_csv(T.ROOT + 'atomic/words.csv'); sw = w[w.solved].plain_latin.dropna().astype(str)
KW = sorted(set(x for x in sw if 3 <= len(x) <= 20 and x.isalpha()) | set('DIVINITY FIRFUMFERENFE CIRCUMFERENCE INSTAR PARABLE KOAN PILGRIM PRIMES TOTIENT CICADA LIBERPRIMUS INSTRUCTION WISDOM EMERGENCE SHED DEATH SELF DIVINE CONSUMPTION ENLIGHTENMENT'.split()))
def ranks(kw, mode):
    key = list(kw) if mode == 'lat' else runes_of(kw)
    return np.argsort(np.argsort(key, kind='stable'), kind='stable'), len(key)
KEYS = []
for kw in KW:
    for mode in ('lat', 'gp'):
        r, m = ranks(kw, mode)
        if m >= 2: KEYS.append((kw, mode, tuple(r)))
KEYS = sorted(set(KEYS), key=lambda k: (k[2], k[0]))
uniq = {}
for kw, mode, r in KEYS: uniq.setdefault(r, f'{kw}/{mode}')   # identical column orders give identical tests
def colorder(n, r):
    """plaintext written in rows of width m, read out column by column in rank order: printed[j] = plain[o[j]]"""
    m = len(r); colseq = np.argsort(r)
    return np.array([row * m + c for c in colseq for row in range(-(-n // m)) if row * m + c < n])
def family(x):
    res = {}
    for unit, gs in T.UNITS.items():
        for r, nm in uniq.items():
            for inv in (0, 1):
                order = np.arange(len(x))
                for g in gs:
                    n = len(g)
                    if n < 3: continue
                    o = colorder(n, r)
                    # plaintext[o[j]] = printed[j]  ->  plaintext = printed[argsort(o)]
                    order[g] = g[np.argsort(o)] if not inv else g[o]
                res[f'{unit}:{nm}:{"inv" if inv else "fwd"}'] = T.score(x[order])
    return res
def _null(seed): return family(T.shuffled(T.X, seed))
if __name__ == '__main__':
    sc = np.array([T.score(T.shuffled(T.X, 10000 + i)) for i in range(1000)]); T.NULL_MU, T.NULL_SD = sc.mean(0), sc.std(0)
    print('distinct column orders', len(uniq), 'keywords', len(KW), flush=True)
    mode = sys.argv[1]; out = {}
    if mode == 'controls':
        e = np.array([t for t in T.chunks(T.corp['emerson'], 2896)[5] if t != T.B])[:len(T.X)]
        def plant(unit, kw):
            r, _ = ranks(kw, 'lat'); y = e.copy()
            for g in T.UNITS[unit]:
                if len(g) < 3: continue
                o = colorder(len(g), r); y[g] = e[g][o]
            return y
        for nm, (unit, kw) in {'page_DIVINITY': ('page', 'DIVINITY'), 'text_CIRCUMFERENCE': ('text', 'CIRCUMFERENCE'), 'clause_WISDOM': ('clause', 'WISDOM')}.items():
            m, best, _, _ = T.zmax(family(plant(unit, kw))); out[nm] = (m, best); print(nm, round(m, 2), best, flush=True)
    else:
        m, best, z, names = T.zmax(family(T.X))
        with Pool(4) as p: nl = [T.zmax(r)[0] for r in p.map(_null, range(50))]
        top = sorted([(float(z[i, j]), names[i] + (' fwd' if j == 0 else ' bwd')) for i in range(len(names)) for j in range(2)], reverse=True)[:10]
        out = dict(n=len(names), real_max=m, real_best=best, top10=top, null_max_mean=float(np.mean(nl)), null_max_sd=float(np.std(nl)),
                   null_max_max=float(max(nl)), P=float((1 + sum(v >= m for v in nl)) / 51))
        print(json.dumps(out, indent=1))
    json.dump(out, open(OUT + f't191_{mode}.json', 'w'), indent=1)
