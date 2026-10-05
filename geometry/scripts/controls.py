"""Planted controls for T160-T164 (PREREG): English plaintext on the real LP2 layout, position-indexed keys, skip rule q 0.81 with fresh redraw."""
import sys, json, random, numpy as np
sys.path.insert(0, '/mnt/project-files/geometry/scripts')
from geolib import *
import fplib as F
assert F.N == N and (F.REAL == REAL).all()

def encrypt(p, K, rng, q=0.81):
    c = np.zeros(N, int)
    for i in range(N):
        k = K[i]; x = (p[i] + k) % 29
        if i and x == c[i - 1] and rng.random() < q:
            while x == c[i - 1]: k = rng.integers(29); x = (p[i] + k) % 29
        c[i] = x
    return c

def plain(seed, mode='plain'):
    r = random.Random(seed); p = F.plaintext(F.pool('pp'), r)
    if mode == 'anagram':
        p = p.copy(); s = 0
        for L in F.WORDLENS: seg = list(p[s:s + L]); r.shuffle(seg); p[s:s + L] = seg; s += L
    if mode == 'subst':
        perm = list(range(29)); r.shuffle(perm); p = np.array(perm)[p]
    return p

PHI = (1 + 5 ** .5) / 2
def keys(rng):
    T = rng.integers(29, size=(20, 40))
    f = rng.integers(29, size=GLINE.max() + 1); g = rng.integers(29, size=40)
    tile = rng.integers(29, size=(7, 5))
    rings = rng.integers(29, size=200); ring = np.rint(np.hypot(X - 1200, Y - 1800) / 94).astype(int)
    mir = np.zeros(N, int)
    for gl in np.unique(GLINE):
        ix = np.nonzero(GLINE == gl)[0]; half = rng.integers(29, size=len(ix))
        mir[ix] = np.where(C[ix] <= CE[ix], half[C[ix]], half[CE[ix]])
    return {'C1 page template K(line,c)': T[LINE, C], 'C2 f(row)+g(col)': (f[GLINE] + g[C]) % 29,
            'C3 tile a=7 b=5': tile[C % 7, LINE % 5], 'C4 rings centre w94': rings[ring], 'C7 in-line L-R mirror': mir,
            'C0 random key (must stay null)': rng.integers(29, size=N)}

if __name__ == '__main__':
    from t160 import evaluate
    rng = np.random.default_rng(160); out = {}
    p = plain(1); K = keys(rng)
    cases = [(k, p, v) for k, v in K.items()] + [('C8 C1 with anagrammed words', plain(1, 'anagram'), K['C1 page template K(line,c)']),
                                                 ('C9 C1 with substituted plaintext', plain(1, 'subst'), K['C1 page template K(line,c)'])]
    if len(sys.argv) > 1: cases = [x for x in cases if x[0][:2] in sys.argv[1:]]
    for name, pp, KK in cases:
        c = encrypt(pp, KK, rng)
        res, fam = evaluate(c, 100, 100, seed0=10_000)
        out[name] = fam
        print(name); [print('   ', T, f['best'], round(f['max_z'], 1), f['p_family']) for T, f in fam.items()]
    json.dump(out, open('/mnt/project-files/geometry/results/t160_controls.json', 'w'), indent=1, default=float)
