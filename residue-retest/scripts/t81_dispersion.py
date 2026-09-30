"""T81: is the per-page under-dispersion (D-01) page-specific? Aligned vs shifted windows; lines and segments as fresh units."""
import json, numpy as np
from rlib import C, N0, PAGE, LINE, SEG, dg
s0 = C[:N0]; pg = PAGE[:N0]; ln = LINE[:N0]; sg = SEG[:N0]
def bounds(lab):
    b = np.flatnonzero(np.r_[True, lab[1:] != lab[:-1], True]); return list(zip(b[:-1], b[1:]))
PB = [(a, b) for a, b in bounds(pg) if b - a >= 50]
L = np.array([b - a for a, b in PB]); med = int(np.median(L))
def chi(x):
    b = np.bincount(x, minlength=29); e = len(x) / 29; return ((b - e) ** 2 / e).sum() / len(x)
def meanchi(s, B): return np.mean([chi(s[a:b]) for a, b in B])
SH = [[(a + d, b + d) for a, b in PB if b + d <= len(s0)] for d in (med // 4, med // 2, 3 * med // 4)]
LB = [(a, b) for a, b in bounds(ln) if b - a >= 10]; SB = bounds(sg)
def stats(s):
    al = meanchi(s, PB); sh = np.mean([meanchi(s, B) for B in SH])
    return dict(aligned=al, shifted=sh, D=al - sh, lines=meanchi(s, LB), segs=meanchi(s, SB))
real = stats(s0); print('real', real)
null = [stats(dg(N0, 5000 + k)) for k in range(2000)]
out = dict(real=real, n_pages=len(PB), median_page=med)
for k in real:
    v = np.array([x[k] for x in null])
    out[k] = dict(null_mean=float(v.mean()), null_sd=float(v.std()), z=float((real[k] - v.mean()) / v.std()),
                  P_lower=float((1 + (v <= real[k]).sum()) / 2001))
# positive control: a stream balanced per page (each page drawn as a near-permutation-balanced sequence) must give D < 0
rng = np.random.default_rng(7); ctl = dg(N0, 42).copy()
for a, b in PB:
    n = b - a; base = np.tile(np.arange(29), n // 29 + 1)[:n]; rng.shuffle(base)
    mix = rng.random(n) < 0.5; ctl[a:b][mix] = base[mix]
cs = stats(ctl); out['control'] = cs
vD = np.array([x['D'] for x in null]); out['control_P_lower_D'] = float((1 + (vD <= cs['D']).sum()) / 2001)
print(json.dumps(out, indent=1, default=float)); json.dump(out, open('../results/t81_dispersion.json', 'w'), indent=1, default=float)
