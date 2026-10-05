import sys, numpy as np, time
sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T250')
exec(open('/mnt/project-files/lab-architecture/tests/T238/test.py').read().split('\nif __name__')[0])
from anyalpha import head_gibbs_pi
units = UNITS['U1_pages']
for b0, b1, sw, W0 in ((0.5, 10, 300, 30), (1, 30, 400, 40)):
  for sd in (1, 2):
    rng = np.random.default_rng(sd); tau = rng.permutation(29); p = tau[np.array(lm.heldout_text(N + 5, rng))[:N]]; out = np.zeros(N, np.int64); last = -1; K = rng.integers(0, 29, 4000); sh = []
    for s, e in units: o = rng.integers(0, 29); sh.append(o); out[s:e], last = skip_enc(p[s:e], (K + o) % 29, last, rng)
    t = time.time(); R, Kh, pi = head_gibbs_pi(out, units, rng, W0=W0, sweeps=sw, b0=b0, b1=b1)
    print(b0, b1, sw, W0, 'K agree (mode)', np.bincount((K[:W0] - Kh) % 29).max(), '/', W0, 'R agree', np.bincount((np.array(sh) - R) % 29).max(), round(time.time() - t), flush=True)
