"""T166 B: line-start runes vs ordinary word starts (LP2), and the same on solved pages (cipher, plaintext, key)."""
import csv, numpy as np, sys
sys.path.insert(0, '/mnt/project-files/geometry/scripts')
from geolib import *
import fplib as Fp
rng = np.random.default_rng(166)
def chi(v, lab, n=2000):
    v = np.asarray(v); lab = np.asarray(lab); k = lab.max() + 1
    def st(v):
        t = np.bincount(lab * 29 + v, minlength=29 * k).reshape(k, 29).astype(float); e = t.sum(0) * t.sum(1)[:, None] / t.sum(); m = e > 0
        return ((t - e)[m] ** 2 / e[m]).sum()
    r = st(v); nul = np.array([st(rng.permutation(v)) for _ in range(n)])
    return f'chi2 {r:.1f} (null {nul.mean():.1f}) P {(1 + (nul >= r).sum()) / (n + 1):.4f} n {len(v)}'
POS = Fp.POS
print('LP2 col0 vs other word starts:', chi(REAL[POS == 0], (C[POS == 0] == 0).astype(int)))
print('LP2 col1 vs other 2nd-of-word:', chi(REAL[POS == 1], (C[POS == 1] == 1).astype(int)))
print('LP2 col0 vs col1 (old R29 cell):', chi(REAL[C <= 1], C[C <= 1]))
# solved pages
R = sorted([r for r in csv.DictReader(open(ROOT + '/atomic/runes.csv')) if r['kind'] == 'rune' and r['solved'] == 'True' and r['key_diff'] != ''],
           key=lambda r: int(r['rune_gid']))
lg = [r['line_gid'] for r in R]; col = np.zeros(len(R), int)
for i in range(1, len(R)): col[i] = col[i - 1] + 1 if lg[i] == lg[i - 1] else 0
pw = np.array([int(r['pos_in_word']) for r in R])
for name, f in (('cipher', 'value'), ('plain', 'plain_value'), ('key', 'key_diff')):
    v = np.array([int(r[f]) for r in R])
    print(f'solved {name:6s} col0 vs other word starts:', chi(v[pw == 0], (col[pw == 0] == 0).astype(int)),
          '| col0 vs col1:', chi(v[col <= 1], col[col <= 1]))
k = np.array([int(r['key_diff']) for r in R])
print('solved key at line start, values:', np.bincount(k[col == 0], minlength=29))
