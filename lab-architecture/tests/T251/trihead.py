"""Depth attack on unit heads with an English trigram model: shared key K[0:W0] + shift R[u] per unit, annealed Gibbs."""
import sys, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture')
from bench import warmth
T = warmth.TRI; L1, L2, L3 = T.L1, T.L2, T.L3; x29 = np.arange(29)
def rowscore(P):
    """P: (..., W) decrypts -> trigram log-lik per row"""
    s = L1[P[..., 0]] + L2[P[..., 0], P[..., 1]]
    return s + L3[P[..., :-2], P[..., 1:-1], P[..., 2:]].sum(-1)
def colterms(P, j):
    W = P.shape[-1]; s = 0
    if j == 0: s = L1[P[..., 0]] + L2[P[..., 0], P[..., 1]] + L3[P[..., 0], P[..., 1], P[..., 2]]
    elif j == 1: s = L2[P[..., 0], P[..., 1]] + L3[P[..., 0], P[..., 1], P[..., 2]] + (L3[P[..., 1], P[..., 2], P[..., 3]] if W > 3 else 0)
    else:
        s = L3[P[..., j - 2], P[..., j - 1], P[..., j]]
        if j + 1 < W: s = s + L3[P[..., j - 1], P[..., j], P[..., j + 1]]
        if j + 2 < W: s = s + L3[P[..., j], P[..., j + 1], P[..., j + 2]]
    return s
def gibbs(H, rng, sweeps=300, b0=0.05, b1=2.0, chains=6):
    U, W = H.shape; best = (-1e18, None, None)
    for _ in range(chains):
        K = rng.integers(0, 29, W); R = rng.integers(0, 29, U)
        for b in list(np.geomspace(b0, b1, sweeps)) + [50] * 20:
            for j in rng.permutation(W):
                P = np.broadcast_to((H - R[:, None] - K[None, :]) % 29, (29, U, W)).copy()
                P[:, :, j] = (H[None, :, j] - R[None, :] - x29[:, None]) % 29
                sc = colterms(P, j).sum(1); q = np.exp(b * (sc - sc.max())); q /= q.sum(); K[j] = rng.choice(29, p=q)
            for u in rng.permutation(U):
                P = (H[u][None, :] - x29[:, None] - K[None, :]) % 29
                sc = rowscore(P); q = np.exp(b * (sc - sc.max())); q /= q.sum(); R[u] = rng.choice(29, p=q)
        tot = float(rowscore((H - R[:, None] - K[None, :]) % 29).sum())
        if tot > best[0]: best = (tot, K.copy(), R.copy())
    return best
def viterbi_K(H, R):
    """Exact best K[0:W] given shifts R: Viterbi over (K[j-1], K[j]) with trigram scores summed over units."""
    U, W = H.shape; Y = (H - R[:, None]) % 29                       # p = Y - K
    # node j: state (a=K[j-1], b=K[j]); first two columns scored by L1, L2
    P0 = (Y[:, 0][None, :] - x29[:, None]) % 29                       # (29 k0, U)
    s1 = L1[P0].sum(1)                                                # k0
    P1 = (Y[:, 1][None, :] - x29[:, None]) % 29                       # (29 k1, U)
    V = s1[:, None] + L2[P0[:, None, :], P1[None, :, :]].sum(2)       # (k0, k1)
    back = []
    for j in range(2, W):
        Pj = (Y[:, j][None, :] - x29[:, None]) % 29                   # (k2, U)
        Pa = (Y[:, j - 2][None, :] - x29[:, None]) % 29; Pb = (Y[:, j - 1][None, :] - x29[:, None]) % 29
        # score[a, b, c] = sum_u L3[Pa[a,u], Pb[b,u], Pj[c,u]]
        S = np.zeros((29, 29, 29))
        for u in range(U): S += L3[np.ix_(Pa[:, u], Pb[:, u], Pj[:, u])]
        tot = V[:, :, None] + S                                       # (a, b, c)
        bk = tot.argmax(0); V = tot.max(0); back.append(bk)            # V[b, c]
    b, c = np.unravel_index(V.argmax(), V.shape); K = [c, b]
    for bk in reversed(back):
        a = bk[b, c]; K.append(a); c, b = b, a
    return float(V.max()), np.array(K[::-1])
def coord(H, rng, restarts=100, iters=20):
    U, W = H.shape; best = (-1e18, None, None)
    for _ in range(restarts):
        R = rng.integers(0, 29, U); last = None
        for _ in range(iters):
            v, K = viterbi_K(H, R)
            P = (H[:, None, :] - x29[None, :, None] - K[None, None, :]) % 29   # (U, r, W)
            R = rowscore(P).argmax(1)
            if last is not None and np.array_equal(R, last): break
            last = R.copy()
        tot = float(rowscore((H - R[:, None] - K[None, :]) % 29).sum())
        if tot > best[0]: best = (tot, K.copy(), R.copy())
    return best
