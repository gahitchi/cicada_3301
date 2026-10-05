"""T228 (own assumption, from the T222 residue): LP2's in-word ciphertext pair differences are FLATTER than a random key gives
(T222 statistic 3.1 sd below the random-key null). A balanced key does that: a shuffled 29-card deck dealt in order (each value once
per 29 draws, a skip draws the next card), or a key that never repeats its previous value. Prediction: the T222 statistic under
those keys sits near LP2's value. Pre-registered gate: random key rejected at P < 0.01 by simulation (200 runs) AND
log LR(balanced over random) > 4.6. Same T222 statistic, same English source, LP2 word lengths, skip rule q = 0.8."""
import sys, json, itertools, numpy as np; sys.path.insert(0, '/mnt/project-files/lab-architecture')
from multiprocessing import Pool
from bench import data, lm, gp
L2 = data.lp2(); C = L2.c.astype(int); WS = list(L2.word_start) + [len(C)]
WORDS = [(a, b) for a, b in zip(WS[:-1], WS[1:])]
def eng_pairs(n_words=40000):
    ws = [w for w in lm.corpus_words('1661.txt') if w.isalpha()]; T = {}
    for w in ws[:n_words]:
        t = [int(x) for x in gp.letters(w.upper())]
        for j, jj in itertools.combinations(range(min(len(t), 10)), 2):
            if jj - j >= 2: T.setdefault((j, jj), np.zeros(29))[(t[j] - t[jj]) % 29] += 1
    return {k: (v + 0.5) / (v + 0.5).sum() for k, v in T.items()}
PE = eng_pairs(); LP = {k: np.log(29 * v) for k, v in PE.items()}
def stat(c):
    H = {}
    for a, b in WORDS:
        n = min(b - a, 10)
        for j, jj in itertools.combinations(range(n), 2):
            if jj - j >= 2: H.setdefault((j, jj), np.zeros(29, int))[(c[a + j] - c[a + jj]) % 29] += 1
    tot = 0.0
    for k, h in H.items():
        if k not in LP or h.sum() < 30: continue
        tot += max(float((h * np.roll(LP[k], s)).sum()) for s in range(29))
    return tot
def lagstat(c):  # ciphertext repeats at lags 2..28, weighted (29-L)/29 as T207-B3
    return float(sum((29 - L) / 29 * np.sum(c[L:] == c[:-L]) for L in range(2, 29)))
def keygen(kind, rng, m):
    if kind == 'random': return rng.integers(0, 29, m)
    if kind == 'deck': return np.concatenate([rng.permutation(29) for _ in range(m // 29 + 1)])[:m]
    if kind == 'norepeat':
        k = rng.integers(0, 28, m); out = np.empty(m, int); prev = -1
        for i in range(m): v = int(k[i]); v = v + (v >= prev) if prev >= 0 else int(rng.integers(0, 29)); out[i] = v; prev = v
        return out
def sim(spec):
    kind, seed = spec; rng = np.random.default_rng(seed)
    p = lm.heldout_text(len(C) + 10, rng); K = keygen(kind, rng, 6 * len(C)); ki = 0; ct = np.zeros(len(C), int); last = -1
    for i in range(len(C)):
        while True:
            y = (p[i] + K[ki]) % 29; ki += 1
            if y != last or rng.random() > 0.8: break
        ct[i] = y; last = y
    return kind, stat(ct), lagstat(ct)
if __name__ == '__main__':
    real = (stat(C), lagstat(C))
    specs = [(k, 228000 + 1000 * j + i) for j, k in enumerate(('random', 'deck', 'norepeat')) for i in range(200)]
    with Pool(4) as pool: R = pool.map(sim, specs, chunksize=4)
    out = dict(real=dict(T222=real[0], lag=real[1]))
    json.dump(R, open('sims.json', 'w'))
    D = {}
    for k in ('random', 'deck', 'norepeat'):
        X = np.array([(s, l) for kk, s, l in R if kk == k]); D[k] = X
        out[k] = dict(T222=(float(X[:, 0].mean()), float(X[:, 0].std())), lag=(float(X[:, 1].mean()), float(X[:, 1].std())),
                      P_T222_le_real=float(np.mean(X[:, 0] <= real[0])), P_lag_le_real=float(np.mean(X[:, 1] <= real[1])))
    def ll(k):
        m = D[k].mean(0); S = np.cov(D[k].T); d = np.array(real) - m
        return float(-0.5 * d @ np.linalg.solve(S, d) - 0.5 * np.log(np.linalg.det(2 * np.pi * S)))
    for k in ('deck', 'norepeat'): out['logLR_%s_over_random' % k] = ll(k) - ll('random')
    out['gate'] = {k: bool(out['random']['P_T222_le_real'] < 0.01 and out['logLR_%s_over_random' % k] > 4.6) for k in ('deck', 'norepeat')}
    json.dump(out, open('result.json', 'w'), indent=1); print(json.dumps(out, indent=1))
