import sys, numpy as np, time
sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T252'); sys.path.insert(0, '/mnt/project-files/lab-architecture')
from bench import lm, gp
from cyclic_heads import gibbs
f = gp.SPELL['letters']; WORDS = [tuple(f(w)) for w in lm.corpus_words(lm.HELDOUT)]
P, B, W = int(sys.argv[1]), int(sys.argv[2]), 24
def stream(rng, cyclic, n):
    i = int(rng.integers(0, len(WORDS) - 5000)); p = []; wid = []; k = 0
    while len(p) < n: w = WORDS[i]; i += 1; p += list(w); wid += [k] * len(w); k += 1
    p = np.array(p[:n]); wid = np.array(wid[:n]); K = rng.integers(0, 29, P); out = np.zeros(n, np.int64); last = -1; j = 0
    for t, x in enumerate(p):
        while True:
            key = K[j % P] if cyclic else rng.integers(0, 29); y = int((x + key) % 29); j += 1
            if y != last or rng.random() > 0.8: break
        out[t] = y; last = y
    return out, wid
for kind, sd in (('plant', 1), ('plant', 2), ('null', 3), ('null', 4)):
    rng = np.random.default_rng(sd); c, wid = stream(rng, kind == 'plant', P * B + 200); t = time.time()
    tot, K, S = gibbs(c, wid, P, B, W, rng)
    print(P, B, kind, sd, round(tot, 1), S, round(time.time() - t), flush=True)
