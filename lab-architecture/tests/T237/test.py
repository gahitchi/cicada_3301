"""T237: position key k = R[row] + K[col] on fixed grids (see prereg.md)."""
import sys, csv, json, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture'); sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T211')
from multiprocessing import Pool
from bench import data, lm, warmth
import t211lib
sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T237')
from fitem import fit_em
U = np.asarray(t211lib.U, float)   # English unigram log-ratio per rune value (as used by sw kernels)
L2 = data.lp2(); C = L2.c.astype(np.int64); N = len(C)
RA = [r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['kind'] == 'rune' and r['part'] == 'LP2' and r['solved'] == 'False']
LINE = np.array([int(r['line_gid']) for r in RA]); PAGE = np.array([int(r['page']) for r in RA])
_, LINEIX = np.unique(LINE, return_inverse=True)
POSINLINE = np.zeros(N, int)
for i in range(1, N): POSINLINE[i] = POSINLINE[i - 1] + 1 if LINEIX[i] == LINEIX[i - 1] else 0
def grids():
    G = {}
    idx = np.arange(729)
    G['G1_27x27'] = (idx, idx // 27, idx % 27, None)
    G['G2_9x81'] = (idx, idx // 81, idx % 81, None)
    G['G3_81x9'] = (idx, idx // 9, idx % 9, None)
    allx = np.arange(N)
    G['G4_lines'] = (allx, LINEIX, POSINLINE, None)
    G['G5_lines_perpage'] = (allx, LINEIX, POSINLINE, PAGE)
    return G
GRIDS = grids()
def fit(c, rows, cols, groups, sign, rng, restarts=30, iters=12):
    """maximise sum U[p], p = c - R[row] - K[group, col] (vig) or R + K - c (beau). Returns best decrypt and loglik."""
    s = 1 if sign == 'vig' else -1
    gk = np.zeros(len(c), int) if groups is None else np.unique(groups, return_inverse=True)[1]
    nr, nc, ng = rows.max() + 1, cols.max() + 1, gk.max() + 1
    best = (-1e18, None)
    Ut = np.array([np.roll(U, t) for t in range(29)])       # Ut[t][x] = U[(x - t) % 29]
    for _ in range(restarts):
        R = rng.integers(0, 29, nr); K = rng.integers(0, 29, (ng, nc))
        for _ in range(iters):
            base = (s * c - K[gk, cols]) % 29                 # p + R (vig) ; for beau p = R + K - c -> base = K - c handled via s
            if s == -1: base = (K[gk, cols] - c) % 29
            # choose R per row: vig p = base - R ; beau p = base + R
            M = np.zeros((nr, 29))
            for t in range(29):
                np.add.at(M[:, t], rows, U[(base - t) % 29] if s == 1 else U[(base + t) % 29])
            R = M.argmax(1)
            base2 = (c - R[rows]) % 29 if s == 1 else (R[rows] - c) % 29
            M2 = np.zeros((ng * nc, 29)); key = gk * nc + cols
            for t in range(29):
                np.add.at(M2[:, t], key, U[(base2 - t) % 29] if s == 1 else U[(base2 + t) % 29])
            K = M2.argmax(1).reshape(ng, nc)
        p = (c - R[rows] - K[gk, cols]) % 29 if s == 1 else (R[rows] + K[gk, cols] - c) % 29
        ll = float(U[p].sum())
        if ll > best[0]: best = (ll, p)
    return best
def synth(rng, n):
    p = np.array(lm.heldout_text(n + 5, rng)); out = np.zeros(n, np.int64); last = -1
    for i in range(n):
        while True:
            y = int((p[i] + rng.integers(0, 29)) % 29)
            if y != last or rng.random() > 0.8: break
        out[i] = y; last = y
    return out
def planted(rng, gname):
    ix, rows, cols, groups = GRIDS[gname]; n = len(ix); p = np.array(lm.heldout_text(n + 5, rng))[:n]
    gk = np.zeros(n, int) if groups is None else np.unique(groups, return_inverse=True)[1]
    R = rng.integers(0, 29, rows.max() + 1); K = rng.integers(0, 29, (gk.max() + 1, cols.max() + 1))
    k = (R[rows] + K[gk, cols]) % 29; out = np.zeros(n, np.int64); last = -1
    for i in range(n):
        y = int((p[i] + k[i]) % 29)
        while y == last and rng.random() < 0.8: y = int((y + rng.integers(1, 29)) % 29)
        out[i] = y; last = y
    return out
def job(spec):
    kind, gname, sign, seed = spec; rng = np.random.default_rng(seed); ix, rows, cols, groups = GRIDS[gname]
    c = C[ix] if kind == 'real' else synth(rng, len(ix)) if kind == 'null' else planted(rng, gname)
    ll, p = fit_em(c, rows, cols, groups, sign, rng, U, restarts=4 if len(ix) > 1000 else 30)
    m = warmth.meter(p)
    return dict(kind=kind, grid=gname, sign=sign, seed=seed, ll=ll, f=m['f'], longest=m['longest'], llr=m['llr'])
if __name__ == '__main__':
    import os
    NN = int(os.environ.get('NNULL', 100))
    specs = [('real', g, s, 0) for g in GRIDS for s in ('vig', 'beau')]
    specs += [('null', g, 'vig', 23700 + k) for g in GRIDS for k in range(NN)]
    specs += [('control', g, 'vig', 23800 + k) for g in GRIDS for k in range(3)]
    with Pool(4) as p: R = p.map(job, specs, chunksize=2)
    out = dict(rows=R)
    summ = {}
    for g in GRIDS:
        nl = np.array([r['llr'] for r in R if r['kind'] == 'null' and r['grid'] == g])
        for s in ('vig', 'beau'):
            r = [x for x in R if x['kind'] == 'real' and x['grid'] == g and x['sign'] == s][0]
            summ[f'{g}_{s}'] = dict(real_llr=r['llr'], real_f=r['f'], longest=r['longest'], null_mean=float(nl.mean()), null_max=float(nl.max()), P=float(np.mean(nl >= r['llr'])))
        cl = [x for x in R if x['kind'] == 'control' and x['grid'] == g]
        if cl: summ[f'{g}_controls'] = [dict(llr=x['llr'], f=x['f'], recovered=bool(x['llr'] > nl.max())) for x in cl]
    out['summary'] = summ
    json.dump(out, open('/mnt/project-files/lab-architecture/tests/T237/result.json', 'w'), indent=1); print(json.dumps(summ, indent=1))
