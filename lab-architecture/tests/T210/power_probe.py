import sys; sys.path.insert(0, '.'); sys.path.insert(0, '/mnt/project-files/lab-architecture')
import numpy as np, t210lib as L
from bench import data, cipher, controls
rng = np.random.default_rng(5)
c0 = data.lp2().c
print('real fwd diff/Pd', L.align(c0, 0, L.TD, 0)['score'])
for n in (1500, 3000, 5000):
    for q in (0.8, 1e-9):
        K = rng.integers(0, 29, 20000); src = cipher.KeySource(keys=K)
        ct, p1, _ = controls.plant(src, 500, n=n, rng=rng, q=q)
        ct, p2, _ = controls.plant(src, 7000, n=n, rng=rng, ct=ct, q=q)
        r = L.align(ct, 0, L.TD, 0)
        print(n, 'q', q, round(r['score'], 1), r['i'], r['j'], flush=True)
