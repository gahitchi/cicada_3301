"""T230 (own assumption; fills research-map gap G7 for short taps): the key is a two-tap additive recurrence mod 29 (lagged
Fibonacci style), k[n] = s1*k[n-a] + s2*k[n-b] + g, s1, s2 = +-1, 1 <= a < b <= 40, run on the draw index (skip rule draws extra
values). Then, between skips, y = c[i] - s1*c[i-a] - s2*c[i-b] = (p[i] - s1*p[i-a] - s2*p[i-b]) + g (vig; beau reflects), whose
distribution is the English three-letter combination Q. Statistic: max over shift g of sum log(f*29Q + 1 - f), f = 0.972^b the chance no skip falls inside the span (mixture; amended before the real run after the first plants showed the plain LLR has no power). Bar: max over all
780 x 4 x 2 cells on 30 random-key simulations; pass if LP2 exceeds every simulated max (P < 0.033) and 2/3 of plants pass."""
import sys, json, numpy as np; sys.path.insert(0, '/mnt/project-files/lab-architecture')
from multiprocessing import Pool
from bench import data, lm
C = data.lp2().c.astype(np.int64); N = len(C)
rng0 = np.random.default_rng(230); P = np.bincount(lm.heldout_text(300000, rng0), minlength=29) / 300000.0
def mul(D, s): return D if s == 1 else np.roll(D[::-1], 1)
def conv(A, B): return np.real(np.fft.ifft(np.fft.fft(A) * np.fft.fft(B)))
Q = {}
for s1 in (1, -1):
    for s2 in (1, -1):
        q = np.clip(conv(P, conv(mul(P, -s1), mul(P, -s2))), 1e-9, None); q /= q.sum()
        Q[(s1, s2)] = q
def LQ(s1, s2, sg, b):
    f = 0.972 ** b; q = Q[(s1, s2)] if sg == 'vig' else np.roll(Q[(s1, s2)][::-1], 1); lq = np.log(f * 29 * q + 1 - f)
    return np.array([np.roll(lq, g) for g in range(29)])
LQS = {}
CELLS = [(a, b, s1, s2) for b in range(2, 41) for a in range(1, b) for s1 in (1, -1) for s2 in (1, -1)]
def scan(c):
    best = (-1e9, None)
    for a, b, s1, s2 in CELLS:
        y = (c[b:] - s1 * c[b - a:len(c) - a] - s2 * c[:len(c) - b]) % 29; h = np.bincount(y, minlength=29)
        for sg in ('vig', 'beau'):
            v = float((LQS.setdefault((s1, s2, sg, b), LQ(s1, s2, sg, b)) @ h).max())
            if v > best[0]: best = (v, (a, b, s1, s2, sg))
    return best
def encrypt(rng, key):
    p = lm.heldout_text(N + 10, rng); ct = np.zeros(N, np.int64); last = -1; ki = 0
    for i in range(N):
        while True:
            y = (p[i] + key(ki)) % 29; ki += 1
            if y != last or rng.random() > 0.8: break
        ct[i] = y; last = y
    return ct
def job(spec):
    kind, seed = spec[0], spec[1]; rng = np.random.default_rng(seed)
    if kind == 'null':
        K = rng.integers(0, 29, 6 * N); return kind, None, scan(encrypt(rng, lambda i: int(K[i])))
    a, b, s1, s2 = spec[2]; K = list(rng.integers(0, 29, b)); g = int(rng.integers(0, 29))
    while len(K) < 6 * N: K.append((s1 * K[-a] + s2 * K[-b] + g) % 29)
    return kind, spec[2], scan(encrypt(rng, lambda i: int(K[i])))
if __name__ == '__main__':
    specs = [('null', 230100 + i) for i in range(30)] + [('plant', 230200 + i, t) for i, t in enumerate([(5, 17, 1, 1), (11, 24, 1, -1), (7, 33, -1, 1)])]
    specs.append(('real', 0))
    with Pool(4) as pool: R = pool.map(job, specs[:-1], chunksize=1)
    real = scan(C); nulls = sorted(r[2][0] for r in R if r[0] == 'null'); bar = nulls[-1]
    plants = [(r[1], round(r[2][0], 1), r[2][1], bool(r[2][0] > bar)) for r in R if r[0] == 'plant']
    out = dict(real=real, null_max=bar, null_mean=float(np.mean(nulls)), null_sd=float(np.std(nulls)),
               P=float(np.mean(np.array(nulls) >= real[0])), plants=plants, passed=bool(real[0] > bar))
    json.dump(out, open('result.json', 'w'), indent=1, default=str); print(json.dumps(out, indent=1, default=str))
