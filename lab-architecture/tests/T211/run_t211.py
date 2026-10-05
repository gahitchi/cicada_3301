import sys, json, os, time; sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T211'); sys.path.insert(0, '/mnt/project-files/lab-architecture')
import numpy as np
from multiprocessing import Pool
import t211lib as T
from bench import data, lm, cipher, controls, run

OUT = '/mnt/project-files/lab-architecture/tests/T211/jobs/'
os.makedirs(OUT, exist_ok=True)
N = 50000
S = T.streams(N)
L2 = data.lp2()

CONTROLS = [('primes', 30000, 300, 3000, 'beau', 7), ('prime gaps', 12345, 150, 9000, 'varb', 0),
            ('pi base-29 digits', 25000, 100, 11000, 'vig', 3), ('totient phi(n)', 40000, 300, 6000, 'vig', 0)]
NULL_STREAMS = ('primes', 'prime gaps', 'pi base-29 digits')


def job(spec):
    kind, name, k = spec
    fn = OUT + f"{kind}_{name.replace(' ', '_').replace('/', '_')}_{k}.json"
    if os.path.exists(fn):
        return json.load(open(fn))
    rng = np.random.default_rng(hash((kind, name, k)) % 2**32)
    K = S[name]; t0 = time.time(); extra = {}
    if kind == 'real':
        c = L2.c
    elif kind == 'null':
        p = lm.heldout_text(L2.n, rng)
        c, _, _ = cipher.encrypt(p, cipher.KeySource(keys=rng.integers(0, 29, 2 * L2.n)), rng=rng)
    else:
        _, off, n, at, sg, sh = CONTROLS[k]
        keys = (K[off:off + 3 * n] + sh) % 29
        c, _, _ = controls.plant(cipher.KeySource(keys=keys), at, n=n, rng=rng, sign=sg)
        extra = dict(off=off, n=n, at=at, sign=sg, shift=sh)
    r = T.best_all(c, K)
    r.update(kind=kind, name=name, k=k, secs=round(time.time() - t0), **extra)
    json.dump(r, open(fn, 'w'))
    print(kind, name, k, round(r['score'], 1), r['start'], r['sign'], r['shift'], r['secs'], 's', flush=True)
    return r


if __name__ == '__main__':
    specs = [('control', CONTROLS[i][0], i) for i in range(len(CONTROLS))]
    specs += [('real', nm, 0) for nm in S]
    specs += [('null', nm, i) for i in range(8) for nm in NULL_STREAMS]
    with Pool(4) as pool:
        res = pool.map(job, specs, chunksize=1)
    print('ALL DONE', flush=True)
