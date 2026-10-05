"""T229 (follow-up to the T222/T228 flatness residue): is LP2's ciphertext 'too even' in pair differences, and where?
Key-free chi-square dispersion of difference histograms (vs uniform) for: in-word position pairs (j, j') as T222; same pairs taken
across random word-aligned offsets; plain stream lags 2..40. Null: 200 random-key encryptions of held-out English with the skip rule."""
import sys, json, itertools, numpy as np; sys.path.insert(0, '/mnt/project-files/lab-architecture')
from multiprocessing import Pool
from bench import data, lm
L2 = data.lp2(); C = L2.c.astype(int); WS = list(L2.word_start) + [len(C)]
WORDS = [(a, b) for a, b in zip(WS[:-1], WS[1:])]
def chi(h): e = h.sum() / 29; return float(((h - e) ** 2 / e).sum())
def stats(c):
    H = {}
    for a, b in WORDS:
        n = min(b - a, 10)
        for j, jj in itertools.combinations(range(n), 2):
            if jj - j >= 2: H.setdefault((j, jj), np.zeros(29, int))[(c[a + j] - c[a + jj]) % 29] += 1
    inword = {k: chi(h) - 28 for k, h in H.items() if h.sum() >= 30}
    lags = {L: chi(np.bincount((c[L:] - c[:-L]) % 29, minlength=29)) - 28 for L in range(2, 41)}
    uni = chi(np.bincount(c, minlength=29)) - 28
    return dict(inword=float(sum(inword.values())), inword_n=len(inword), lags=float(sum(lags.values())), uni=uni,
                per_inword=inword, per_lag=lags)
def sim(seed):
    rng = np.random.default_rng(seed); p = lm.heldout_text(len(C) + 10, rng); K = rng.integers(0, 29, 6 * len(C)); ki = 0
    ct = np.zeros(len(C), int); last = -1
    for i in range(len(C)):
        while True:
            y = (p[i] + K[ki]) % 29; ki += 1
            if y != last or rng.random() > 0.8: break
        ct[i] = y; last = y
    s = stats(ct); return s['inword'], s['lags'], s['uni'], s['per_lag']
if __name__ == '__main__':
    real = stats(C)
    with Pool(4) as pool: R = pool.map(sim, range(229000, 229200), chunksize=5)
    A = np.array([r[:3] for r in R]); out = dict(real=dict(inword=real['inword'], lags=real['lags'], uni=real['uni']))
    for i, k in enumerate(('inword', 'lags', 'uni')):
        out[k] = dict(null_mean=float(A[:, i].mean()), null_sd=float(A[:, i].std()), z=float((real[k] - A[:, i].mean()) / A[:, i].std()),
                      P_low=float(np.mean(A[:, i] <= real[k])))
    lagnull = {L: np.array([r[3][L] for r in R]) for L in range(2, 41)}
    out['lag_z'] = {L: round(float((real['per_lag'][L] - v.mean()) / v.std()), 2) for L, v in lagnull.items()}
    out['inword_lowest'] = sorted([(round(v, 1), str(k)) for k, v in real['per_inword'].items()])[:8]
    json.dump(out, open('result.json', 'w'), indent=1); print(json.dumps({k: v for k, v in out.items()}, indent=1))
