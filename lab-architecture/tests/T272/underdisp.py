# T272: LP2's word-length mix is slightly MORE even across blocks than a random shuffle gives (T192 z -1.44, T271 z -1.55).
# Systematic reorders (columnar transposition, decimation) sample the source evenly and should push z below 0; a random
# shuffle gives z ~ 0. How far below 0 do they go, and does LP2 sit with them?
import json, numpy as np, importlib.util as u
s = u.spec_from_file_location('t255', '/mnt/project-files/lab-architecture/tests/T255/test.py'); T = u.module_from_spec(s); s.loader.exec_module(T)
L2, _ = T.lp2(); N = len(L2)
cls = lambda x: np.digitize(np.minimum(x, 8), [3, 4, 5, 6, 7, 8])
blk = np.arange(N) // 100; NB = blk.max() + 1
def chi(x):
    t = np.zeros((NB, 7)); np.add.at(t, (blk, cls(x)), 1); e = t.sum(1, keepdims=True) * t.sum(0, keepdims=True) / t.sum()
    return float(((t - e) ** 2 / np.maximum(e, 1e-9)).sum())
rng = np.random.default_rng(272)
def z(x, n=150):
    nn = np.array([chi(rng.permutation(x)) for _ in range(n)]); return (chi(x) - nn.mean()) / nn.std()
def columnar(l, W):
    order = rng.permutation(W); return np.concatenate([l[c::W] for c in order])
def decimate(l, a):
    return l[(np.arange(len(l)) * a) % len(l)]
C = T.corpora(); names = sorted(C); res = {k: [] for k in ('ordered', 'random', 'col10', 'col30', 'col100', 'dec_big')}
for i in range(60):
    l, _ = T.chunk(C[names[i % len(names)]], rng); l = l[:N]
    res['ordered'].append(z(l)); res['random'].append(z(rng.permutation(l)))
    for W in (10, 30, 100): res['col%d' % W].append(z(columnar(l, W)))
    a = int(rng.integers(50, N // 2))
    while np.gcd(a, N) != 1: a += 1
    res['dec_big'].append(z(decimate(l, a)))
out = {k: dict(median=float(np.median(v)), q10=float(np.quantile(v, .1)), q90=float(np.quantile(v, .9)), frac_le_lp2=float((np.array(v) <= -1.44).mean())) for k, v in res.items()}
out['lp2_z'] = float(z(L2, 400))
print(json.dumps(out, indent=1)); json.dump(out, open('result.json', 'w'), indent=1)
