"""T239: cyclic (reused) pad of length P under the skip rule, fitted by annealed EM on an HMM over the key position mod P."""
import numpy as np
EPS = 0.028
def softmax(S, b):
    S = b * (S - S.max(1, keepdims=True)); e = np.exp(S); return e / e.sum(1, keepdims=True)
def fb_acc(c, P, Ep, eps, lP, s0=None):
    """Ep[s, x] = emission prob of cipher x at key position s. Returns SK (P x 29 expected log-score), loglik, posterior-best s."""
    n = len(c); A = np.empty((n, P)); sc = np.empty(n)
    a = np.zeros(P); 
    if s0 is None: a[:] = 1.0 / P
    else: a[s0] = 1.0
    for i in range(n):
        if i: a = np.roll(a, 1) * (1 - eps) + np.roll(a, 2) * eps
        a = a * Ep[:, c[i]]; sc[i] = a.sum(); a = a / sc[i]; A[i] = a
    b = np.ones(P); SK = np.zeros((P, 29)); best = np.empty(n, int)
    for i in range(n - 1, -1, -1):
        g = A[i] * b; g /= g.sum(); best[i] = g.argmax()
        SK += g[:, None] * lP[(c[i] - np.arange(29)) % 29][None, :]
        w = b * Ep[:, c[i]] / sc[i]
        b = np.roll(w, -1) * (1 - eps) + np.roll(w, -2) * eps
    return SK, float(np.log(sc).sum()), best
def fit(c, P, Pu, rng, restarts=3, betas=None, eps=EPS, s0=0, qK0=None):
    if betas is None: betas = list(np.geomspace(0.05, 4, 25)) + [8, 16]
    lP = np.log(Pu); x = np.arange(29); M = Pu[(x[None, :] - x[:, None]) % 29]   # M[k, c] = Pu(c - k)
    best = (-1e18, None)
    for _ in range(restarts):
        qK = softmax(rng.normal(0, 1, (P, 29)), 1.0) if qK0 is None else qK0.copy()
        for b in betas:
            SK, ll, st = fb_acc(c, P, qK @ M, eps, lP, s0); qK = softmax(SK, b)
        K = qK.argmax(1); p = (c - K[st]) % 29
        if ll > best[0]: best = (ll, p, qK)
    return best

def fit_staged(c, P, Pu, rng, stages=(3, 6, None), restarts=3, eps=EPS):
    """Fit on the first 3 blocks, then 6, then everything, each stage starting from the last key posterior."""
    best = (-1e18, None, None)
    for _ in range(restarts):
        q = None
        for k in stages:
            n = len(c) if k is None else min(len(c), int(k * P))
            bet = list(np.geomspace(0.05, 4, 25)) + [8, 16] if q is None else list(np.geomspace(1, 4, 8)) + [8, 16]
            if q is not None: q = softmax(np.log(q + 1e-12), 0.5)      # soften before extending
            ll, p, q = fit(c[:n], P, Pu, rng, restarts=1, betas=bet, eps=eps, qK0=q)
        if ll > best[0]: best = (ll, p, q)
    return best
def decode_fixed(c, P, Pu, qK, eps=EPS, s0=None):
    lP = np.log(Pu); x = np.arange(29); M = Pu[(x[None, :] - x[:, None]) % 29]
    SK, ll, st = fb_acc(c, P, qK @ M, eps, lP, s0); K = qK.argmax(1)
    return (c - K[st]) % 29, ll
def fit_cv(c, P, Pu, rng, restarts=2, frac=0.5):
    """Fit the pad on the first part of the stream, decode the rest with the pad fixed; overfit cannot reach the held-out part."""
    n = int(len(c) * frac); ll, p, q = fit(c[:n], P, Pu, rng, restarts=restarts)
    q = softmax(np.log(q + 1e-12), 1.0)
    ph, llh = decode_fixed(c[n:], P, Pu, q)
    return ph, p
