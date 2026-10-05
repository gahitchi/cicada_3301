"""Artifact check for the column-parity lead: does greedy line wrapping with the real glyph widths create a column-parity unigram difference?"""
import json, numpy as np, sys
sys.path.insert(0, '/mnt/project-files/geometry/scripts')
from geolib import *
import fplib as Fp
adv = json.load(open('/mnt/project-files/atomic/glyph_metrics.json'))['adv']
RUNES = 'ᚠᚢᚦᚩᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛟᛞᚪᚫᚣᛡᛠ'
w = np.array([adv[r] for r in RUNES]); SEP = adv['-']
# real line widths in advance units
real_lw = np.bincount(GLINE, weights=w[REAL]) + SEP * (np.bincount(GLINE, weights=(Fp.POS == 0).astype(float)) - 1)
WMAX = np.quantile(real_lw, 0.98)
def chi(v, lab):
    t = np.bincount(lab * 29 + v, minlength=58).reshape(2, 29).astype(float); e = t.sum(0) * t.sum(1)[:, None] / t.sum()
    return ((t - e) ** 2 / e).sum()
def sim(rng):
    v = np.zeros(N, int); v[0] = rng.integers(29)
    for i in range(1, N):
        x = rng.integers(29)
        while x == v[i - 1] and rng.random() < 0.81: x = rng.integers(29)
        v[i] = x
    # greedy wrap by words
    col = np.zeros(N, int); s = 0; cur = 0; c = 0
    for L in Fp.WORDLENS:
        ww = w[v[s:s + L]].sum()
        need = ww + (SEP if cur > 0 else 0)
        if cur > 0 and cur + need > WMAX: cur = 0; c = 0; need = ww
        col[s:s + L] = c + np.arange(L); c += L; cur += need; s += L
    return chi(v, col % 2)
rng = np.random.default_rng(11)
print('WMAX', WMAX, 'real chi2', chi(REAL, C % 2))
xs = np.array([sim(rng) for _ in range(int(sys.argv[1]) if len(sys.argv) > 1 else 200)])
print('sim chi2 mean', xs.mean(), 'sd', xs.std(), '95%', np.quantile(xs, .95), 'max', xs.max(), 'P(real)', (1 + (xs >= chi(REAL, C % 2)).sum()) / (1 + len(xs)))
