"""T82: repeated n-grams (n>=5) whose two occurrences have the identical word split (R8 DJU-BEI generalised)."""
import json, numpy as np, collections
from rlib import C, WORD, dg
n = len(C); ws = np.r_[True, WORD[1:] != WORD[:-1]]   # rune starts a word
def split(i, k): return tuple(ws[i + 1:i + k])
def stat(s, k=5):
    d = collections.defaultdict(list)
    for i in range(len(s) - k + 1): d[s[i:i + k].tobytes()].append(i)
    same = tot = 0; ex = []
    for v in d.values():
        for a in range(len(v)):
            for b in range(a + 1, len(v)):
                if v[b] - v[a] < k: continue
                tot += 1
                if split(v[a], k) == split(v[b], k): same += 1; ex.append((v[a], v[b]))
    return same, tot, ex
S, T, ex = stat(C); print('real identical-split 5-gram repeats', S, 'of', T, ex)
rng = np.random.default_rng(3)
null = []
for k in range(2000):
    s = dg(n, 9000 + k); null.append(stat(s)[:2])
ns = np.array([x[0] for x in null]); nt = np.array([x[1] for x in null])
# control: plant 6 repeated 8-rune segments at places with the identical word split
cands = collections.defaultdict(list)
for i in range(n - 8): cands[split(i, 8)].append(i)
ctlS = []
for k in range(200):
    s = dg(n, 20000 + k).copy(); keys = [kk for kk, v in cands.items() if len(v) >= 2]
    for _ in range(6):
        v = cands[keys[rng.integers(len(keys))]]; a, b = rng.choice(v, 2, replace=False)
        if abs(int(a) - int(b)) >= 8: s[b:b + 8] = s[a:a + 8]
    ctlS.append(stat(s)[0])
ctlS = np.array(ctlS); thr = np.quantile(ns, 0.99)
out = dict(real_same=S, real_pairs=T, examples=[(int(a), int(b)) for a, b in ex], null_same_mean=float(ns.mean()),
           null_pairs_mean=float(nt.mean()), P=float((1 + (ns >= S).sum()) / 2001),
           control_power=float((ctlS > thr).mean()), control_mean=float(ctlS.mean()))
print(out); json.dump(out, open('../results/t82_repeats.json', 'w'), indent=1)
