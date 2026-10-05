import sys, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T252'); sys.path.insert(0, '/mnt/project-files/lab-architecture')
exec(open('smoke.py').read().split('for kind, sd in')[0].replace("P, B, W = int(sys.argv[1]), int(sys.argv[2]), 24", "P, B, W = 729, int(sys.argv[1]), 24"))
from cyclic_heads import score_head, gibbs
rng = np.random.default_rng(1); n = P * B + 200
i = int(rng.integers(0, len(WORDS) - 5000)); p = []; wid = []; k = 0
while len(p) < n: w = WORDS[i]; i += 1; p += list(w); wid += [k] * len(w); k += 1
p = np.array(p[:n]); wid = np.array(wid[:n]); K = rng.integers(0, 29, P); c = np.zeros(n, np.int64); last = -1; j = 0; starts = []
for t, x in enumerate(p):
    while True:
        if j % P == 0 and j // P == len(starts): starts.append(t)
        y = int((x + K[j % P]) % 29); j += 1
        if y != last or rng.random() > 0.8: break
    c[t] = y; last = y
print('true starts', starts[:B], 'truth score', round(sum(score_head(c, wid, s, K[:W]) for s in starts[:B]), 1))
tot, Kh, S = gibbs(c, wid, P, B, W, np.random.default_rng(5)); print('found', round(tot, 1), S, 'K agree', np.mean(Kh == K[:W]))
