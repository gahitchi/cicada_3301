# T424: technique shapes from earlier puzzles vs LP2 and the T422 machine. See prereg.md.
import sys, json, numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/lab-architecture'); sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T423')
import t423 as H; T, machine, LW, wid, PR = H.T, H.machine, H.LW, H.wid, H.PR
N = 2000; rng = np.random.default_rng(424); c0 = np.concatenate(T.LP2); par0 = np.bincount(wid, c0).astype(int) % 2; NA = T.NA; HW = H.HW
P = T.P; KEY = np.array([1, 7, 3, 6, 2, 5, 4]) - 1; res = {}
print('== A word order'); n = T.N16
def idx(kind, inv, r):
    b = 7 if '7' in kind else 14; pm = KEY if b == 7 else r.permutation(b)
    if inv: pm = np.argsort(pm)
    i = np.arange(n)
    if kind[0] == 'b':
        for s in range(0, n - b + 1, b): i[s:s + b] = s + pm
        return i
    j = np.concatenate([i[k::b] for k in pm]); return np.argsort(j) if inv else j
L0 = LW.astype(float); real = T.lag(L0[:n], 12); print('LP2 step 12 s1-s6 %+.3f' % real)
for kind in ('block7', 'block14', 'columns7', 'columns14'):
    for inv in (0, 1):
        v = []
        for _ in range(N):
            s = rng.integers(len(P)); L = np.array([len(P[(s + i) % len(P)]) for i in range(n)], float); v.append(T.lag(L[idx(kind, inv, rng)], 12))
        b = np.percentile(v, [2.5, 50, 97.5]); res['A %s %d' % (kind, inv)] = b.tolist(); print('  %-10s %s band %+.3f..%+.3f median %+.3f -> %s' % (kind, 'key read the other way' if inv else 'key as read', b[0], b[2], b[1], 'fits' if b[0] <= real <= b[2] else 'out'))
print('== B prime word sums')
i5 = np.where(wid[:-5] == wid[5:])[0]; e5 = c0[i5] == c0[i5 + 5]; w5 = wid[i5]
def split(lab, m=None):
    m = np.ones(len(i5), bool) if m is None else m; a = lab[w5] & m; b = ~lab[w5] & m
    return e5[a].sum() / a.sum() - e5[b].sum() / b.sum(), '%d/%d vs %d/%d' % (e5[a].sum(), a.sum(), e5[b].sum(), b.sum())
by = [np.where(LW == l)[0] for l in np.unique(LW)]
for nm, lab in (('sum prime', H.sv[np.bincount(wid, PR[c0]).astype(int)]), ('index sum even (known)', par0 == 0)):
    ob = split(lab); k = 0
    for _ in range(N):
        l2 = lab.copy()
        for ix in by: l2[ix] = lab[rng.permutation(ix)]
        k += abs(split(l2)[0]) >= abs(ob[0])
    print('  %-24s %s | A %s | B %s | reached %d/%d' % (nm, ob[1], split(lab, HW[w5])[1], split(lab, ~HW[w5])[1], k, N))
print('== C flags as bits')
ok = np.zeros(256, bool); ok[[32] + list(range(65, 91)) + list(range(97, 123))] = True
def cm(b):
    z = b - b.mean(); c1 = max(abs((z[:-k] * z[k:]).mean()) for k in range(1, 33)) / z.var(); out = [c1]
    for w in (8, 7):
        p = 2 ** np.arange(w); best = 0
        for o in range(w):
            g = b[o:o + (len(b) - o) // w * w].reshape(-1, w)
            for x in (g, 1 - g): best = max(best, ok[x @ p].sum(), ok[x @ p[::-1]].sum())
        out.append(best)
    ic = 0
    for o in range(5):
        h = np.bincount(b[o:o + (len(b) - o) // 5 * 5].reshape(-1, 5) @ (2 ** np.arange(5)), minlength=32); m = h.sum(); ic = max(ic, 32 * (h * (h - 1)).sum() / (m * (m - 1)))
    return out + [ic]
TX = 'ABCDEFGHIKLMNOPRSTUWXYZ E T A O'; 
def eng(w):   # LP1 text, rune values mapped to letters, words split by a space
    s = []; k = rng.integers(len(P))
    while len(s) < 700: s += [65 + v % 26 for v in P[k % len(P)]] + [32]; k += 1
    return np.array([[v >> j & 1 for j in range(w)[::-1]] for v in s]).ravel()[:2896]
for nm, b in (('all', par0), ('A', par0[:NA]), ('B', par0[NA:])):
    o = cm(b); X = np.array([cm(rng.integers(0, 2, len(b))) for _ in range(N)]); print('  %-3s even words %d of %d |' % (nm, (b == 0).sum(), len(b)), ' | '.join('%s LP2 %.3f coin median %.3f reached %d' % (k, o[i], np.median(X[:, i]), (X[:, i] >= o[i]).sum()) for i, k in enumerate(('C1 lag', 'C2 8-bit', 'C3 7-bit', 'C4 5-bit'))))
    if nm == 'all':
        t = np.percentile(X, 99, axis=0)
        for j, w in ((1, 8), (2, 7)): print('  control %d-bit text, 1 bit in 10 flipped: found %d/200' % (w, sum(cm(eng(w) ^ (rng.random(2896) < .1))[j] > t[j] for _ in range(200))))
print('== D printed letter rules / E self-key'); f = T.f
ld = {k: np.where(wid[:-k] == wid[k:])[0] for k in range(1, 9)}; RU = {'28-c': lambda x: 28 - x, '31-c': lambda x: (31 - x) % 29, 'c+3': lambda x: (x + 3) % 29, 'c-3': lambda x: (x - 3) % 29}
fr = {'+': f, '-': f[-np.arange(29) % 29], '+atb': f[28 - np.arange(29)], '-atb': f[(28 + np.arange(29)) % 29]}
def de(c):
    o = []
    for h in (slice(None), HW, ~HW):
        m = np.ones(len(LW), bool)[h] if isinstance(h, slice) else h
        for k, i in ld.items():
            i = i[m[wid[i]]]; o += [(c[i + k] == g(c[i])).mean() for g in RU.values()]
        ev = (np.bincount(wid, c).astype(int) % 2 == 0) & m; i = i5[ev[wid[i5]]]; hh = np.bincount((c[i + 5] - c[i]) % 29, minlength=29)
        o += [np.corrcoef(hh[1:], q[1:])[0, 1] for q in fr.values()]
    return o
def jd(a):
    o, s, pl = a; r = np.random.default_rng([424, s]); txt = [r.integers(0, 29, k).tolist() for k in LW]; ws = T.build(o, r, text=txt)
    if pl:
        for w in ws:
            if sum(w) % 2 == 0 and r.random() < 1 / 3:
                for j in range(5, len(w)): w[j] = int((w[j - 5] + r.choice(29, p=f)) % 29)
    return de(np.concatenate(ws))
if __name__ == '__main__':
    with Pool(4) as p:
        XB = np.array(p.map(jd, [(H.BARE, i, 0) for i in range(N)], chunksize=20)); XF = np.array(p.map(jd, [(H.FULL, 9000 + i, 0) for i in range(N)], chunksize=20)); XP = np.array(p.map(jd, [(H.FULL, 20000 + i, 1) for i in range(200)]))
    o = np.array(de(c0)); nmD = ['%s at %d back' % (r, k) for k in ld for r in RU]; mu, sd = XB[:, :32].mean(0), XB[:, :32].std(0)
    z = (o[:32] - mu) / sd; mx = ((XB[:, :32] - mu) / sd).max(1)
    print('  D top 3:', [(nmD[i], round(o[i] * len(ld[i // 4 + 1])), 'expected %.1f' % (mu[i] * len(ld[i // 4 + 1])), 'halves z %.1f %.1f' % tuple((o[36 * h + i] - XB[:, 36 * h + i].mean()) / XB[:, 36 * h + i].std() for h in (1, 2))) for i in np.argsort(-z)[:3]], '| best of 32 reached', int((mx >= z.max()).sum()), '/', N)
    e = o[32:36]; mE = XF[:, 32:36].max(1); print('  E r', dict(zip(fr, e.round(3))), 'A', o[68:72].round(3), 'B', o[104:108].round(3), '| best reached', int((mE >= e.max()).sum()), '/', N, '| planted found', int((XP[:, 32:36].max(1) > np.percentile(mE, 99)).sum()), '/200')
