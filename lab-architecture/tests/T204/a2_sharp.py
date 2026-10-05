"""A2 sharpened: escape only at a few special key values -> doublet runes are English-shaped, shifted by the special value(s).
Statistic: best over shifts s (|E|=1) of sum log(29 fE(d - s)); for |E|=2, best over pairs of the mixture. Null and power by simulation."""
import sys, json; sys.path.insert(0, '/mnt/project-files/lab-architecture'); sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T204')
import numpy as np, itertools
from bench import lm
exec(open('/mnt/project-files/lab-architecture/tests/T204/test.py').read().split('# A1:')[0])
fE = 0.95 * np.bincount(lm.heldout_text(200000, np.random.default_rng(9)), minlength=29) / 200000 + 0.05 / 29
def stat(dv):
    h = np.bincount(dv, minlength=29)
    s1 = max(float((h * np.log(29 * fE[(np.arange(29) - s) % 29])).sum()) for s in range(29))
    s2 = max(float((h * np.log(29 * 0.5 * (fE[(np.arange(29) - a) % 29] + fE[(np.arange(29) - b) % 29]))).sum()) for a, b in itertools.combinations(range(29), 2))
    return s1, s2
def sim(E, coin):
    p = lm.heldout_text(n, rng); keys = rng.integers(0, 29, 4 * n)
    c = enc(p, keys, (lambda i, k: rng.random() < 0.2) if coin else (lambda i, k: k in E))
    d = np.nonzero(c[1:] == c[:-1])[0] + 1
    if len(d) > nd: d = rng.choice(d, nd, replace=False)
    return stat(c[d])
nd = int((v[1:] == v[:-1]).sum()); real = stat(v[1:][v[1:] == v[:-1]])
null = [sim(None, True) for _ in range(60)]
pw = {}
for size in (1, 2, 3):
    pw[size] = [sim(set(rng.choice(29, size, replace=False).tolist()), False) for _ in range(30)]
b1 = np.quantile([x[0] for x in null], 0.99); b2 = np.quantile([x[1] for x in null], 0.99)
res = dict(real=real, bar99=(b1, b2), null_mean=np.mean(null, 0).tolist(),
           P_real=(float(np.mean([x[0] >= real[0] for x in null])), float(np.mean([x[1] >= real[1] for x in null]))),
           power={k: (float(np.mean([x[0] > b1 for x in v_])), float(np.mean([x[1] > b2 for x in v_]))) for k, v_ in pw.items()})
json.dump(res, open('/mnt/project-files/lab-architecture/tests/T204/a2_sharp.json', 'w'), indent=1, default=float); print(json.dumps(res, indent=1, default=float))
