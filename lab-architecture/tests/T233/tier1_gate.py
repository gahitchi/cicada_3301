"""T233 tier 1 gate (pre-declared before decoding anything): the flagged cells beat their byte-shuffle nulls, but 01.bin (onion 2) is a
highly repetitive file (period-4 runs), and shuffling destroys that structure. Structure-preserving null: keep the pad exactly, replace
LP2 by synthetic ciphertexts of the same length (held-out English, random key, skip rule q 0.8); 10 per flagged cell. Pass: real
exceeds every synthetic maximum."""
import sys, json, numpy as np; sys.argv = ['x']
exec(open('/mnt/project-files/lab-architecture/tests/T233/tier1.py').read().split("if __name__")[0])
CELLS = [('onion2_01bin', 'low5', 1), ('onion2_01bin', 'low5', 0), ('sexagesimal', 'rej232', 1), ('lp00x01', 'mod', 1)]
def synth(seed):
    rng = np.random.default_rng(seed); p = lm.heldout_text(len(C) + 10, rng); ct = np.zeros(len(C), np.int64); last = -1
    for i in range(len(C)):
        while True:
            y = int((p[i] + rng.integers(0, 29)) % 29)
            if y != last or rng.random() > 0.8: break
        ct[i] = y; last = y
    return ct
def gjob(spec):
    (nm, r, rev), k = spec; K = reduce(PADS[nm], r)
    if rev: K = K[::-1]
    return nm, r, rev, k, X.best_affine4(synth(23300 + k), K, a_list=(1, 28))['score']
if __name__ == '__main__':
    from multiprocessing import Pool
    with Pool(4) as p: R = p.map(gjob, [(c, k) for c in CELLS for k in range(10)], chunksize=1)
    real = {}
    for l in open('/mnt/project-files/lab-architecture/tests/T233/jobs.jsonl'):
        o = json.loads(l)
        if o['kind'] == 'real': real[(o['pad'], o['red'], o['rev'])] = o['score']
    out = []
    for c in CELLS:
        v = np.array([x[4] for x in R if x[:3] == c]); out.append(dict(cell=c, real=real[c], synth_mean=float(v.mean()), synth_max=float(v.max()), P_emp=float(np.mean(v >= real[c])), passed=bool(real[c] > v.max())))
    json.dump(out, open('/mnt/project-files/lab-architecture/tests/T233/tier1_gate.json', 'w'), indent=1); print(json.dumps(out, indent=1))
