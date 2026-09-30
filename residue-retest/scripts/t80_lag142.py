"""T80: split-half replication of the T16 lag-142 blip with a selection-conditioned DG null."""
import json, numpy as np
from rlib import C, N0, dg
def pooled(x, g):
    cnt = np.bincount(g * 29 + x, minlength=841).reshape(29, 29); n = cnt.sum(1)
    match = (cnt * (cnt - 1)).sum(); pairs = (n * (n - 1)).sum()
    b = np.bincount(x, minlength=29); base = (b * (b - 1)).sum() / (len(x) * (len(x) - 1))
    return (match / pairs - base) / np.sqrt(base * (1 - base) / (pairs / 2)), cnt
def resid(cnt):
    E = cnt.sum(1, keepdims=True) * cnt.sum(0, keepdims=True) / cnt.sum(); return ((cnt - E) / np.sqrt(E)).ravel()
def zlag(s, L): return pooled(s[L:], s[:-L])
def analyse(s):
    zs = [zlag(s, L)[0] for L in range(2, 201)]; L = int(np.argmax(zs)) + 2
    h = len(s) // 2; a, b = s[:h], s[h:]
    za, ca = zlag(a, L); zb, cb = zlag(b, L)
    return dict(L=L, zmax=float(max(zs)), z1=float(za), z2=float(zb), minz=float(min(za, zb)),
                rcorr=float(np.corrcoef(resid(ca), resid(cb))[0, 1]))
s = C[:N0]
real = analyse(s); print('real', real)
# positive control: k_i = g(c_{i-142}) on 15% of positions, applied to a DG stream
rng = np.random.default_rng(1); g = rng.integers(0, 29, 29); ctl = dg(N0, 99).copy()
m = rng.random(N0) < 0.15
for i in range(142, N0):
    if m[i]: ctl[i] = (rng.integers(29) * 0 + ctl[i] * 0 + g[ctl[i - 142]] + int(rng.integers(0, 3) == 0)) % 29
cres = analyse(ctl); print('control', cres)
null = [analyse(dg(N0, 1000 + k)) for k in range(1000)]
mz = np.array([x['minz'] for x in null]); rc = np.array([x['rcorr'] for x in null]); zm = np.array([x['zmax'] for x in null])
out = dict(real=real, control=cres, null_minz_mean=float(mz.mean()), null_minz_sd=float(mz.std()),
           P_minz=float((1 + (mz >= real['minz']).sum()) / 1001), P_rcorr=float((1 + (rc >= real['rcorr']).sum()) / 1001),
           P_zmax_DG=float((1 + (zm >= real['zmax']).sum()) / 1001), null_zmax_mean=float(zm.mean()))
print(out); json.dump(out, open('../results/t80_lag142.json', 'w'), indent=1)
