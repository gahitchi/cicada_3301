# T429: copying from 5 back vs write-twice-keep-better. See prereg.md.
import sys, numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T428'); import t428 as A; T = A.T
src = open(A.__file__).read().replace("blk = o['piece'][0] == 2", "blk = U() < o['pp']").replace("KEEP = dict(", "KEEP = dict(pp=1.0, ")
M = {'__name__': 'm', '__file__': A.__file__}; exec(src, M); write = M['write']
V = {'COPY-1': dict(pp=0.0, echo=0.044), 'COPY-MIX': dict(pp=0.5, echo=0.0293), 'COPY-2': dict(pp=1.0, echo=0.022), 'DRAFTS': dict(drafts=1, echo=0.0, aff=0.0, check=0)}
L = np.array(A.LW); n = len(L); X0 = np.full((n, L.max()), -1); NM = list(V); NA = T.NA; q = lambda a, b: a / max(b, 1)
def feats(ws):
    X = X0.copy()
    for i, w in enumerate(ws): X[i, :len(w)] = w
    ev = np.array([sum(w) % 2 == 0 for w in ws]); ok = X[:, 5:] >= 0; e = (X[:, :-5] == X[:, 5:]) & ok; E = e[ev]; LE = L[ev]; tot = E.sum()
    h6 = ((X[:, 6:] == (24 - 2 * X[:, :-6]) % 29) & (X[:, 6:] >= 0)).sum(1); t6 = np.maximum(L - 6, 0); k = e.sum(1); ec = k > 0
    adj = (e[:, :-1] & e[:, 1:]).any(1); pa = lambda m: [(e[m][:, :-1] & e[m][:, 1:]).sum(), (e[m][:, :-1] & ok[m][:, 1:]).sum()]; al = np.ones(n, bool); hA = np.arange(n) < NA
    r6 = lambda m: q(h6[m].sum(), t6[m].sum()); big = ev & (h6 > 0)
    P = [q(*pa(ev)), q((adj & (k >= 2) & ev).sum(), ((k >= 2) & ev).sum())]
    S = [q(E[:, 0].sum(), tot), q(E[np.arange(len(LE))[LE > 5], LE[LE > 5] - 6].sum(), tot), q(E[LE >= 9].sum(), tot)]
    F = [q(((X[:, 10:] == X[:, :-10]) & (X[:, 10:] >= 0))[ev].sum(), (X[:, 10:] >= 0)[ev].sum()), float((E[:, :-2] & E[:, 1:-1] & E[:, 2:]).sum()), q(((k >= 2) & ~adj & ev).sum(), (ec & ev).sum()), r6(ev & ec) - r6(ev & ~ec), r6(~ev & ec) - r6(~ev & ~ec),
         q(e[big & (L < 9)].sum(), ok[big & (L < 9)].sum()), q(e[big & (L >= 9)].sum(), ok[big & (L >= 9)].sum()), q((E[:, 0] & E[:, 1]).sum(), E[:, 0].sum())]
    return [float(x) for x in P + S + F + pa(al) + pa(hA) + pa(~hA)]
def job(a): v, s = a; R = np.random.default_rng([429, v, s]); return feats(write(V[NM[v]], R, text=[R.integers(0, 29, k).tolist() for k in L]))
def fit(a): v, s = a; return T.measure(write(V[NM[v]], np.random.default_rng([4290, v, s])))
if __name__ == '__main__':
    with Pool(4) as pool:
        D = [np.array(pool.map(job, [(v, s) for s in range(1600)], chunksize=20)) for v in range(4)]
        for v in (0, 1):
            Y = np.array(pool.map(fit, [(v, s) for s in range(300)], chunksize=5)); lo, hi = np.percentile(Y, [2.5, 97.5], axis=0); bad = [T.CELLS[j] for j in range(T.nC) if not lo[j] <= T.REAL[j] <= hi[j]]
            Z = Y[:, :12]; ic = np.linalg.pinv(np.cov(Z.T)); d = lambda z: (z - Z.mean(0)) @ ic @ (z - Z.mean(0)); dr = d(T.REAL[:12]); print('fit %-9s cells out %d %s | odder books %d/300' % (NM[v], len(bad), bad, sum(d(z) >= dr for z in Z)))
    N = ['piece share', '2+ side by side', 'first slot', 'last slot', '9+ runes', '10 back', 'runs of 3', '2 apart', '24-2c in echo words, even', 'same, odd', 'echo in 24-2c words 7-8', 'same 9+', 'piece opens word']
    print('means', *['\n  %-26s %s' % (N[i], ' '.join('%s %.3f' % (NM[v], D[v][:, i].mean()) for v in range(4))) for i in range(13)])
    for nm, ix in (('PIECES (seen)', [0, 1]), ('PLACE (partly seen)', [2, 3, 4]), ('FRESH', list(range(5, 13))), ('ALL', list(range(13)))):
        for v in range(3):
            a, b = D[3][:, ix], D[v][:, ix]; S = (np.cov(a[:800].T) + np.cov(b[:800].T)) / 2; sd = np.sqrt(np.diag(S)) + 1e-9; w = np.linalg.pinv(S / np.outer(sd, sd) + 1e-3 * np.eye(len(ix))) @ ((b[:800].mean(0) - a[:800].mean(0)) / sd) / sd; x, y = a[800:] @ w, b[800:] @ w
            print('%-20s DRAFTS vs %-9s copy caught %.3f, drafts caught %.3f (at 1 in 20)' % (nm, NM[v], (y > np.percentile(x, 95)).mean(), (x < np.percentile(y, 5)).mean()))
    for h, (a, b), i in (('whole 9/67', (9, 67), 13), ('img 17-44 4/41', (4, 41), 15), ('img 45-72 5/26', (5, 26), 17)):
        print('seen', h, '|', ' | '.join('%s: count as high %d, share as high %d, share within 0.02 %d of 1600' % (NM[v], (D[v][:, i] >= a).sum(), (D[v][:, i] / np.maximum(D[v][:, i + 1], 1) >= a / b).sum(), (abs(D[v][:, i] / np.maximum(D[v][:, i + 1], 1) - a / b) <= .02).sum()) for v in range(4)))
