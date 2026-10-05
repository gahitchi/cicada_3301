"""Geometry lane (T160-T164). Layout of the 12,956 unsolved LP2 runes and the order-free statistics."""
import csv, sys, numpy as np
ROOT = '/mnt/project-files'
sys.path.insert(0, ROOT + '/cipher-fingerprint/scripts')

_R = sorted([r for r in csv.DictReader(open(ROOT + '/atomic/runes.csv'))
             if r['kind'] == 'rune' and r['part'] == 'LP2' and r['solved'] != 'True'], key=lambda r: int(r['rune_gid']))
N = len(_R)
REAL = np.array([int(r['value']) for r in _R])
PAGE = np.array([int(r['page']) for r in _R])
LINE = np.array([int(r['line']) for r in _R])              # line in page
X = np.array([int(r['x']) for r in _R]); Y = np.array([int(r['y']) for r in _R])
_lg = np.array([int(r['line_gid']) for r in _R])
GLINE = np.unique(_lg, return_inverse=True)[1]             # global line index
C = np.zeros(N, int)
for i in range(1, N): C[i] = C[i-1] + 1 if GLINE[i] == GLINE[i-1] else 0
NL = np.bincount(GLINE)[GLINE]                              # runes in this line
CE = NL - 1 - C                                             # column from end
PAGES = np.unique(PAGE)
PIDX = np.searchsorted(PAGES, PAGE)
LPP = np.array([LINE[PAGE == p].max() + 1 for p in PAGES])[PIDX]   # lines on this page
WORDLEN_STARTS = None

def keyof(*cols):
    """integer class id from several integer columns"""
    k = np.zeros(N, np.int64)
    for c in cols:
        c = np.asarray(c, np.int64); c = c - c.min(); k = k * (c.max() + 1) + c
    return np.unique(k, return_inverse=True)[1]

def pair_rate(v, cls, exclude_same=None):
    """share of equal values among all pairs within classes. exclude_same: subtract pairs that share this id too (e.g. same page)."""
    v = np.asarray(v)
    def eq_tot(cl):
        n = np.bincount(cl); nv = np.bincount(cl * 29 + v, minlength=(cl.max() + 1) * 29)
        return (nv * (nv - 1)).sum() / 2, (n * (n - 1)).sum() / 2
    e, t = eq_tot(cls)
    if exclude_same is not None:
        e2, t2 = eq_tot(keyof(cls, exclude_same)); e, t = e - e2, t - t2
    return e / t if t else np.nan

def mirror_rate(v, i, j):
    """equal share over explicit index pairs (i<j)"""
    return float(np.mean(v[i] == v[j]))
