import sys, numpy as np, time
sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T250')
exec(open('/mnt/project-files/lab-architecture/tests/T238/test.py').read().split('\nif __name__')[0])
from anyalpha import head_gibbs_pi, fit_pi
units = UNITS[sys.argv[1]] if len(sys.argv) > 1 else UNITS['U1_pages']
def plant_sub(rng):
    tau = rng.permutation(29); p = tau[np.array(lm.heldout_text(N + 5, rng))[:N]]; out = np.zeros(N, np.int64); last = -1; K = rng.integers(0, 29, 4000)
    for s, e in units: out[s:e], last = skip_enc(p[s:e], (K + rng.integers(0, 29)) % 29, last, rng)
    return out, p
for kind, sd in (('plant', 1), ('plant', 2), ('null', 3), ('null', 4)):
    rng = np.random.default_rng(sd); t = time.time()
    if kind == 'plant': c, p = plant_sub(rng)
    else: c = synth(rng, units); p = None
    init = head_gibbs_pi(c, units, rng); ll, d, pi = fit_pi(c, units, rng, init)
    acc = max(float(np.mean(d == (p + a) % 29)) for a in range(29)) if p is not None else float("nan")
    print(kind, sd, 'll/rune', round(ll / N + np.log(29), 4), 'acc', round(acc, 3), 'pi max', round(pi.max(), 3), round(time.time() - t), flush=True)
