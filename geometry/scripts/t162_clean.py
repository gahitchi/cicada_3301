"""T162 re-run with the typesetting artifact removed: drop the first rune of each line (shown to follow greedy character wrap exactly,
t166_col0_truncation.py) and the last rune (conditioned on fitting). Same 755 tilings, 1,000 permutations among the kept runes."""
import sys, numpy as np, json
sys.path.insert(0, '/mnt/project-files/geometry/scripts')
from geolib import *
from multiprocessing import Pool
M = (C > 0) & (CE > 0); v0 = REAL[M]
CL = {}
for lk, L in (('page-line', LINE), ('global-line', GLINE)):
    for a in range(1, 33):
        for b in range(1, 13):
            if (a == 1 and b == 1) or (lk == 'global-line' and b == 1): continue
            CL[f'c%{a} {lk}%{b}'] = np.unique(keyof(C % a, L % b)[M], return_inverse=True)[1]
def st(v): return np.array([pair_rate(v, c) for c in CL.values()])
def job(s): return st(np.random.default_rng(s).permutation(v0))
if __name__ == '__main__':
    real = st(v0)
    with Pool(4) as p: nul = np.array(p.map(job, range(5000, 6000)))
    mu, sd = nul.mean(0), nul.std(0, ddof=1); z = (real - mu) / sd; mz = ((nul - mu) / sd).max(1)
    k = list(CL); top = np.argsort(-z)[:8]
    print('family max z', round(z.max(), 2), 'P', (1 + (mz >= z.max()).sum()) / 1001, 'null 95%', round(np.quantile(mz, .95), 2))
    for i in top: print(k[i], round(z[i], 2))
    json.dump(dict(max_z=float(z.max()), p=float((1 + (mz >= z.max()).sum()) / 1001), top=[(k[i], float(z[i])) for i in top]),
              open('/mnt/project-files/geometry/results/t162_clean.json', 'w'), indent=1)
