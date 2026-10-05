"""T160 (same spot / mirrors), T161 (f(row)+g(col)), T162 (tiled 2-D key), T164 (rings, sectors, diagonals). See PREREG_T160-T164."""
import sys, json, numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/geometry/scripts')
from geolib import *

PHI = (1 + 5 ** .5) / 2
# ---------- class partitions (T160 spots, T162 tiles, T164 figures) ----------
CLS = {}            # name -> (classes, exclude_same or None)
CLS['T160 spot line,c'] = (keyof(LINE, C), PAGE)
CLS['T160 spot line,c_end'] = (keyof(LINE, CE), PAGE)
CLS['T160 spot line,xbin54'] = (keyof(LINE, X // 54), PAGE)
for lk, L in (('page-line', LINE), ('global-line', GLINE)):
    for a in range(1, 33):
        for b in range(1, 13):
            if a == 1 and b == 1: continue
            if lk == 'global-line' and b == 1: continue
            CLS[f'T162 tile c%{a} {lk}%{b}'] = (keyof(C % a, L % b), None)
for cname, (cx, cy) in {'centre': (1200, 1800), 'golden(1483,2225)': (2400 / PHI, 3600 / PHI), 'golden(917,1375)': (2400 - 2400 / PHI, 3600 - 3600 / PHI)}.items():
    r = np.hypot(X - cx, Y - cy)
    for w in (54, 94, 188):
        CLS[f'T164 rings {cname} w{w}'] = (keyof(np.rint(r / w).astype(int)), None)
        CLS[f'T164 rings {cname} w{w} per page'] = (keyof(PAGE, np.rint(r / w).astype(int)), None)
ang = np.arctan2(Y - 1800, X - 1200)
for k in (8, 12, 13, 29):
    CLS[f'T164 sectors {k}'] = (keyof(np.floor((ang + np.pi) / (2 * np.pi) * k).astype(int) % k), None)
CLS['T164 diag line+c shared'] = (keyof(LINE + C), None)
CLS['T164 diag line-c shared'] = (keyof(LINE - C), None)
CLS['T164 diag line+c per page'] = (keyof(PAGE, LINE + C), None)
CLS['T164 diag line-c per page'] = (keyof(PAGE, LINE - C), None)

# ---------- explicit mirror pairs (T160) ----------
def _pairs():
    idx = {(PAGE[i], LINE[i], C[i]): i for i in range(N)}
    P = {k: ([], []) for k in ('T160 mirror in-line L-R', 'T160 mirror page top-bottom', 'T160 mirror page point', 'T160 facing pages same spot', 'T160 facing pages L-R mirror')}
    nxt = dict(zip(PAGES[:-1], PAGES[1:]))
    nl = {(PAGE[i], LINE[i]): NL[i] for i in range(N)}
    for i in range(N):
        p, l, c, L = PAGE[i], LINE[i], C[i], LPP[i]
        def add(k, key):
            j = idx.get(key)
            if j is not None and j > i: P[k][0].append(i); P[k][1].append(j)
        add('T160 mirror in-line L-R', (p, l, NL[i] - 1 - c))
        add('T160 mirror page top-bottom', (p, L - 1 - l, c))
        ml = (p, L - 1 - l)
        if ml in nl: add('T160 mirror page point', (p, L - 1 - l, nl[ml] - 1 - c))
        if p in nxt:
            q = nxt[p]; add('T160 facing pages same spot', (q, l, c))
            if (q, l) in nl: add('T160 facing pages L-R mirror', (q, l, nl[(q, l)] - 1 - c))
    return {k: (np.array(a), np.array(b)) for k, (a, b) in P.items()}
PAIRS = _pairs()

# ---------- T161 line matrices ----------
NLINES = GLINE.max() + 1; W = int(NL.max())
def linemat(v, from_end):
    M = -np.ones((NLINES, W), int)
    col = (W - 1 - CE) if from_end else C
    M[GLINE, col] = v; return M
LPAGE = np.array([PAGE[GLINE == g][0] for g in range(NLINES)])
def t161(v):
    out = {}
    for fe in (False, True):
        M = linemat(v, fe); eqA = totA = eqS = totS = 0
        for a in range(NLINES - 1):
            B = M[a + 1:]; ok = (B >= 0) & (M[a] >= 0)
            d = np.where(ok, (M[a] - B) % 29, 29)
            rows = np.repeat(np.arange(B.shape[0]), W)
            cnt = np.bincount(rows * 30 + d.ravel(), minlength=B.shape[0] * 30).reshape(-1, 30)[:, :29]
            e = (cnt * (cnt - 1)).sum(1) / 2; n = ok.sum(1); t = n * (n - 1) / 2
            # drop adjacent-column pairs: the skip rule makes in-line lag-1 differences avoid 0 in both lines (false match excess)
            adj = ok[:, 1:] & ok[:, :-1]
            e = e - ((d[:, 1:] == d[:, :-1]) & adj).sum(1); t = t - adj.sum(1)
            same = LPAGE[a + 1:] == LPAGE[a]
            eqA += e.sum(); totA += t.sum(); eqS += e[same].sum(); totS += t[same].sum()
        tag = 'from end' if fe else 'from start'
        out[f'T161 f(row)+g(col) all line pairs, cols {tag}'] = eqA / totA
        out[f'T161 f(row)+g(col) same-page pairs, cols {tag}'] = eqS / totS
    return out

def stats(v, with161=True):
    out = {k: pair_rate(v, c, ex) for k, (c, ex) in CLS.items()}
    out.update({k: mirror_rate(v, a, b) for k, (a, b) in PAIRS.items()})
    if with161: out.update(t161(v))
    return out

def _perm(args):
    seed, v, with161 = args
    rng = np.random.default_rng(seed); return stats(rng.permutation(v), with161)

def evaluate(v, nperm, n161, seed0=0, procs=4):
    real = stats(v)
    with Pool(procs) as pool:
        nul = pool.map(_perm, [(seed0 + s, v, s < n161) for s in range(nperm)])
    keys = list(real)
    res = {}
    for k in keys:
        arr = np.array([d[k] for d in nul if k in d])
        res[k] = dict(real=real[k], mean=arr.mean(), sd=arr.std(ddof=1), n=len(arr), z=(real[k] - arr.mean()) / arr.std(ddof=1),
                      p=(1 + (arr >= real[k]).sum()) / (1 + len(arr)))
    # family-wise per test: max z of each test family vs per-permutation max z
    fam = {}
    for T in ('T160', 'T161', 'T162', 'T164'):
        ks = [k for k in keys if k.startswith(T)]
        rz = max(res[k]['z'] for k in ks)
        use = [d for d in nul if all(k in d for k in ks)]
        mz = np.array([max((d[k] - res[k]['mean']) / res[k]['sd'] for k in ks) for d in use])
        best = max(ks, key=lambda k: res[k]['z'])
        fam[T] = dict(best=best, max_z=rz, p_family=(1 + (mz >= rz).sum()) / (1 + len(mz)), null_maxz_95=float(np.quantile(mz, .95)), n=len(mz))
    return res, fam

if __name__ == '__main__':
    import time; t = time.time()
    nperm = int(sys.argv[1]) if len(sys.argv) > 1 else 1000; n161 = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    res, fam = evaluate(REAL, nperm, n161)
    json.dump(dict(res=res, fam=fam), open('/mnt/project-files/geometry/results/t160_real.json', 'w'), indent=1, default=float)
    for T, f in fam.items(): print(T, f)
    for k in sorted(res, key=lambda k: -res[k]['z'])[:15]: print(f"{k:55s} real {res[k]['real']:.5f} null {res[k]['mean']:.5f} z {res[k]['z']:.2f} p {res[k]['p']:.3f}")
    print('secs', time.time() - t)
