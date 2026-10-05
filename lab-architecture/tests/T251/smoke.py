import sys, numpy as np, time
sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T251')
exec(open('/mnt/project-files/lab-architecture/tests/T238/test.py').read().split('\nif __name__')[0])
from trihead import gibbs
units = UNITS['U2_dropcaps']; W0 = int(sys.argv[1])
def heads(c): return np.array([c[s:s + W0] for s, e in units])
for kind, sd in (('plant', 1), ('plant', 2), ('plant', 3), ('null', 4), ('null', 5), ('null', 6)):
    rng = np.random.default_rng(sd); c = planted(rng, units) if kind == 'plant' else synth(rng, units); t = time.time()
    tot, K, R = gibbs(heads(c), rng)
    print(kind, sd, round(tot / (13 * W0), 3), round(time.time() - t), flush=True)
