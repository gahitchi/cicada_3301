"""Sharper null for the sexagesimal.bin cell (rej232, reversed): 200 synthetic ciphertexts with the exact pad; also LP2 against
200 byte-shuffles of the pad, for every reduction and direction (8 cells)."""
import sys, json, numpy as np; sys.argv = ['x']
exec(open('/mnt/project-files/lab-architecture/tests/T233/tier1_gate.py').read().split("\nif __name__")[0])
def sj(spec):
    kind, r, rev, k = spec; K = reduce(PADS['sexagesimal'], r)
    if rev: K = K[::-1]
    c = C
    if kind == 'syn': c = synth(90000 + k)
    if kind == 'shuf': K = np.random.default_rng(91000 + k).permutation(K)
    return kind, r, rev, k, X.best_affine4(c, K, a_list=(1, 28))['score']
if __name__ == '__main__':
    from multiprocessing import Pool
    specs = [('syn', 'rej232', 1, k) for k in range(200)] + [('shuf', r, rev, k) for r in RED for rev in (0, 1) for k in range(100)] + [('real', r, rev, 0) for r in RED for rev in (0, 1)]
    with Pool(4) as p: R = p.map(sj, specs, chunksize=8)
    out = {}
    syn = np.array([x[4] for x in R if x[0] == 'syn'])
    for r in RED:
        for rev in (0, 1):
            real = [x[4] for x in R if x[0] == 'real' and x[1] == r and x[2] == rev][0]; sh = np.array([x[4] for x in R if x[0] == 'shuf' and x[1] == r and x[2] == rev])
            out[f'{r}_{"rev" if rev else "fwd"}'] = dict(real=real, shuf_mean=float(sh.mean()), shuf_sd=float(sh.std()), shuf_max=float(sh.max()), P_shuf=float(np.mean(sh >= real)))
    real = out['rej232_rev']['real']; out['syn_rej232_rev'] = dict(mean=float(syn.mean()), sd=float(syn.std()), max=float(syn.max()), P=float(np.mean(syn >= real)), z=float((real - syn.mean()) / syn.std()))
    json.dump(out, open('/mnt/project-files/lab-architecture/tests/T233/sexagesimal_check.json', 'w'), indent=1); print(json.dumps(out, indent=1))
