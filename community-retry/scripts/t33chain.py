"""T33 chain form, corrected: u=(dc-1) mod 28 has a non-uniform marginal (dc=0 and dc=28 both map to 27),
so d = u[i+T] - a*u[i] is tested against the independence expectation (convolution of the two marginals)."""
import numpy as np, json, sys
from scipy.stats import chi2 as CHI
from crlib import *
def scan(x, m=28, Tmax=6000):
    n = len(x); f = np.bincount(x, minlength=m) / n; A = np.arange(1, m); top = []
    for T in range(1, Tmax + 1):
        X = x[T:]; Y = x[:n - T]; N = n - T
        fx = np.bincount(X, minlength=m) / N; fy = np.bincount(Y, minlength=m) / N
        for a in A:
            d = (X - a * Y) % m; h = np.bincount(d, minlength=m)
            e = np.zeros(m)
            for y in range(m): e[(np.arange(m) - a * y) % m] += fx * fy[y]
            e *= N; k = e > 0
            ch = ((h[k] - e[k]) ** 2 / e[k]).sum(); df = k.sum() - 1
            if T == 1: continue  # lag 1 carries the known doublet deficit
            top.append((CHI.sf(ch, df), T, int(a)))
    top.sort(); return {'cells': len(top), 'bar_p': 0.01 / len(top), 'min_p': top[0][0], 'pass': bool(top[0][0] < 0.01 / len(top)), 'top5': top[:5]}
c, _, _ = load_lp2(); out = {}
for nm, x in [('real', c)] + [(f'null{s}', null_stream(len(c), seed=200 + s)) for s in range(2)]:
    out[nm] = scan((np.diff(x) - 1) % 28); print(nm, out[nm], flush=True)
json.dump(out, open('../results/t33_chain_fixed.json', 'w'), indent=1, default=float)
