"""T227 (own assumption from the R8 residue): the repeated 5-grams with the same word split mark places where the key generator
was restarted with the same state, so the two sites share a key around the match. Then, anchored at the match, c_A+t - c_B+t for t
in [-W, -1] and [5, W+4] follows the difference of two English letters until drift (the statistic of T223). Null: random anchored pairs
of 5-gram repeats elsewhere? -> random anchor pairs (500). Power: plant a shared 2W-rune key around 4 anchor pairs."""
import sys, json, numpy as np, itertools; sys.path.insert(0, '/mnt/project-files/lab-architecture')
from bench import data, lm
L2 = data.lp2(); C = L2.c.astype(int); n = len(C); rng = np.random.default_rng(227)
WS = np.asarray(L2.word_start); wid = np.searchsorted(WS, np.arange(n), side='right') - 1
# find repeated 5-grams with identical word split (as in the residue retest)
from collections import defaultdict
G = defaultdict(list)
for i in range(n - 5):
    split = tuple(int(wid[i + t] != wid[i + t - 1]) if i + t > 0 else 1 for t in range(1, 5))
    G[(tuple(C[i:i + 5]), split)].append(i)
PAIRS = [(v[0], v[1]) for v in G.values() if len(v) >= 2 and v[1] - v[0] > 50]
f = np.bincount(lm.heldout_text(200000, np.random.default_rng(1)), minlength=29) / 200000
LPD = np.log(29 * np.array([sum(f[a] * f[(a - d) % 29] for a in range(29)) for d in range(29)]))
def S(c, pairs, W):
    tot = 0.0
    for a, b in pairs:
        for t in list(range(-W, 0)) + list(range(5, W + 5)):
            if 0 <= a + t < n and 0 <= b + t < n: tot += LPD[(c[a + t] - c[b + t]) % 29]
    return tot
res = {}
for W in (20, 40, 80):
    real = S(C, PAIRS, W)
    null = np.array([S(C, [tuple(sorted(rng.choice(n - 200, 2, replace=False) + 100)) for _ in PAIRS], W) for _ in range(500)])
    pl = []
    for _ in range(20):
        c = C.copy()
        for a, b in PAIRS:
            key = rng.integers(0, 29, 2 * W + 5)
            for base in (a, b):
                p = lm.heldout_text(2 * W + 5, rng)
                for t in range(-W, W + 5):
                    if 0 <= base + t < n and not (0 <= t < 5): c[base + t] = (p[t + W] + key[t + W]) % 29
        pl.append(S(c, PAIRS, W))
    res[W] = dict(pairs=len(PAIRS), real=real, z=(real - null.mean()) / null.std(), P=float(np.mean(null >= real)),
                  plant_z_no_drift=(np.mean(pl) - null.mean()) / null.std())
    print(W, json.dumps(res[W]), flush=True)
json.dump(dict(pairs=[list(map(int, p)) for p in PAIRS], res=res), open('/mnt/project-files/lab-architecture/tests/T227/result.json', 'w'), indent=1)
