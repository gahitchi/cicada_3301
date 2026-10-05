"""T151: masking control for checks2 (mask other rune pairs as O/I were masked)."""
import sys, json, numpy as np
LIBDIR = sys.argv[1]; sys.argv = ['x', 'none', LIBDIR]
exec(open('/mnt/project-files/sacred-numbers/scripts/t151.py').read().split("if __name__ == '__main__':")[0])
c = F.REAL.copy(); E21 = np.roll(ES, 21); rr = np.random.default_rng(7); res = []
pairs = [tuple(rr.choice([v for v in range(29) if v not in (3, 10)], 2, replace=False)) for _ in range(12)]
for pr in pairs:
    m = []
    for r in range(5):
        rng = np.random.default_rng(200 + r); x = c.copy(); k = np.isin(x, pr); x[k] = rng.integers(0, 29, k.sum()); m.append(mlr(x, E21, 1))
    res.append((list(map(int, pr)), float(np.mean(m)))); print(res[-1], flush=True)
json.dump(res, open(RES + '/checks3.json', 'w'))
