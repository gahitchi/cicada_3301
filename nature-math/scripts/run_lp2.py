# LP2 through NM2 (keep all scores) and NM3; named members; secondary checks on the best permutation.
import sys, json, numpy as np
sys.path.insert(0, '/mnt/project-files/nature-math/scripts'); import nm, run_nm23 as R
L = nm.lp2(); M = R.M; r = nm.farey(L, M, keep=True)
allv = r['all']; al = r['alphas']; flat = allv.ravel(); top = np.argsort(flat)[::-1][:25]
out = dict(nm2_best=r['best'], alpha=r['alpha'], dir=r['dir'], n=r['n'], as_is=nm.score(L, M),
           top25=[dict(alpha=float(al[i // 2]), dir=2 if i % 2 == 0 else 1, score=float(flat[i])) for i in top],
           nm3={k: list(v) for k, v in R.small_families(L).items()})
named = {'1/phi': 1 / nm.PHI, '1/phi^2': 1 / nm.PHI ** 2, 'sqrt2-1': 2 ** .5 - 1}
fib = [1, 2]
while fib[-1] < nm.N: fib.append(fib[-1] + fib[-2])
for s in [13, 17, 405, 1033] + [f for f in fib if 1 < f < nm.N and np.gcd(f, nm.N) == 1]: named['stride%d' % s] = s / nm.N
out['named'] = {k: max(nm.score(nm.apply(L, nm.sigma_alpha(a), d), M) for d in (1, 2)) for k, a in named.items()}
json.dump(out, open('/mnt/project-files/nature-math/results/nm23_lp2.json', 'w'), indent=1); print(json.dumps({k: v for k, v in out.items() if k != 'top25'}, indent=1)); print(out['top25'][:5])
