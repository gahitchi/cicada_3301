"""T147 descriptive robustness runs on the real pages (not gating): wider S window; T151 track only."""
import sys, json, t147 as T, fplib as F
from multiprocessing import Pool
def job(a):
    name, i0, i1, sw = a
    r = T.decode(F.REAL, 21, i0, i1, sw, 'word'); return dict(name=name, i0=i0, i1=i1, swin=sw, score=r['score'], moves=r['moves'], S_final=r['S_final'], n=i1 - i0 + 1)
i0b = int(T.F.WSTART[abs(T.F.WSTART - 1865).argmin()])
J = [('wide_window', T.I0, T.I1, (6270, 6400)), ('t151_track_only', i0b, 3041, (6320, 6346)), ('wide_null_dS+1400', T.I0, T.I1, (7670, 7800))]
with Pool(3) as P: out = P.map(job, J)
json.dump(out, open(T.RES + '/extra_real.json', 'w'), indent=1); print(out)
