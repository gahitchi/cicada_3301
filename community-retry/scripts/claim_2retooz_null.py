"""How much freedom does the 2retooz 27x27 route method have? Count how often each 3-rune output
arises as (straight-line cipher triple) - (straight-line key triple) in the real LP2 pages 0-2 grid."""
import numpy as np, collections
from crlib import *
c, page, word = load_lp2()
g = c[:729].reshape(27, 27)
dirs = [(0,1),(1,0),(1,1),(1,-1),(0,-1),(-1,0),(-1,-1),(-1,1)]
tri = []
for r in range(27):
    for q in range(27):
        for dr, dq in dirs:
            for step in (1, 2, 3, 4):  # the claim uses mirrors with gaps (e.g. rows 19,23,27 = step 4)
                pts = [(r + k*dr*step, q + k*dq*step) for k in range(3)]
                if all(0 <= a < 27 and 0 <= b < 27 for a, b in pts): tri.append([g[a, b] for a, b in pts])
tri = np.array(tri); print('straight triples (steps 1-4, 8 directions):', len(tri))
# outputs of cipher - key for every pair (sampled)
rng = np.random.default_rng(0); A = tri[rng.integers(len(tri), size=2_000_000)]; B = tri[rng.integers(len(tri), size=2_000_000)]
out = (A - B) % 29; code = out[:, 0]*841 + out[:, 1]*29 + out[:, 2]
cnt = np.bincount(code, minlength=29**3); pairs = len(tri)**2
L2I = {l:i for i,l in enumerate(LAT)}
for w in (['S','E','E'], ['C','O','L','D'][:3], ['T','H','E']):
    k = L2I[w[0]]*841 + L2I[w[1]]*29 + L2I[w[2]]
    print('-'.join(w), 'expected number of (cipher,key) straight-triple pairs giving it:', round(cnt[k] / 2e6 * pairs))
print('share of all 24,389 three-rune outputs reachable:', (cnt > 0).mean())
