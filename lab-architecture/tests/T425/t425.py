# T425: drifting escape rate vs the doublet-gap order. See prereg.md.
import json, numpy as np
R = np.random.default_rng(425); N = 12955; B = 50; nb = N // B + 1; W = np.full(nb, B, float); W[-1] = N - B * (nb - 1)
D = json.load(open('/mnt/project-files/lab-architecture/tests/T356/doublets.json')); D.sort(key=lambda d: d['i'])
pos = np.array([d['i'] for d in D]); n = len(pos); hb = next(d['i'] for d in D if d['half'] == 'B'); HB = 6763
SEC = np.cumsum([0, 729, 1145, 1729, 1903, 1021, 1433, 1680, 3008, 308]); SEC[-1] = N; ex = n * np.diff(SEC) / N
def r1(g): return np.corrcoef(g[:-1], g[1:])[0, 1]
def SG(p): o = np.histogram(p, SEC)[0]; return 2 * (o[o > 0] * np.log(o[o > 0] / ex[o > 0])).sum()
def st(p): g = np.diff(p).astype(float); return r1(g), r1(np.diff(p[p < HB]).astype(float)), r1(np.diff(p[p >= HB]).astype(float)), SG(p)
def paths(s, tau, k):
    a = np.exp(-B / tau); x = np.empty((k, nb)); x[:, 0] = R.normal(size=k); e = R.normal(size=(k, nb)) * np.sqrt(1 - a * a)
    for j in range(1, nb): x[:, j] = a * x[:, j - 1] + e[:, j]
    w = np.exp(s * x) * W; return w / w.sum(1, keepdims=True)
def books(w):
    out = []
    for q in w:
        while True:
            b = R.choice(nb, 2 * n, p=q); p = np.unique(b * B + R.integers(0, B, 2 * n)); p = p[p < N]
            if len(p) >= n: break
        out.append(np.sort(R.choice(p, n, replace=False)))
    return np.array(out)
flatw = np.tile(W / N, (1, 1)); real = st(pos); cnt = lambda p: np.bincount(p // B, minlength=nb).astype(float)
print('LP2: G7 %+.3f, img 17-44 %+.3f, img 45-72 %+.3f, section G %.2f' % real, '| per section', np.histogram(pos, SEC)[0], '| doublets A/B', (pos < HB).sum(), (pos >= HB).sum())
GR = [(s, t) for s in (0.5, 1.0, 1.5) for t in (150, 300, 600, 1200, 2400)]
def line(nm, P):
    X = np.array([st(p) for p in P]); j = (X[:, 0] >= real[0]) & (X[:, 3] <= real[3]); k = len(P)
    print('%-18s G7 median %+.3f, as high %5d | A %5d | B %5d | section rates as even %5d | JOINT %4d of %d' % (nm, np.median(X[:, 0]), (X[:, 0] >= real[0]).sum(), (X[:, 1] >= real[1]).sum(), (X[:, 2] >= real[2]).sum(), (X[:, 3] <= real[3]).sum(), j.sum(), k), flush=True); return int(j.sum())
M = 20000; FB = books(np.tile(W / N, (M, 1))); J = {'flat': line('flat', FB)}; SB = {}
for s, t in GR: P = books(paths(s, t, M)); SB[s, t] = P[:500]; J[s, t] = line('s %.1f tau %d' % (s, t), P)
print('== whole-pattern likelihood ratio, drift over flat'); T = {'LP2': pos[None], 'flat': FB[:500], **SB}; C = {k: np.array([cnt(p) for p in v]) for k, v in T.items()}; LR = {k: [] for k in T}
for s, t in GR:
    acc = {k: [] for k in T}
    for _ in range(10):
        lw = np.log(paths(s, t, 10000) / (W / N))
        for k in T: z = C[k] @ lw.T; m = z.max(1); acc[k].append(m + np.log(np.exp(z - m[:, None]).mean(1)))
    for k in T: a = np.array(acc[k]); m = a.max(0); LR[k].append(m + np.log(np.exp(a - m).mean(0)))
LR = {k: np.array(v) for k, v in LR.items()}; bf = LR['flat'].max(0); q = np.percentile(bf, 99)
for i, g in enumerate(GR): print('s %.1f tau %-5d ratio for LP2 %.3f | flat books with a ratio as high %d/500 | books made with this drift found %d/500' % (*g, np.exp(LR['LP2'][i, 0]), (LR['flat'][i] >= LR['LP2'][i, 0]).sum(), (LR[g].max(0) > q).sum()))
print('best of 15: LP2 %.3f, flat 99th point %.2f, flat books as high %d/500' % (np.exp(LR['LP2'].max()), np.exp(q), (bf >= LR['LP2'].max()).sum()))
print('== leave-out')
def drop(g, bad): k = ~(bad[:-1] | bad[1:]); return np.corrcoef(g[:-1][k], g[1:][k])[0, 1], int(k.sum())
g = np.diff(pos).astype(float); bad = np.isin(g, [400, 712, 537, 553, 390]); print('gaps removed', g[bad].astype(int), 'at', pos[:-1][bad]); o, k = drop(g, bad); print('LP2 without them %+.3f on %d pairs (was %+.3f on %d)' % (o, k, real[0], len(g) - 1))
for h, m in (('img 17-44', pos[:-1] < hb), ('img 45-72', pos[:-1] >= hb)): print('  ', h, '%+.3f on %d pairs' % drop(g[m], bad[m]))
v = []
for p in FB:
    q_ = np.diff(p).astype(float); z = (q_[:-1] - q_.mean()) * (q_[1:] - q_.mean()); b = np.zeros(len(q_), bool)
    for i in np.argsort(-z):
        for j in (i, i + 1):
            if b.sum() < 5: b[j] = True
        if b.sum() >= 5: break
    v.append(drop(q_, b)[0])
v = np.array(v); print('flat books losing their own 5: median %+.3f, as high as LP2 %d of %d' % (np.median(v), (v >= o).sum(), M))
