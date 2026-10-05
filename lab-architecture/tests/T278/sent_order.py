# T278: were the sentences reordered too? Consecutive sentence sizes are correlated in real prose (prereg tests/T275/prereg.md).
import json, numpy as np, importlib.util as u
s = u.spec_from_file_location('t255', '/mnt/project-files/lab-architecture/tests/T255/test.py'); T = u.module_from_spec(s); s.loader.exec_module(T)
def rank(x): r = np.empty(len(x)); r[np.argsort(x, kind='stable')] = np.arange(len(x)); return r
def stat(sz):
    r = rank(np.asarray(sz, float)); out = []
    for k in (1, 2, 3): out.append(float(np.corrcoef(r[:-k], r[k:])[0, 1]))
    return out[0], float(np.mean(out))
L, cl = T.lp2(); sz = np.bincount(cl)
rng = np.random.default_rng(278)
r1, r13 = stat(sz); nul = np.array([stat(rng.permutation(sz)) for _ in range(20000)])
C = T.corpora(); names = sorted(C); eo = []; es = []
for i in range(300):
    S = C[names[i % len(names)]]; j = int(rng.integers(0, len(S))); a = []; n = 0
    while n < 2896: x = S[j % len(S)]; j += 1; a.append(len(x)); n += len(x)
    eo.append(stat(a)); es.append(stat(rng.permutation(a)))
eo, es = np.array(eo), np.array(es)
out = dict(n_sentences=int(len(sz)), lp2_lag1=r1, lp2_lag1to3=r13, P_lag1=float((nul[:, 0] >= r1).mean()), P_lag1to3=float((nul[:, 1] >= r13).mean()),
           english_ordered_lag1_median=float(np.median(eo[:, 0])), english_ordered_lag1to3_median=float(np.median(eo[:, 1])),
           english_shuffled_lag1to3_median=float(np.median(es[:, 1])), power_lag1to3=float((eo[:, 1] >= np.quantile(nul[:, 1], 0.99)).mean()),
           english_ordered_frac_below_lp2=float((eo[:, 1] <= r13).mean()))
print(json.dumps(out, indent=1)); json.dump(out, open('result.json', 'w'), indent=1)
