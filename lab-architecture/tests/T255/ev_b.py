"""T255b: are LP2's sentences real groups of words (shuffle inside sentences, E) or arbitrary groups (global shuffle, B)?
Statistic s8: between-sentence variance of mean word length relative to random grouping (F ratio), plus s7 from T255."""
import sys, json, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T255')
from test import corpora, chunk, construct, lp2
def s8(L, cl):
    x = np.minimum(L, 12).astype(float); sz = np.bincount(cl); mu = np.bincount(cl, x) / sz
    between = (sz * (mu - x.mean()) ** 2).sum() / (len(sz) - 1); within = ((x - mu[cl]) ** 2).sum() / (len(x) - len(sz))
    return float(between / within)
rng = np.random.default_rng(2552); C = corpora(); names = sorted(C); out = {k: [] for k in 'AEB'}
for i in range(600):
    L, cl = chunk(C[names[i % len(names)]], rng)
    for k in 'AEB': out[k].append(s8(*construct(L, cl, k, rng)))
real = s8(*lp2()); res = {'lp2': real}
for k in 'AEB':
    v = np.array(out[k]); res[k] = dict(mean=float(v.mean()), sd=float(v.std()), P_ge=float(np.mean(v >= real)), P_le=float(np.mean(v <= real)))
json.dump(res, open('/mnt/project-files/lab-architecture/tests/T255/result_s8.json', 'w'), indent=1); print(json.dumps(res, indent=1))
