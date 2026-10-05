"""Word-level English score for decrypts with KNOWN word boundaries (LP2 keeps its word separators)."""
import sys, numpy as np, collections, functools
sys.path.insert(0, '/mnt/project-files/lab-architecture')
from bench import lm, gp, warmth
T = warmth.TRI
@functools.lru_cache(None)
def table():
    cnt = collections.Counter(); bylen = collections.Counter()
    f = gp.SPELL['letters']
    for n in lm.TRAIN:
        for w in lm.corpus_words(n):
            r = tuple(f(w)); cnt[r] += 1; bylen[len(r)] += 1
    return {w: np.log(k / bylen[len(w)]) for w, k in cnt.items()}, bylen
def triword(w):
    w = np.asarray(w); s = T.L1[w[0]]
    if len(w) > 1: s += T.L2[w[0], w[1]]
    if len(w) > 2: s += T.L3[w[:-2], w[1:-1], w[2:]].sum()
    return s
def wscore(w, lam=0.9):
    D, _ = table(); w = tuple(int(x) for x in w); d = D.get(w)
    # P(word | length): dictionary mixture with a trigram fallback normalised per length (approx: trigram prob itself)
    t = triword(w)
    return float(np.logaddexp(np.log(lam) + d, np.log(1 - lam) + t)) if d is not None else float(np.log(1 - lam) + t)
def null_wscore(L):
    return -L * np.log(29)
