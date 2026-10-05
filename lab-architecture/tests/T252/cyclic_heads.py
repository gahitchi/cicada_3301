"""T252: cyclic pad of length P; the heads of blocks 0..B-1 (key positions 0..W-1 of each pass) share K[0:W].
Block b's head starts at an unknown rune index (key index b*P minus the redraws so far); search it with Gibbs
over a window of candidate starts, score decrypts with English words (LP2 word spans known)."""
import sys, numpy as np, functools
sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T251')
from wordhead import ws
x29 = np.arange(29)
RATE = 0.0272          # redraws per rune (doublet rate 0.0066 vs 0.0345 expected -> ~0.028 of draws are redraws)
def spans_in(word_id, a, W):
    wid = word_id[a:a + W]; out = []
    for w in np.unique(wid):
        idx = np.flatnonzero(wid == w); s, e = idx[0], idx[-1] + 1
        if np.sum(word_id == w) == e - s: out.append((int(s), int(e)))
    return out
def candidates(P, b, n):
    if b == 0: return [0]
    j = b * P; mu = j / (1 + RATE); sd = np.sqrt(j * RATE) + 2
    lo, hi = int(mu - 3 * sd), int(mu + 3 * sd) + 1
    return [s for s in range(max(lo, 1), hi) if s + 40 < n]
def score_head(c, wid, s, K):
    W = len(K); p = (c[s:s + W] - K) % 29
    return sum(ws(tuple(p[a:b].tolist())) for a, b in spans_in(wid, s, W))
def gibbs(c, wid, P, B, W, rng, sweeps=250, b0=0.05, b1=2.0, chains=10):
    C = [candidates(P, b, len(c)) for b in range(B)]
    best = (-1e18, None, None)
    for _ in range(chains):
        K = rng.integers(0, 29, W); S = [int(rng.choice(cb)) for cb in C]
        for beta in list(np.geomspace(b0, b1, sweeps)) + [40] * 10:
            for j in rng.permutation(W):
                sc = np.zeros(29)
                for b in range(B):
                    s = S[b]; p = (c[s:s + W] - K) % 29; sp = next(((a, e) for a, e in spans_in(wid, s, W) if a <= j < e), None)
                    if sp is None: continue
                    a, e = sp; w = p[a:e].copy()
                    for k in range(29): w[j - a] = (c[s + j] - k) % 29; sc[k] += ws(tuple(w.tolist()))
                q = np.exp(beta * (sc - sc.max())); q /= q.sum(); K[j] = rng.choice(29, p=q)
            for b in rng.permutation(B):
                if len(C[b]) == 1: continue
                sc = np.array([score_head(c, wid, s, K) for s in C[b]]); q = np.exp(beta * (sc - sc.max())); q /= q.sum(); S[b] = C[b][rng.choice(len(C[b]), p=q)]
        tot = sum(score_head(c, wid, S[b], K) for b in range(B))
        if tot > best[0]: best = (tot, K.copy(), list(S))
    return best
