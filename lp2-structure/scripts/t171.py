"""T171: per-word algebraic keys leave exact in-word traces (PREREG_T170-T171.md)"""
import numpy as np, pandas as pd, random, json, sys, re
from multiprocessing import Pool
ROOT = '/mnt/project-files/'
M = 29; Q = 0.81
INV = np.array([0] + [pow(i, M - 2, M) for i in range(1, M)])
GP = {'F': 0, 'U': 1, 'V': 1, 'O': 3, 'R': 4, 'C': 5, 'K': 5, 'Q': 5, 'G': 6, 'W': 7, 'H': 8, 'N': 9, 'I': 10, 'J': 11, 'P': 13, 'X': 14,
      'S': 15, 'Z': 15, 'T': 16, 'B': 17, 'E': 18, 'M': 19, 'L': 20, 'D': 23, 'A': 24, 'Y': 26}

def lp2():
    r = pd.read_csv(ROOT + 'atomic/runes.csv', usecols=['page', 'solved', 'value', 'word_gid', 'rune_gid'])
    r = r[(r.page >= 15) & (~r.solved)].sort_values('rune_gid')
    return r.value.values.astype(np.int64), r.word_gid.values

def word_slices(wid):
    b = np.flatnonzero(np.diff(wid)) + 1
    starts = np.r_[0, b]; ends = np.r_[b, len(wid)]
    return list(zip(starts, ends))

def features(c, sl):
    e2, rat, e3 = np.zeros(M), np.zeros(M), np.zeros(M); eq = np.zeros(13)
    for s, t in sl:
        w = c[s:t]; n = t - s
        if n >= 3:
            d = (w[1:] - w[:-1]) % M
            np.add.at(e2, (d[1:] - d[:-1]) % M, 1)
            nz = (d[1:] != 0) & (d[:-1] != 0)
            np.add.at(rat, (d[1:][nz] * INV[d[:-1][nz]]) % M, 1)
            if n >= 4:
                dd = (d[1:] - d[:-1]) % M
                np.add.at(e3, (dd[1:] - dd[:-1]) % M, 1)
        for L in range(2, min(n, 13)):
            eq[L] += (w[L:] == w[:-L]).sum()
    return e2, rat, e3, eq

def skip_stream(n, rng):
    """uniform additive key with the 81% doublet discard; plaintext irrelevant under a uniform key"""
    c = rng.integers(0, M, n); u = rng.random(n)
    for i in range(1, n):
        while c[i] == c[i - 1] and rng.random() < Q:
            c[i] = rng.integers(0, M)
    return c

def english_plain(sl, seed):
    txt = open(ROOT + 'cipher-fingerprint/corpus/2701.txt', encoding='utf-8', errors='ignore').read().upper()
    words = [w for w in re.findall(r"[A-Z]+", txt.replace("'", ''))]
    rng = random.Random(seed); bylen = {}
    for w in words: bylen.setdefault(len(w), []).append(w)
    out = []
    for s, t in sl:
        L = t - s; pool = bylen.get(L) or bylen[max(k for k in bylen if k <= L)]
        w = rng.choice(pool); w = (w * 3)[:L]
        out.extend(GP[ch] for ch in w)
    return np.array(out)

def encrypt_perword(p, sl, kind, rng):
    c = np.zeros_like(p); prev = -1
    for s, t in sl:
        a, b, q2 = rng.integers(0, M), rng.integers(0, M), rng.integers(0, M); m = rng.integers(1, M)
        sub = rng.permutation(M); j = 0
        for i in range(s, t):
            while True:
                if kind == 'prog': v = (p[i] + a + b * j) % M
                elif kind == 'quad': v = (p[i] + a + b * j + q2 * j * j) % M
                elif kind == 'affine': v = (m * p[i] + a) % M
                elif kind == 'subst': v = sub[p[i]]
                elif kind == 'iid': v = (p[i] + rng.integers(0, M)) % M
                if v == prev and rng.random() < Q:
                    j += 1
                    if kind in ('affine', 'subst'):   # these have no position term: redraw like a fresh key value
                        v = (v + rng.integers(1, M)) % M; break
                    continue
                break
            c[i] = v; prev = v; j += 1
    return c

def stat(f, exp):
    e2, rat, e3, eq = f
    out = []
    for o, x in zip((e2, rat, e3), exp[:3]):
        k = x > 0                      # ratio bin 0 is empty by construction
        out.append(float(((o[k] - x[k]) ** 2 / x[k]).sum()))
    out.append(float(eq[[2, 3, 4, 6, 7, 8, 9, 10, 11, 12]].sum()))
    return out

def null_feat(args):
    n, sl, seed = args
    return features(skip_stream(n, np.random.default_rng(seed)), sl)

if __name__ == '__main__':
    c, wid = lp2(); sl = word_slices(wid); n = len(c)
    with Pool(4) as pool:
        F = pool.map(null_feat, [(n, sl, s) for s in range(3000)])
    exp = [np.mean([f[k] for f in F[:2000]], 0) for k in range(4)]
    nullstats = np.array([stat(f, exp) for f in F[2000:]])
    def pv(s):
        return [float(((nullstats[:, k] >= s[k]).sum() + 1) / (len(nullstats) + 1)) for k in range(4)]
    res = {'n_runes': int(n), 'n_words': len(sl), 'null_mean': nullstats.mean(0).tolist(), 'null_sd': nullstats.std(0).tolist()}
    rng = np.random.default_rng(99)
    for kind in ('prog', 'affine', 'quad', 'subst', 'iid'):
        p = english_plain(sl, 5)
        s = stat(features(encrypt_perword(p, sl, kind, rng), sl), exp)
        res['control_' + kind] = dict(stat=s, P=pv(s))
        print(kind, [round(x, 1) for x in s], pv(s), flush=True)
    f = features(c, sl); s = stat(f, exp)
    res['LP2'] = dict(stat=s, P=pv(s), eq_by_lag={L: int(f[3][L]) for L in range(2, 13)},
                      eq_expected={L: float(exp[3][L]) for L in range(2, 13)})
    print('LP2', [round(x, 1) for x in s], pv(s))
    print({L: (int(f[3][L]), round(float(exp[3][L]), 1)) for L in range(2, 13)})
    json.dump(res, open(ROOT + 'lp2-structure/results/t171.json', 'w'), indent=1)
