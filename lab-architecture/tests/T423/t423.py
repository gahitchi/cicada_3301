# T423: leftover hints vs the T422 machine on LP2's own frames. See prereg.md.
import sys, csv, json, numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/lab-architecture')
from bench import machine; T = machine.t422
PR = np.array([2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109])
R = [r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['kind'] == 'rune' and 17 <= int(r['img']) <= 72]
_, cid = np.unique([int(r['clause_gid']) for r in R], return_inverse=True); img = np.array([int(r['img']) for r in R])
LW = np.array([len(w) for w in T.LP2]); ST = np.r_[0, np.cumsum(LW)[:-1]]; wid = np.repeat(np.arange(len(LW)), LW)
HR = img <= 44; HW = np.arange(len(LW)) < T.NA; HC = np.array([HR[np.argmax(cid == k)] for k in range(cid.max() + 1)])
sv = np.ones(60000, bool); sv[:2] = False
for i in range(2, 246): sv[i * i::i] = False if sv[i] else sv[i * i::i]
i6 = np.where(wid[:-6] == wid[6:])[0]; lng = np.where(LW >= 9)[0]
pa = [np.where(LW[d:] == LW[:-d])[0] for d in range(1, 6)]
NM = ['G1', 'G2', 'G3', 'G4', 'G6', 'G7']; M = {'': (HR | True, HW | True, HC | True), 'a': (HR, HW, HC), 'b': (~HR, ~HW, ~HC)}
def meas(c):
    s = np.bincount(cid, PR[c]).astype(int); odd = np.bincount(wid, c).astype(int) % 2 == 1; f, l = c[ST], c[ST + LW - 1]; out = []
    dbl = np.where(c[1:] == c[:-1])[0]
    for h, (mr, mw, mc) in M.items():
        a = lng[mw[lng]]; g = np.diff(dbl[mr[dbl]])
        out += [(f[a] == l[a]).sum(), (s[mc] == 1033).sum(), sv[s[mc]].sum(),
                sum((odd[p] & odd[p + d] & (f[p] == f[p + d]) & mw[p] & mw[p + d]).sum() for d, p in zip(range(1, 6), pa)),
                (c[i6] == c[i6 + 6])[mr[i6]].sum(), np.corrcoef(g[:-1], g[1:])[0, 1]]
    return [float(x) for x in out]
BARE = {**T.BASE}; FULL = machine.RULES
def job(a):
    o, seed = a; rng = np.random.default_rng(seed)
    ws = T.build(o, rng, text=[rng.integers(0, 29, n).tolist() for n in LW]); return meas(np.concatenate(ws))
def j12(a):
    o, seed = a; rng = np.random.default_rng(seed); st = rng.integers(len(T.P))
    L = np.array([len(w) for w in T.order([T.P[(st + i) % len(T.P)] for i in range(T.NW)], {**T.BASE, **o}, rng)], float)
    return [T.lag(L[:T.N16], 12), T.lag(L[:T.NA], 12), T.lag(L[T.NA:T.N16], 12)]
if __name__ == '__main__':
    N = int(sys.argv[1]); real = meas(np.concatenate(T.LP2)); K = [n + h for h in M for n in NM]; low = ('G1', 'G4', 'G6'); res = {'LP2': dict(zip(K, real))}
    print('LP2', {k: round(v, 3) for k, v in zip(K, real)}, '| 9+ words', len(lng), HW[lng].sum(), '| clauses', len(HC), HC.sum())
    with Pool(4) as p:
        for q, (nm, o) in enumerate((('BARE', BARE), ('FULL', FULL), ('FULL minus first-rune', {**FULL, 'first': 0.0}))):
            X = np.array(p.map(job, [(o, [423, q, i]) for i in range(N)], chunksize=20)); print('==', nm); res[nm] = {}
            for i, k in enumerate(K):
                lo = k[:2] in low; r = int((X[:, i] <= real[i]).sum() if lo else (X[:, i] >= real[i]).sum()); res[nm][k] = [float(np.median(X[:, i])), float(X[:, i].mean()), r]
                print('  %-4s LP2 %7.3f | machine median %7.3f mean %7.3f | as %s: %d/%d' % (k, real[i], np.median(X[:, i]), X[:, i].mean(), 'low ' if lo else 'high', r, N))
        L = LW.astype(float); r12 = [T.lag(L[:T.N16], 12), T.lag(L[:T.NA], 12), T.lag(L[T.NA:T.N16], 12)]; print('== G5 step 12, LP2 s1-s6 / img 17-44 / img 45-49:', np.round(r12, 3))
        for q, (nm, o) in enumerate((('shuffle', {}), ('fixed 12-block', {'order': 'split'}), ('fixed + 1 in 5 moved', {'order': 'split', 'mix': 0.2}))):
            X = np.array(p.map(j12, [(o, [4235, q, i]) for i in range(N)])); res['G5 ' + nm] = [[float(np.median(X[:, i])), int((X[:, i] >= r12[i]).sum()), int((X[:, i] <= r12[i]).sum())] for i in range(3)]
            print('  %-22s' % nm, ' | '.join('median %+.3f, as high %d, as low %d of %d' % (*v, N) for v in res['G5 ' + nm]))
    json.dump(res, open('/mnt/project-files/lab-architecture/tests/T423/T423_raw.json', 'w'), indent=1)
