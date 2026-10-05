import sys, numpy as np, time
sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T251'); sys.path.insert(0, '/mnt/project-files/lab-architecture')
from bench import lm, gp
from wordhead import gibbs, unit_score
f = gp.SPELL['letters']; WORDS = [tuple(f(w)) for w in lm.corpus_words(lm.HELDOUT)]
U, W = 13, int(sys.argv[1]) if len(sys.argv) > 1 else 24
def heads(rng, shared):
    K = rng.integers(0, 29, W + 10); H = []; SEG = []; P = []
    for u in range(U):
        i = int(rng.integers(0, len(WORDS) - 50)); p = []; segs = []
        while len(p) < W:
            w = WORDS[i]; i += 1
            if len(p) + len(w) <= W: segs.append((len(p), len(p) + len(w)))
            p += list(w)
        p = np.array(p[:W]); key = (K + rng.integers(0, 29)) % 29 if shared else rng.integers(0, 29, W + 10)
        out = []; last = -1; j = 0
        for x in p:
            while True:
                y = int((x + key[j]) % 29); j += 1
                if y != last or rng.random() > 0.8: break
            out.append(y); last = y
        H.append(out); SEG.append(segs); P.append(p)
    return np.array(H), SEG, np.array(P)
for kind, sd in (('plant', 1), ('plant', 2), ('plant', 3), ('null', 4), ('null', 5), ('null', 6)):
    rng = np.random.default_rng(sd); H, SEG, P = heads(rng, kind == 'plant'); t = time.time()
    tot, K, R = gibbs(H, SEG, rng, sweeps=int(sys.argv[2]), chains=int(sys.argv[3]), b1=float(sys.argv[4]))
    truth = sum(unit_score(P[u], SEG[u]) for u in range(U))
    print(kind, sd, 'found', round(tot, 1), 'plaintext', round(truth, 1), round(time.time() - t), flush=True)
