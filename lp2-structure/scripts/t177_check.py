import numpy as np, json
from t177 import *
x = L - 1; s = SEQS['1033n_digits']; k = 13
A = packed(x, k); Bp = packed(s, k)
hits = [(i, j) for i, a in enumerate(A) for j in np.where(Bp == a)[0]]
for i, j in hits[:5]:
    print('LP2 word index', i, 'lengths', L[i:i + k].tolist(), 'page', u.page_start.values[i], 'segment', SEG[i])
    # which multiples
    strs = [str(1033 * n) for n in range(1, 6000)]; cum = np.cumsum([len(t) for t in strs]); n0 = np.searchsorted(cum, j, side='right')
    print(' digits', ''.join(map(str, s[j:j + k])), 'at digit', j, 'starting inside 1033 *', n0 + 1, strs[n0:n0 + 5])
# 1000-copy null of this exact cell and of the family max
from multiprocessing import Pool
def cell(seed):
    y = shuf(seed) - 1; return lcs(y, '1033n_digits'), max(part2(shuf(seed)).values())
with Pool(4) as p: r = p.map(cell, range(1000, 2000))
c = np.array([a for a, b in r]); f = np.array([b for a, b in r])
print('cell null: mean', c.mean(), 'max', c.max(), 'P(>=13)', ((c >= 13).sum() + 1) / 1001)
print('family null: mean', f.mean(), 'dist', np.bincount(f).tolist(), 'P(>=13)', ((f >= 13).sum() + 1) / 1001)
real = part2(L); print(sorted(real.items(), key=lambda t: -t[1])[:8])
json.dump(dict(hits=[(int(i), int(j)) for i, j in hits], cell_null=np.bincount(c).tolist(), family_null=np.bincount(f).tolist()), open(ROOT + 'lp2-structure/results/t177_1033_check.json', 'w'))
