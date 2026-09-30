"""T83 skeleton match with letter-level respelling of the solved text; T84 3301-window target-neighbourhood null."""
import json, numpy as np, pandas as pd
from sympy import isprime
from rlib import R, U
GP = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109]
S = R[R.solved == True].sort_values('rune_gid')
out = {}
# ---------- T84
def counts(targets):
    tot = np.zeros(len(targets), int); T = np.array(targets)
    for pg, r in S.groupby('page'):
        v = np.array([GP[int(x)] for x in r.plain_value.values]); ps = np.r_[0, np.cumsum(v)]
        d = (ps[None, :] - ps[:, None]); d = d[d > 0]
        h = np.bincount(d, minlength=T.max() + 1); tot += h[T]
    return tot
for tgt, lo, hi in ((3301, 2801, 3801), (1033, 833, 1233)):
    pr = [t for t in range(lo, hi + 1) if isprime(t)]; c = counts(pr); real = int(c[pr.index(tgt)])
    others = np.array([x for t, x in zip(pr, c) if t != tgt])
    allt = list(range(lo, hi + 1)); ca = counts(allt)
    out[f'T84_{tgt}'] = dict(count=real, prime_targets=len(pr), prime_mean=float(others.mean()), prime_sd=float(others.std()),
                             P_rank_primes=float((1 + (others >= real).sum()) / (len(others) + 1)),
                             all_mean=float(np.mean([x for t, x in zip(allt, ca) if t != tgt])),
                             P_rank_all=float((1 + sum(x >= real for t, x in zip(allt, ca) if t != tgt)) / len(allt)))
print(out)
# ---------- T83
DIG = {2, 12, 21, 22, 25, 27, 28}   # TH EO NG OE AE IA EA
def wl(spell):
    L = []
    for w, r in S.groupby('word_gid', sort=True):
        v = r.plain_value.dropna().astype(int).values
        if len(v) == 0: continue
        L.append(sum(2 if (x == 2 if spell == 'V2' else x in DIG) else 1 for x in v))
    return np.array(L)
Lu = U.groupby('word_gid', sort=True).size().values
def best(a, b, W=20):
    m = 0
    for d in range(-(len(b) - W), len(a) - W + 1):
        i0, j0 = max(d, 0), max(-d, 0); n = min(len(a) - i0, len(b) - j0)
        if n < W: continue
        eq = (a[i0:i0 + n] == b[j0:j0 + n]).astype(int); cs = np.r_[0, np.cumsum(eq)]
        m = max(m, int((cs[W:] - cs[:-W]).max()))
    return m
rng = np.random.default_rng(83)
for spell in ('V0', 'V2', 'V1'):
    if spell == 'V0': Ls = S.groupby('word_gid', sort=True).size().values
    else: Ls = wl(spell)
    real = best(Lu, Ls); null = np.array([best(rng.permutation(Lu), Ls) for _ in range(300)])
    out[f'T83_{spell}'] = dict(solved_words=len(Ls), best=real, null_mean=float(null.mean()), null_max=int(null.max()),
                               P=float((1 + (null >= real).sum()) / 301))
    print(spell, out[f'T83_{spell}'])
json.dump(out, open('../results/t83_t84.json', 'w'), indent=1)
