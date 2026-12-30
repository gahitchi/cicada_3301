# T425 POST-HOC: the frozen leave-out removed T390's named gaps from LP2 but each fake book's own top contributors. Same rule for both here.
import json, numpy as np
R = np.random.default_rng(4250); pos = np.array(sorted(d['i'] for d in json.load(open('/mnt/project-files/lab-architecture/tests/T356/doublets.json')))); N = 12955
def corr(g, b): k = ~(b[:-1] | b[1:]); return np.corrcoef(g[:-1][k], g[1:][k])[0, 1]
def top(g):
    z = (g[:-1] - g.mean()) * (g[1:] - g.mean()); b = np.zeros(len(g), bool)
    for i in np.argsort(-z):
        for j in (i, i + 1):
            if b.sum() < 5: b[j] = True
        if b.sum() >= 5: break
    return b
def long5(g): b = np.zeros(len(g), bool); b[np.argsort(-g)[:5]] = True; return b
G = np.array([np.diff(np.sort(R.choice(N, 86, replace=False))) for _ in range(20000)], float); g = np.diff(pos).astype(float)
z = (g[:-1] - g.mean()) * (g[1:] - g.mean()); t = np.argsort(-z)[:5]; print('top 5 pairs', [(int(g[i]), int(g[i + 1]), int(pos[i])) for i in t], 'share of sum %.2f' % (z[t].sum() / z.sum()))
for nm, f in (('own 5 most contributing gaps', top), ('own 5 longest gaps', long5)):
    b = f(g); o = corr(g, b); v = np.array([corr(x, f(x)) for x in G]); m = pos[:-1] < 6763
    print(nm, '| LP2 removes', g[b].astype(int), 'left %+.3f (img 17-44 %+.3f, img 45-72 %+.3f)' % (o, corr(g[m], b[m]), corr(g[~m], b[~m])), '| fake median %+.3f, as high %d of 20000' % (np.median(v), (v >= o).sum()))
