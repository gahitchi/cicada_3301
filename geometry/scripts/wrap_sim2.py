"""Band-wise wrap simulation: column-parity chi2 in column bands, real vs greedy-wrap re-typesetting of random ciphertext."""
import numpy as np, sys
sys.path.insert(0, '/mnt/project-files/geometry/scripts')
from wrap_sim import *
BANDS = [(0, 1), (2, 7), (8, 15), (16, 40), (2, 40)]
def chib(v, col):
    out = []
    for lo, hi in BANDS:
        m = (col >= lo) & (col <= hi); l = col[m] % 2
        t = np.bincount(l * 29 + v[m], minlength=58).reshape(2, 29).astype(float); e = t.sum(0) * t.sum(1)[:, None] / t.sum(); k = e > 0
        out.append(((t - e)[k] ** 2 / e[k]).sum())
    return np.array(out)
def sim2(rng):
    v = np.zeros(N, int); v[0] = rng.integers(29)
    for i in range(1, N):
        x = rng.integers(29)
        while x == v[i - 1] and rng.random() < 0.81: x = rng.integers(29)
        v[i] = x
    col = np.zeros(N, int); s = 0; cur = 0; c = 0
    for L in Fp.WORDLENS:
        ww = w[v[s:s + L]].sum(); need = ww + (SEP if cur > 0 else 0)
        if cur > 0 and cur + need > WMAX: cur = 0; c = 0; need = ww
        col[s:s + L] = c + np.arange(L); c += L; cur += need; s += L
    return chib(v, col)
rng = np.random.default_rng(12)
real = chib(REAL, C)
S = np.array([sim2(rng) for _ in range(300)])
for b, r, col in zip(BANDS, real, S.T):
    print(b, 'real', round(r, 1), 'sim mean', round(col.mean(), 1), '95%', round(np.quantile(col, .95), 1), 'P', round((1 + (col >= r).sum()) / 301, 4))
