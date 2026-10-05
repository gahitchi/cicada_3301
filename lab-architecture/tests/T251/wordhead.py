"""Shared key K[0:W] + shift per unit on unit heads, scored by English WORDS (boundaries known). Annealed Gibbs."""
import sys, numpy as np, functools
sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T251')
from wordscore import wscore as _ws
x29 = np.arange(29)
@functools.lru_cache(maxsize=2_000_000)
def ws(w): return _ws(w)
def unit_score(p, segs):
    return sum(ws(tuple(p[a:b].tolist())) for a, b in segs)
def gibbs(H, SEG, rng, sweeps=200, b0=0.05, b1=1.0, chains=4):
    """H: list of head cipher arrays (len W each); SEG[u]: list of (a,b) word spans inside the head."""
    U = len(H); W = len(H[0]); H = np.array(H); best = (-1e18, None, None)
    colword = [[next(((a, b) for a, b in SEG[u] if a <= j < b), None) for j in range(W)] for u in range(U)]
    for _ in range(chains):
        K = rng.integers(0, 29, W); R = rng.integers(0, 29, U)
        for b in list(np.geomspace(b0, b1, sweeps)) + [30] * 10:
            P = (H - R[:, None] - K[None, :]) % 29
            for j in rng.permutation(W):
                sc = np.zeros(29)
                for u in range(U):
                    sp = colword[u][j]
                    if sp is None: continue
                    a, bb = sp; w = P[u, a:bb].copy()
                    for k in range(29):
                        w[j - a] = (H[u, j] - R[u] - k) % 29; sc[k] += ws(tuple(w.tolist()))
                q = np.exp(b * (sc - sc.max())); q /= q.sum(); K[j] = rng.choice(29, p=q); P[:, j] = (H[:, j] - R - K[j]) % 29
            for u in rng.permutation(U):
                sc = np.array([unit_score((H[u] - r - K) % 29, SEG[u]) for r in x29])
                q = np.exp(b * (sc - sc.max())); q /= q.sum(); R[u] = rng.choice(29, p=q); P[u] = (H[u] - R[u] - K) % 29
        tot = sum(unit_score(P[u], SEG[u]) for u in range(U))
        if tot > best[0]: best = (tot, K.copy(), R.copy())
    return best
