"""T151 check for R29 as located (first two runes of each line): mask them vs masking the same number of random other positions."""
import sys, json, numpy as np
LIBDIR = sys.argv[1]; sys.argv = ['x', 'none', LIBDIR]
exec(open('/mnt/project-files/sacred-numbers/scripts/t151.py').read().split("if __name__ == '__main__':")[0])
c = F.REAL.copy(); E21 = np.roll(ES, 21)
pos = np.zeros(F.N, int)
for i in range(1, F.N): pos[i] = pos[i - 1] + 1 if F.LINE[i] == F.LINE[i - 1] else 0
head = np.nonzero(pos < 2)[0]; rest = np.nonzero(pos >= 2)[0]
a = [mlr(np.where(np.isin(np.arange(F.N), head), np.random.default_rng(r).integers(0, 29, F.N), c), E21, 1) for r in range(10)]
b = []
for r in range(10):
    g = np.random.default_rng(50 + r); sel = g.choice(rest, len(head), replace=False); x = c.copy(); x[sel] = g.integers(0, 29, len(sel)); b.append(mlr(x, E21, 1))
# surrogate keeping line-initial positions: permute runes among line-head slots and, separately, among the rest
s = []
for r in range(50):
    g = np.random.default_rng(300 + r); x = c.copy(); x[head] = x[g.permutation(head)]; x[rest] = x[g.permutation(rest)]; s.append(mlr(x, E21, 1))
out = dict(n_head=int(len(head)), mask_head=dict(mean=float(np.mean(a)), min=float(min(a))), mask_random_same_n=dict(mean=float(np.mean(b)), min=float(min(b))),
           head_preserving_surrogate=dict(max=float(max(s)), P=float((1 + sum(v >= 2.586 for v in s)) / 51)))
print(out); json.dump(out, open(RES + '/checks4.json', 'w'), indent=1)
