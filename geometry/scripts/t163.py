"""T163: known number streams laid along geometric paths on each page (PREREG_T160-T164). Order-free statistic: IoC of the decode."""
import sys, json, numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/geometry/scripts')
from geolib import *

def _primes(n):
    s = np.ones(n, bool); s[:2] = False
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]
M = 20000
PR = _primes(400000)[:M].astype(np.int64)
n = np.arange(M, dtype=np.int64)
FIB = np.zeros(M, np.int64); FIB[1] = 1
for i in range(2, M): FIB[i] = (FIB[i - 1] + FIB[i - 2]) % 29
STREAMS = {'primes': PR % 29, 'phi(p)': (PR - 1) % 29, 'n': n % 29, 'n^2': (n * n) % 29, 'triangular': (n * (n + 1) // 2) % 29,
           'fibonacci': FIB, 'p mod 1033': (PR % 1033) % 29, 'p mod 3301': (PR % 3301) % 29}

def spiral_rank(L, Wd):
    """clockwise inward spiral over an L x Wd grid; returns dict (row,col)->order"""
    top, bot, left, right, k, out = 0, L - 1, 0, Wd - 1, 0, {}
    while top <= bot and left <= right:
        for c in range(left, right + 1): out[(top, c)] = k; k += 1
        top += 1
        for r in range(top, bot + 1): out[(r, right)] = k; k += 1
        right -= 1
        if top <= bot:
            for c in range(right, left - 1, -1): out[(bot, c)] = k; k += 1
            bot -= 1
        if left <= right:
            for r in range(bot, top - 1, -1): out[(r, left)] = k; k += 1
            left += 1
    return out

def path_ranks():
    P = {}
    sortkeys = {
        'reading (calibration)': lambda i: (LINE[i], C[i]),
        'reverse reading': lambda i: (-LINE[i], -C[i]),
        'columns down L-R': lambda i: (C[i], LINE[i]),
        'columns up L-R': lambda i: (C[i], -LINE[i]),
        'columns down R-L': lambda i: (-C[i], LINE[i]),
        'columns from line end, down': lambda i: (CE[i], LINE[i]),
        'column snake': lambda i: (C[i], LINE[i] if C[i] % 2 == 0 else -LINE[i]),
        'boustrophedon': lambda i: (LINE[i], C[i] if LINE[i] % 2 == 0 else -C[i]),
        'anti-diagonals': lambda i: (LINE[i] + C[i], LINE[i]),
        'diagonals': lambda i: (C[i] - LINE[i], LINE[i]),
        'x-columns (54px)': lambda i: (X[i] // 54, LINE[i]),
    }
    for name, f in sortkeys.items():
        r = np.zeros(N, np.int64)
        for p in PAGES:
            ix = np.nonzero(PAGE == p)[0]; order = sorted(ix, key=f); r[order] = np.arange(len(ix))
        P[name] = r
    r = np.zeros(N, np.int64)
    for p in PAGES:
        ix = np.nonzero(PAGE == p)[0]; sp = spiral_rank(LINE[ix].max() + 1, C[ix].max() + 1)
        order = sorted(ix, key=lambda i: sp[(LINE[i], C[i])]); r[order] = np.arange(len(ix))
    P['spiral inward clockwise'] = r
    return P
PATHS = path_ranks()
PSTART = np.array([np.nonzero(PAGE == p)[0][0] for p in PAGES])[PIDX]   # page offset in the book
S_PAGE = 301; S_CONT = 5001

def ioc_scan(c, rank, S, sign, svals):
    best = (-1, None)
    for a in range(0, len(svals), 400):
        ss = svals[a:a + 400]
        K = S[rank[None, :] + ss[:, None]]
        m = (c[None, :] - sign * K) % 29
        cnt = np.bincount((np.arange(len(ss))[:, None] * 29 + m).ravel(), minlength=len(ss) * 29).reshape(-1, 29)
        ioc = (cnt * (cnt - 1)).sum(1) / (N * (N - 1)) * 29
        j = ioc.argmax()
        if ioc[j] > best[0]: best = (float(ioc[j]), int(ss[j]))
    return best

def search(c):
    out = {}
    for pn, r in PATHS.items():
        for sn, S in STREAMS.items():
            for sign in (1, -1):
                out[(pn, sn, sign, 'per page')] = ioc_scan(c, r, S, sign, np.arange(S_PAGE))
                out[(pn, sn, sign, 'continuous')] = ioc_scan(c, r + PSTART, S, sign, np.arange(S_CONT))
    return out

def _job(seed):
    v = REAL if seed < 0 else np.random.default_rng(seed).permutation(REAL)
    res = search(v); return seed, max(res.values())[0], {' | '.join(map(str, k)): v for k, v in res.items()}

if __name__ == '__main__':
    import time; t = time.time()
    nnull = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    with Pool(4) as pool: rs = pool.map(_job, [-1] + list(range(1630, 1630 + nnull)))
    real = rs[0]; nulls = [r[1] for r in rs[1:]]
    top = sorted(real[2].items(), key=lambda kv: -kv[1][0])[:12]
    out = dict(real_max=real[1], null_max=nulls, p_family=(1 + sum(x >= real[1] for x in nulls)) / (1 + len(nulls)), top=top, all=real[2])
    json.dump(out, open('/mnt/project-files/geometry/results/t163_real.json', 'w'), indent=1)
    print('real max IoC*29', real[1], 'null max', np.mean(nulls), np.max(nulls), 'p', out['p_family'])
    for k, v in top: print(k, v)
    print('secs', time.time() - t)
