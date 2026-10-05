"""T250: shared key restarted per unit, per-unit shift, skip-rule drift, with the plaintext letter law LEARNED (any language,
any plaintext-side substitution). Head start by annealed Gibbs with the law re-estimated; then drift-HMM EM (T238) with the law
re-estimated each step."""
import sys, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T238')
import hmmfit
from hmmfit import corr, softmax, dmax, fb
x29 = np.arange(29)
def head_gibbs_pi(c, units, rng, W0=30, sweeps=200, b0=0.05, b1=1.5, chains=4, alpha=1.0):
    c = np.asarray(c); H = np.array([c[s:s + W0] for s, e in units if e - s >= W0]); U = len(H)
    best = (-1e18, None, None)
    for ch in range(chains):
        K = rng.integers(0, 29, W0); R = rng.integers(0, 29, U)
        for b in np.geomspace(b0, b1, sweeps):
            P = (H - R[:, None] - K[None, :]) % 29
            pi = np.bincount(P.ravel(), minlength=29) + alpha; lpi = np.log(pi / pi.sum())
            for j in rng.permutation(W0):
                sc = np.array([lpi[(H[:, j] - R - k) % 29].sum() for k in x29]); q = np.exp(b * (sc - sc.max())); q /= q.sum()
                K[j] = rng.choice(29, p=q)
            for u in rng.permutation(U):
                sc = np.array([lpi[(H[u] - r - K) % 29].sum() for r in x29]); q = np.exp(b * (sc - sc.max())); q /= q.sum()
                R[u] = rng.choice(29, p=q)
        # greedy polish
        for _ in range(10):
            P = (H - R[:, None] - K[None, :]) % 29; pi = np.bincount(P.ravel(), minlength=29) + alpha; lpi = np.log(pi / pi.sum())
            for j in range(W0): K[j] = int(np.argmax([lpi[(H[:, j] - R - k) % 29].sum() for k in x29]))
            for u in range(U): R[u] = int(np.argmax([lpi[(H[u] - r - K) % 29].sum() for r in x29]))
        P = (H - R[:, None] - K[None, :]) % 29; n = np.bincount(P.ravel(), minlength=29); obj = float((n[n > 0] * np.log(n[n > 0] / n.sum())).sum())
        if obj > best[0]: best = (obj, K.copy(), n + alpha)
    K = best[1]; pi = best[2] / best[2].sum(); lpi = np.log(pi)
    Rall = np.array([int(np.argmax([lpi[(c[s:min(e, s + W0)] - r - K[:min(e, s + W0) - s]) % 29].sum() for r in x29])) for s, e in units])
    return Rall, K, pi
def fit_pi(c, units, rng, init, betas=None, eps=hmmfit.EPS, alpha=1.0):
    """T238 HMM-EM from one start, plaintext law re-estimated every step. Returns ll, decrypt, law."""
    if betas is None: betas = list(np.geomspace(1, 4, 15)) + [8, 16, 16]
    segs = [np.asarray(c[s:e]) for s, e in units]; Ds = [dmax(len(x)) for x in segs]; LK = max(len(x) + D for x, D in zip(segs, Ds))
    R = np.array(init[0]).copy(); lg = np.zeros((LK, 29)); lg[np.arange(len(init[1])), init[1]] = 3.0; qK = softmax(lg, 1.0); Pu = init[2].copy()
    for b in betas:
        lPu = np.log(Pu); SK = np.zeros((LK, 29)); tot = 0.0; G = []; cnt = np.zeros(29) + alpha
        for ui, x in enumerate(segs):
            n, D = len(x), Ds[ui]; idx = np.arange(n)[:, None] + np.arange(D)[None, :]
            Vp = Pu[(x[:, None] - x29[None, :]) % 29]; Vl = lPu[(x[:, None] - x29[None, :]) % 29]
            Ap = Vp[:, (R[ui] + x29) % 29]; E = np.einsum('tdk,tk->td', qK[idx], Ap) + 1e-300
            g, ll = fb(E, eps); tot += ll; G.append(g)
            m = np.einsum('td,tdk->tk', g, qK[idx]); R[ui] = int(corr(m, Vl).sum(0).argmax())
            Al = Vl[:, (R[ui] + x29) % 29]
            np.add.at(SK, idx.ravel(), (g[:, :, None] * Al[:, None, :]).reshape(-1, 29))
            # expected plaintext counts: p = x - R - k, weight m[t,k] * Pu(p) normalised
            w = m * Ap; w /= w.sum(1, keepdims=True); np.add.at(cnt, (x[:, None] - R[ui] - x29[None, :]) % 29, w)
        qK = softmax(SK, b); Pu = cnt / cnt.sum()
    K = qK.argmax(1); P = []
    for ui, x in enumerate(segs):
        d = G[ui].argmax(1); P.append((x - R[ui] - K[np.arange(len(x)) + d]) % 29)
    return tot, np.concatenate(P), Pu
