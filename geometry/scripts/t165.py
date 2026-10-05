"""T165: generator reseeded at every printed line (PREREG_T165). Keys depend only on the hypothesis, so they are built once and
scored on the real ciphertext, 5 within-line shuffles and 3 planted controls."""
import sys, json, ctypes, csv, numpy as np, time
sys.path.insert(0, '/mnt/project-files/geometry/scripts'); sys.path.insert(0, '/mnt/project-files/book-seeded-prng/scripts')
from geolib import *
import bsplib as B
L = ctypes.CDLL('/mnt/project-files/geometry/scripts/libt165.so'); L.set_keylimit(200)
NK = 40
_R = sorted([r for r in csv.DictReader(open(ROOT + '/atomic/runes.csv')) if r['kind'] == 'rune' and r['part'] == 'LP2' and r['solved'] != 'True'],
            key=lambda r: int(r['rune_gid']))
LINES = np.unique(GLINE)
LIX = [np.nonzero(GLINE == gl)[0] for gl in LINES]
first = np.array([ix[0] for ix in LIX])
lpage = PAGE[first]; lline = LINE[first]; lgid = np.array([int(_R[i]['line_gid']) for i in first]); lrg = np.array([int(_R[i]['rune_gid']) for i in first])
g = np.arange(len(LINES))
SEEDS = {'g': g, 'g+1': g + 1, 'book line': lgid, 'book line+1': lgid + 1, 'line in page': lline, 'line in page+1': lline + 1,
         'stream index of line start': first, 'book rune index of line start': lrg, 'g*29': g * 29, 'g*3301': g * 3301}
for nm, P in (('page', lpage), ('lp2 page', lpage - 15), ('image', lpage + 2)):
    for mul in (100, 1000):
        SEEDS[f'{nm}*{mul}+line'] = P * mul + lline; SEEDS[f'{nm}*{mul}+line+1'] = P * mul + lline + 1
for b in (13, 17, 29, 761, 1033, 1729, 3301, 1000, 10000, 2012, 2013, 2014, 2016): SEEDS[f'{b}+g'] = b + g
assert len(SEEDS) == 35, len(SEEDS)

def line_keys(fam, seed, m, cm3):
    W = B.raw(fam, B.init_words(fam, int(seed)), n=200); out = np.zeros(NK, np.int32)
    n = L.line_keys(m, B.FAM[fam]['cf'], cm3, W.ctypes.data_as(ctypes.c_void_p), NK, out.ctypes.data_as(ctypes.c_void_p))
    return out[:n]

def build():
    H = {}
    for fam in B.FAM:
        for sn, S in SEEDS.items():
            Ws = [B.raw(fam, B.init_words(fam, int(s)), n=200) for s in S]
            for m in sorted(set(B.FAM[fam]['maps'])):
                for cm3 in (0, 1):
                    K = np.zeros(N, np.int8); ok = True
                    for li, W in enumerate(Ws):
                        out = np.zeros(NK, np.int32)
                        n = L.line_keys(m, B.FAM[fam]['cf'], cm3, W.ctypes.data_as(ctypes.c_void_p), NK, out.ctypes.data_as(ctypes.c_void_p))
                        ix = LIX[li]
                        if n < len(ix): ok = False; break
                        K[ix] = out[:len(ix)]
                    if ok: H[(fam, sn, m, cm3)] = K
    return H

EARLY = C < 8
def ioc(x):
    n = np.bincount(x, minlength=29); return (n * (n - 1)).sum() / (len(x) * (len(x) - 1)) * 29
def score(c, H):
    best = {}
    for h, K in H.items():
        for mode in (0, 1, 2):
            p = (c - K) % 29 if mode == 0 else ((c + K) % 29 if mode == 1 else (K - c) % 29)
            best[h + (mode,)] = (ioc(p), ioc(p[EARLY]))
    return best

def shuffle_in_lines(c, rng):
    c = c.copy()
    for ix in LIX: c[ix] = rng.permutation(c[ix])
    return c

def plant(H_spec, mode, rng, p):
    fam, sn, m = H_spec; c = np.zeros(N, int); prev = -1
    for li, gl in enumerate(LINES):
        ks = line_keys(fam, SEEDS[sn][li], m, 0); j = 0
        for i in LIX[li]:
            k = ks[j]; j += 1
            x = (p[i] + k) % 29 if mode == 0 else ((p[i] - k) % 29 if mode == 1 else (k - p[i]) % 29)
            while x == prev and rng.random() < 0.81 and j < len(ks):
                k = ks[j]; j += 1; x = (p[i] + k) % 29 if mode == 0 else ((p[i] - k) % 29 if mode == 1 else (k - p[i]) % 29)
            c[i] = x; prev = x
    return c

if __name__ == '__main__':
    t = time.time(); H = build(); print('hypotheses', len(H), 'x 3 modes', round(time.time() - t), 's', flush=True)
    from controls import plain
    rng = np.random.default_rng(165); p = plain(7)
    out = {}
    def summ(name, c):
        s = score(c, H); ka = max(s, key=lambda k: s[k][0]); ke = max(s, key=lambda k: s[k][1])
        out[name] = dict(best_all=[list(map(str, ka)), s[ka][0]], best_early=[list(map(str, ke)), s[ke][1]])
        print(name, 'all', ka, round(s[ka][0], 4), '| early', ke, round(s[ke][1], 4), flush=True)
        return s[ka][0], s[ke][1]
    for spec, mode in ((('java', 'book line', 7), 0), (('py3', '3301+g', 0), 1), (('glibc', 'page*100+line', 10), 2)):
        summ(f'control {spec} mode {mode}', plant(spec, mode, rng, p))
    real = summ('REAL', REAL)
    nul = [summ(f'null {s}', shuffle_in_lines(REAL, np.random.default_rng(900 + s))) for s in range(5)]
    na = np.array([x[0] for x in nul]); ne = np.array([x[1] for x in nul])
    out['gate'] = dict(z_all=(real[0] - na.mean()) / na.std(ddof=1), z_early=(real[1] - ne.mean()) / ne.std(ddof=1),
                       real_above_all_nulls=[bool(real[0] > na.max()), bool(real[1] > ne.max())])
    print(out['gate'])
    json.dump(out, open('/mnt/project-files/geometry/results/t165.json', 'w'), indent=1, default=float)
    print('secs', round(time.time() - t))
