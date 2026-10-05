"""T150 analysis: real doublet statistics vs simulated escape rules (see ../PREREG_T150-T151.md)"""
import sys, json, numpy as np
sys.path.insert(0, '/mnt/project-files/cipher-fingerprint/scripts'); import fplib as F
SP = sys.argv[1]
c = F.REAL; N = F.N; st = list(np.nonzero(F.starts('page'))[0]) + [N]
d = np.nonzero(c[1:] == c[:-1])[0] + 1
g = np.diff(d); cv = g.std() / g.mean(); fh = (d < N // 2).mean()
pc = np.array([((d >= a) & (d < b)).sum() for a, b in zip(st[:-1], st[1:])]); L = np.diff(st); e = len(d) * L / N
disp = ((pc - e) ** 2 / e).sum() / (len(L) - 1)
real = np.array([len(d), cv, fh, disp]); print('real', real)
names = ['coin'] + ['C%d r%d' % (k, r) for k in range(2, 14) for r in range(k)] + ['C%d r%d /page' % (k, r) for k in range(2, 14) for r in range(k)] + ['prime', 'prime /page', 'prime(n+1)', 'prime(n+1) /page']
X = np.fromfile(SP, dtype=np.float64).reshape(-1, len(names), 4); print('sims', X.shape[0])
lo = np.quantile(X, 0.0025, axis=0); hi = np.quantile(X, 0.9975, axis=0)
out = {}
for h, nm in enumerate(names):
    bad = [['count', 'gapCV', 'firsthalf', 'pagedisp'][s] for s in range(4) if not (lo[h, s] <= real[s] <= hi[h, s])]
    # two-sided P per stat
    P = [float(2 * min((X[:, h, s] <= real[s]).mean(), (X[:, h, s] >= real[s]).mean())) for s in range(4)]
    # power: fraction of this rule's sims the coin ranges reject
    pw = float((((X[:, h, :] < lo[0]) | (X[:, h, :] > hi[0])).any(axis=1)).mean())
    out[nm] = dict(verdict='EXCLUDED' if bad else 'SURVIVES', failed=bad, P=P, mean=X[:, h].mean(0).tolist(), power_vs_coin=pw)
surv = [n for n in names if out[n]['verdict'] == 'SURVIVES']
print('survivors:', surv)
for n in ['coin', 'C5 r0', 'C5 r0 /page', 'C4 r0', 'C6 r0', 'prime', 'prime /page', 'prime(n+1)']: print(n, out[n])
# POSPRIME
def isp(n):
    if n < 2: return False
    return all(n % q for q in range(2, int(n ** .5) + 1))
pg = F.PAGE; pp = {}
for nm, pos in [('global0', d), ('global1', d + 1), ('page0', d - np.array(st)[pg[d]]), ('page1', d - np.array(st)[pg[d]] + 1)]:
    k = sum(isp(int(x)) for x in pos); base = np.mean([isp(i) for i in range(1, N)]) if 'global' in nm else np.mean([isp(i) for i in range(0, 260)])
    pp[nm] = dict(prime=k, of=len(d), base_share=float(base))
print('posprime', pp)
json.dump(dict(real=dict(count=int(len(d)), gapCV=float(cv), firsthalf=float(fh), pagedisp=float(disp)), sims=int(X.shape[0]), hyp=out, survivors=surv, posprime=pp),
          open('/mnt/project-files/sacred-numbers/results/t150.json', 'w'), indent=1)
