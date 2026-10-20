# NM1: does a low-discrepancy word permutation of English reproduce LP2's too-even word-length mix (T272 statistic)?
import sys, json, numpy as np
sys.path.insert(0, '/mnt/project-files/nature-math/scripts'); import nm
N = nm.N; cls = lambda x: np.digitize(np.minimum(x, 8), [3, 4, 5, 6, 7, 8]); blk = np.arange(N) // 100; NB = blk.max() + 1
def chi(x):
    t = np.zeros((NB, 7)); np.add.at(t, (blk, cls(x)), 1); e = t.sum(1, keepdims=True) * t.sum(0, keepdims=True) / t.sum()
    return float(((t - e) ** 2 / np.maximum(e, 1e-9)).sum())
rng = np.random.default_rng(281)
def z(x, n=150):
    nn = np.array([chi(rng.permutation(x)) for _ in range(n)]); return (chi(x) - nn.mean()) / nn.std()
TR, TE = nm.corpora(); TE.pop('mobydick2', None); C = {**TR, **TE}; names = sorted(C)
fams = {'random': lambda: rng.permutation(N), 'golden': lambda: nm.sigma_alpha(1 / nm.PHI), 'alpha_any': lambda: nm.sigma_alpha(float(rng.random())),
        'stride_any': lambda: nm.sigma_alpha(int(rng.integers(2, N)) / N), 'vdc2': lambda: nm.sigma_vdc(2, 0), 'crt13x17': lambda: nm.sigma_crt(0, int(rng.integers(0, 221)))}
res = {k: [] for k in fams}
for i in range(60):
    P = nm.chunk(C[names[i % len(names)]], rng)
    for k, f in fams.items():
        s = f(); d = int(rng.integers(1, 3)); res[k].append(z(nm.plant(P, s, d)))
out = {k: dict(median=float(np.median(v)), q10=float(np.quantile(v, .1)), q90=float(np.quantile(v, .9)), frac_le_lp2=float((np.array(v) <= -2.05).mean())) for k, v in res.items()}
out['lp2_z'] = float(z(nm.lp2(), 400))
print(json.dumps(out, indent=1)); json.dump(out, open('/mnt/project-files/nature-math/results/nm1.json', 'w'), indent=1)
