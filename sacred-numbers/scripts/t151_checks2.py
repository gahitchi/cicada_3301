"""T151 check for R29 (line-position rune bias): line-parity-preserving surrogates and O/I masking, form s21."""
import sys, json, random, numpy as np
LIBDIR = sys.argv[1]; sys.argv = ['x', 'none', LIBDIR]
exec(open('/mnt/project-files/sacred-numbers/scripts/t151.py').read().split("if __name__ == '__main__':")[0])
c = F.REAL.copy(); E21 = np.roll(ES, 21); out = {}
pos = np.zeros(F.N, int)
for i in range(1, F.N): pos[i] = pos[i - 1] + 1 if F.LINE[i] == F.LINE[i - 1] else 0
real = mlr(c, E21, 1); out['real_s21'] = real
vals = []
for r in range(100):
    rng = np.random.default_rng(r); x = c.copy()
    for L in np.unique(F.LINE):
        for par in (0, 1):
            idx = np.nonzero((F.LINE == L) & (pos % 2 == par))[0]; x[idx] = x[rng.permutation(idx)]
    vals.append(mlr(x, E21, 1))
vals = np.array(vals); out['line_parity_surrogate'] = dict(mean=float(vals.mean()), max=float(vals.max()), P=float((1 + (vals >= real).sum()) / 101))
print(out, flush=True)
m = []
for r in range(20):
    rng = np.random.default_rng(100 + r); x = c.copy(); k = np.isin(x, [3, 10]); x[k] = rng.integers(0, 29, k.sum()); m.append(mlr(x, E21, 1))
out['mask_O_I'] = dict(mean=float(np.mean(m)), min=float(np.min(m)), max=float(np.max(m)))
print(out['mask_O_I']); json.dump(out, open(RES + '/checks2.json', 'w'), indent=1)
