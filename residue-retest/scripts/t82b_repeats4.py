"""T82b: identical word split among repeated 4-grams not inside longer repeats; DG and position-preserving nulls."""
import json, numpy as np, collections
from rlib import C, WORD, U, dg
n = len(C); ws = np.r_[True, WORD[1:] != WORD[:-1]]
piw = U.pos_in_word.values; wl = np.minimum(U.word_len.values, 8); cls = piw * 10 + wl
def split(i, k): return tuple(ws[i + 1:i + k])
def pairs(s, k):
    d = collections.defaultdict(list)
    for i in range(len(s) - k + 1): d[s[i:i + k].tobytes()].append(i)
    return [(v[a], v[b]) for v in d.values() if len(v) > 1 for a in range(len(v)) for b in range(a + 1, len(v)) if v[b] - v[a] >= k]
def stat(s):
    p5 = pairs(s, 5); cov = set()
    for a, b in p5:
        for j in range(-1, 2): cov.add((a + j, b + j))      # 4-grams inside a 5-gram repeat share (a,b) or (a+1,b+1)
    p4 = [(a, b) for a, b in pairs(s, 4) if (a, b) not in cov and (a - 1, b - 1) not in cov]
    same = sum(split(a, 4) == split(b, 4) for a, b in p4)
    # merged 5+ repeats: collapse runs (a,b),(a+1,b+1),...
    p5s = sorted(p5); m = []
    for a, b in p5s:
        if m and a - m[-1][2] == 1 and b - a == m[-1][1] - m[-1][0]: m[-1][2] = a
        else: m.append([a, b, a])
    s5 = sum(split(a, 5 + (e - a)) == split(b, 5 + (e - a)) for a, b, e in m)
    return same, len(p4), s5, len(m)
real = stat(C); print('real (same4, pairs4, same5merged, pairs5merged)', real)
rng = np.random.default_rng(11)
nd = np.array([stat(dg(n, 30000 + k)) for k in range(2000)])
idx = {c: np.flatnonzero(cls == c) for c in np.unique(cls)}
def pshuf():
    s = C.copy()
    for c, ix in idx.items(): s[ix] = C[rng.permutation(ix)]
    return s
npn = np.array([stat(pshuf()) for _ in range(2000)])
out = dict(real=dict(same4=real[0], pairs4=real[1], same5_merged=real[2], pairs5_merged=real[3]))
for name, nn in (('DG', nd), ('posperm', npn)):
    out[name] = dict(same4_mean=float(nn[:, 0].mean()), pairs4_mean=float(nn[:, 1].mean()),
                     P_same4=float((1 + (nn[:, 0] >= real[0]).sum()) / 2001),
                     same5_mean=float(nn[:, 2].mean()),
                     P_same5_excl_DJUBEI=float((1 + (nn[:, 2] >= real[2] - 1).sum()) / 2001))
print(json.dumps(out, indent=1)); json.dump(out, open('../results/t82b_repeats4.json', 'w'), indent=1)
