"""Shared-key-with-drift EM (T238)."""
import numpy as np
EPS = 0.028
def corr(q, V):
    return np.real(np.fft.ifft(np.conj(np.fft.fft(q, axis=1)) * np.fft.fft(V, axis=1), axis=1))
def softmax(S, b):
    S = b * (S - S.max(1, keepdims=True)); e = np.exp(S); return e / e.sum(1, keepdims=True)
def dmax(L): return int(EPS * L + 4 * np.sqrt(EPS * L)) + 3
def fb(E, eps=EPS):
    """E: n x D emission probs (scaled). returns gamma n x D"""
    n, D = E.shape; a = np.empty((n, D)); s = np.empty(n)
    v = np.zeros(D); v[0] = 1.0; v = v * E[0]; s[0] = v.sum(); a[0] = v / s[0]
    for t in range(1, n):
        p = a[t - 1] * (1 - eps); p[1:] += a[t - 1][:-1] * eps
        v = p * E[t]; s[t] = v.sum(); a[t] = v / s[t]
    b = np.ones((n, D)); g = np.empty((n, D))
    for t in range(n - 2, -1, -1):
        w = b[t + 1] * E[t + 1]; x = w * (1 - eps); x[:-1] += w[1:] * eps; b[t] = x / s[t + 1]
    g = a * b; g /= g.sum(1, keepdims=True)
    return g, float(np.log(s).sum())
def head_init(c, units, Pu, rng, W0=30):
    """No-drift fit of the first W0 runes of every unit (rows = unit, cols = position), T237's soft EM."""
    import sys; sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T237'); from fitem import fit_em
    ix = np.concatenate([np.arange(s, min(e, s + W0)) for s, e in units])
    rows = np.concatenate([np.full(min(e, s + W0) - s, u) for u, (s, e) in enumerate(units)])
    cols = np.concatenate([np.arange(min(e, s + W0) - s) for s, e in units])
    lU = np.log(Pu) - np.log(Pu).mean()
    # refit to read R and K back
    best = None
    for _ in range(10):
        ll, p = fit_em(np.asarray(c)[ix], rows, cols, None, 'vig', rng, lU, restarts=1)
        if best is None or ll > best[0]: best = (ll, p)
    k = (np.asarray(c)[ix] - best[1]) % 29          # = R[row] + K[col]
    K = np.array([np.bincount(k[cols == j] - 0, minlength=29).argmax() if False else 0 for j in range(W0)])
    # gauge: R[u] = k at col 0 of unit u, K[j] = mode over units of k - R
    R = np.array([k[(rows == u) & (cols == 0)][0] for u in range(len(units))])
    K = np.array([np.bincount((k[cols == j] - R[rows[cols == j]]) % 29, minlength=29).argmax() for j in range(W0)])
    return R, K
def fit(c, units, Pu, rng, restarts=4, betas=None, eps=EPS, init=None):
    """c: full cipher array; units: list of (start, end). Pu: unigram probs. vig model p = c - R[u] - K[t+d]."""
    if betas is None: betas = list(np.geomspace(0.05, 4, 30)) + [8, 16, 16]
    lPu = np.log(Pu); u29 = np.arange(29)
    segs = [np.asarray(c[s:e]) for s, e in units]
    Ds = [dmax(len(x)) for x in segs]; LK = max(len(x) + D for x, D in zip(segs, Ds))
    Vl = [lPu[(x[:, None] - u29[None, :]) % 29] for x in segs]       # V[t, r+k] = log Pu(c_t - (r+k))
    Vp = [Pu[(x[:, None] - u29[None, :]) % 29] for x in segs]
    best = (-1e18, None, None)
    starts = [None] * restarts + ([init] if init is not None else [])
    for st in starts:
        qK = softmax(rng.normal(0, 1, (LK, 29)), 1.0); R = rng.integers(0, 29, len(segs)); bs = betas
        if st is not None:
            R = np.array(st[0]).copy(); lg = np.zeros((LK, 29)); lg[np.arange(len(st[1])), st[1]] = 3.0; qK = softmax(lg, 1.0)
            bs = list(np.geomspace(1, 4, 15)) + [8, 16, 16]
        for b in bs:
            SK = np.zeros((LK, 29)); tot = 0.0; G = []
            for ui, x in enumerate(segs):
                n, D = len(x), Ds[ui]; idx = np.arange(n)[:, None] + np.arange(D)[None, :]
                Ap = Vp[ui][:, (R[ui] + u29) % 29]                    # Ap[t,k] = Pu(c_t - R - k)
                E = np.einsum('tdk,tk->td', qK[idx], Ap) + 1e-300
                g, ll = fb(E, eps); tot += ll; G.append(g)
                # R update: m[t,k] = sum_d g qK[t+d,k]; SR[r] = sum_t sum_k m V[t, r+k]
                m = np.einsum('td,tdk->tk', g, qK[idx])
                SR = corr(m, Vl[ui]).sum(0); R[ui] = int(SR.argmax())
                Al = Vl[ui][:, (R[ui] + u29) % 29]
                np.add.at(SK, idx.ravel(), (g[:, :, None] * Al[:, None, :]).reshape(-1, 29))
            qK = softmax(SK, b)
        # decode
        K = qK.argmax(1); P = []
        for ui, x in enumerate(segs):
            d = G[ui].argmax(1); P.append((x - R[ui] - K[np.arange(len(x)) + d]) % 29)
        p = np.concatenate(P)
        if tot > best[0]: best = (tot, p, R.copy())
    return best
def head_init2(c, units, Pu, rng=None, W0=30):
    """R-free start: for columns a, j of the unit heads, c[u,j]-c[u,a] = p - p' + K[j]-K[a] does not depend on the unit shift.
    Score every pairwise offset with the English letter-difference law, solve the offsets by coordinate ascent, then pick R per unit."""
    c = np.asarray(c); x29 = np.arange(29)
    Pd = np.array([sum(Pu[a] * Pu[(a - d) % 29] for a in range(29)) for d in range(29)]); lPd = np.log(Pd)
    H = [c[s:s + W0] for s, e in units if e - s >= W0]; H = np.array(H)            # units x W0
    S = np.zeros((W0, W0, 29))
    for a in range(W0):
        for j in range(W0):
            if a == j: continue
            d = (H[:, j] - H[:, a]) % 29                                           # = p_j - p_a + delta
            S[a, j] = np.array([lPd[(d - x) % 29].sum() for x in x29])             # x = K[j] - K[a]
    best = (-1e18, None)
    for start in range(40):
        K = np.zeros(W0, int) if start == 0 else np.random.default_rng(start).integers(0, 29, W0)
        for _ in range(20):
            for j in np.random.default_rng(100 + start).permutation(W0):
                sc = np.zeros(29)
                for a in range(W0):
                    if a != j: sc += S[a, j][(x29 - K[a]) % 29] + S[j, a][(K[a] - x29) % 29]
                K[j] = sc.argmax()
        tot = sum(S[a, j][(K[j] - K[a]) % 29] for a in range(W0) for j in range(W0) if a != j)
        if tot > best[0]: best = (tot, K.copy())
    K = best[1]; lPu = np.log(Pu); R = []
    for s, e in units:
        h = c[s:min(e, s + W0)]; R.append(int(np.argmax([lPu[(h - r - K[:len(h)]) % 29].sum() for r in range(29)])))
    return np.array(R), K
def head_refine(c, units, Pu, K0, W0=30, sweeps=15):
    """Maximise sum_u log sum_R prod_j Pu(c[u,j] - R - K[j]) over K by coordinate ascent (R marginalised)."""
    c = np.asarray(c); lPu = np.log(Pu); x29 = np.arange(29)
    H = np.array([c[s:s + W0] for s, e in units if e - s >= W0])                   # U x W
    T = lPu[(H[:, :, None] - x29[None, None, :]) % 29]                              # T[u,j,y] = lPu(c - y), y = R + K
    K = np.array(K0).copy()
    def contrib(j, k): return T[:, j, (x29 + k) % 29]                               # U x R
    A = sum(contrib(j, K[j]) for j in range(W0))
    for _ in range(sweeps):
        ch = 0
        for j in range(W0):
            base = A - contrib(j, K[j])
            sc = [np.logaddexp.reduce(base + contrib(j, k), axis=1).sum() for k in range(29)]
            k = int(np.argmax(sc)); ch += k != K[j]; K[j] = k; A = base + contrib(j, k)
        if not ch: break
    tot = float(np.logaddexp.reduce(A, axis=1).sum())
    R = []
    for s, e in units:
        h = c[s:min(e, s + W0)]; R.append(int(np.argmax([lPu[(h - r - K[:len(h)]) % 29].sum() for r in range(29)])))
    return tot, np.array(R), K
def head_init3(c, units, Pu, W0=30, starts=30):
    R, K = head_init2(c, units, Pu, W0=W0); best = head_refine(c, units, Pu, K, W0)
    for s in range(starts):
        r = head_refine(c, units, Pu, np.random.default_rng(500 + s).integers(0, 29, W0), W0)
        if r[0] > best[0]: best = r
    return best[1], best[2]
def head_spectral(c, units, Pu, W0=30, temp=1.0):
    """Angular synchronisation of column offsets from the R-free pairwise difference law (global, no local optima)."""
    c = np.asarray(c); x29 = np.arange(29)
    Pd = np.array([sum(Pu[a] * Pu[(a - d) % 29] for a in range(29)) for d in range(29)]); lPd = np.log(Pd)
    H = np.array([c[s:s + W0] for s, e in units if e - s >= W0])
    w = np.exp(2j * np.pi / 29 * x29); M = np.zeros((W0, W0), complex)
    for a in range(W0):
        for j in range(W0):
            if a == j: continue
            d = (H[:, j] - H[:, a]) % 29
            S = np.array([lPd[(d - x) % 29].sum() for x in x29]); q = np.exp(temp * (S - S.max())); q /= q.sum()
            M[a, j] = (q * w).sum()                                  # ~ w^(K[j]-K[a])
    vals, vecs = np.linalg.eigh(M.conj().T if False else (M + M.conj().T) / 2)
    v = vecs[:, -1]; K = np.round(np.angle(v) / (2 * np.pi / 29)).astype(int) % 29
    return (-K) % 29 if False else K
def head_init4(c, units, Pu, W0=30):
    cands = []
    for t in (0.3, 1.0, 3.0):
        K = head_spectral(c, units, Pu, W0, t); cands += [K, (-K) % 29]
    best = max((head_refine(c, units, Pu, K, W0) for K in cands), key=lambda r: r[0])
    return best[1], best[2]
def head_gibbs(c, units, Pu, rng, W0=30, sweeps=150, b0=0.05, b1=1.5, chains=4):
    """Annealed Gibbs over K[0:W0] on the R-marginalised likelihood; best of a few chains, then greedy polish."""
    c = np.asarray(c); lPu = np.log(Pu); x29 = np.arange(29)
    H = np.array([c[s:s + W0] for s, e in units if e - s >= W0]); T = lPu[(H[:, :, None] - x29[None, None, :]) % 29]
    C = np.stack([T[:, j, (x29[:, None] + x29[None, :]) % 29] for j in range(W0)])  # C[j][u, R, k] = T[u,j,R+k]
    best = (-1e18, None)
    for ch in range(chains):
        K = rng.integers(0, 29, W0); A = sum(C[j][:, :, K[j]] for j in range(W0))
        for b in np.geomspace(b0, b1, sweeps):
            for j in rng.permutation(W0):
                base = A - C[j][:, :, K[j]]
                sc = np.logaddexp.reduce(base[:, :, None] + C[j], axis=1).sum(0)        # over k
                q = np.exp(b * (sc - sc.max())); q /= q.sum(); K[j] = rng.choice(29, p=q); A = base + C[j][:, :, K[j]]
        r = head_refine(c, units, Pu, K, W0)
        if r[0] > best[0]: best = r
    return best[1], best[2]
