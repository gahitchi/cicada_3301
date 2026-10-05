"""Calibration of the tier-1 gate: do random uniform pads (232 and 168,635 values) score higher against real LP2 than against the synthetic ciphertexts?"""
import sys, json, numpy as np; sys.argv = ['x']
exec(open('/mnt/project-files/lab-architecture/tests/T233/tier1_gate.py').read().split("\nif __name__")[0])
def cj(spec):
    n, k, which = spec; K = np.random.default_rng(777 + k).integers(0, 29, n)
    c = C if which == 'lp2' else synth(5000 + k)
    return n, which, X.best_affine4(c, K, a_list=(1, 28))['score']
if __name__ == '__main__':
    from multiprocessing import Pool
    specs = [(232, k, w) for k in range(12) for w in ('lp2', 'syn')]
    with Pool(4) as p: R = p.map(cj, specs)
    out = {w: (float(np.mean([r[2] for r in R if r[1] == w])), float(np.std([r[2] for r in R if r[1] == w])), float(np.max([r[2] for r in R if r[1] == w]))) for w in ('lp2', 'syn')}
    json.dump(out, open('/mnt/project-files/lab-architecture/tests/T233/calib.json', 'w'), indent=1); print(out)
