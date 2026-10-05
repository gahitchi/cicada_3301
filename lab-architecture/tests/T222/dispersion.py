"""T222b: is LP2 more uniform (under-dispersed) than a random key + skip rule gives? Pre-specified statistic after the T222 z=-3.1 surprise:
D = sum over block sizes W in (116, 290, 580, 1160) of the mean chi2 of rune counts in non-overlapping blocks (each block vs uniform).
Null: held-out English, uniform random key, skip rule q 0.8, 200 sims. Deck alternatives for power: key dealt from shuffled decks of 29 and 58 cards."""
import sys, json, numpy as np; sys.path.insert(0, '/mnt/project-files/lab-architecture')
from bench import data, lm
C = data.lp2().c.astype(int); n = len(C); rng = np.random.default_rng(2222); WS = (116, 290, 580, 1160)
def D(c): return float(sum(np.mean([((np.bincount(c[a:a + W], minlength=29) - W / 29) ** 2 / (W / 29)).sum() for a in range(0, n - W + 1, W)]) for W in WS))
def enc(p, keys):
    out = np.zeros(n, int); last = -1; j = 0
    for i, x in enumerate(p):
        while True:
            y = (x + keys[j]) % 29; j += 1
            if y != last or rng.random() > 0.8: break
        out[i] = y; last = y
    return out
def deck(m, size): return np.concatenate([rng.permutation(np.tile(np.arange(29), size // 29)) for _ in range(m // size + 1)])[:m]
real = D(C)
null = [D(enc(lm.heldout_text(n, rng), rng.integers(0, 29, 3 * n))) for _ in range(200)]
d29 = [D(enc(lm.heldout_text(n, rng), deck(3 * n, 29))) for _ in range(30)]
d58 = [D(enc(lm.heldout_text(n, rng), deck(3 * n, 58))) for _ in range(30)]
null = np.array(null)
res = dict(real=real, null_mean=null.mean(), null_sd=null.std(), z=(real - null.mean()) / null.std(), P_low=float(np.mean(null <= real)),
           deck29=(np.mean(d29), np.std(d29)), deck58=(np.mean(d58), np.std(d58)))
json.dump(res, open('/mnt/project-files/lab-architecture/tests/T222/dispersion.json', 'w'), indent=1, default=float); print(json.dumps(res, indent=1, default=float))
