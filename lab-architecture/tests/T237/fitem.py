import numpy as np
def corr(q, V):
    # out[i,t] = sum_s q[i,s] V[i,(t+s)%29]
    return np.real(np.fft.ifft(np.conj(np.fft.fft(q, axis=1)) * np.fft.fft(V, axis=1), axis=1))
def softmax(S, b):
    S = b * (S - S.max(1, keepdims=True)); e = np.exp(S); return e / e.sum(1, keepdims=True)
def fit_em(c, rows, cols, groups, sign, rng, U, restarts=4, betas=None):
    s = sign
    gk = np.zeros(len(c), int) if groups is None else np.unique(groups, return_inverse=True)[1]
    nr = rows.max() + 1; nc = cols.max() + 1; ng = gk.max() + 1; key = gk * nc + cols; nk = ng * nc
    u = np.arange(29)
    V = U[(c[:, None] - u[None, :]) % 29] if s == 'vig' else U[(u[None, :] - c[:, None]) % 29]
    if betas is None: betas = np.geomspace(0.05, 4, 40)
    best = (-1e18, None)
    for _ in range(restarts):
        qK = softmax(rng.normal(0, 1, (nk, 29)), 1.0)
        for b in betas:
            SR = np.zeros((nr, 29)); np.add.at(SR, rows, corr(qK[key], V)); qR = softmax(SR, b)
            SK = np.zeros((nk, 29)); np.add.at(SK, key, corr(qR[rows], V)); qK = softmax(SK, b)
        R = SR.argmax(1); K = SK.argmax(1)
        for _ in range(10):   # hard polish
            k = qK  # unused
            p = lambda R, K: ((c - R[rows] - K[key]) % 29) if s == 'vig' else ((R[rows] + K[key] - c) % 29)
            oh = np.eye(29)[K]; SR = np.zeros((nr, 29)); np.add.at(SR, rows, corr(oh[key], V)); R = SR.argmax(1)
            oh = np.eye(29)[R]; SK = np.zeros((nk, 29)); np.add.at(SK, key, corr(oh[rows], V)); K = SK.argmax(1)
        pp = p(R, K); ll = float(U[pp].sum())
        if ll > best[0]: best = (ll, pp)
    return best
