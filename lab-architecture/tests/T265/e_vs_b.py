# T265 (exploratory): shuffled within sentences (E) or across the book (B)? Under E each sentence keeps a real sentence's
# multiset of word lengths. Statistics: dispersion of short-word (<=3) counts per sentence, dispersion of long-word (>=8)
# counts, and a chi2 of sentence x length-class table. E is simulated as ordered English chunks (multisets identical).
import json, numpy as np, importlib.util as u
s = u.spec_from_file_location('t255', '/mnt/project-files/lab-architecture/tests/T255/test.py'); T = u.module_from_spec(s); s.loader.exec_module(T)
def st(L, cl):
    out = []
    for m in (L <= 3, L >= 8, (L >= 4) & (L <= 5)):
        k = np.bincount(cl, weights=m.astype(float)); n = np.bincount(cl); p = m.mean()
        ok = n >= 3; out.append(float(((k[ok] - n[ok] * p) ** 2).sum() / (n[ok] * p * (1 - p)).sum()))
    return out
L, cl = T.lp2(); real = st(L, cl)
rng = np.random.default_rng(265); C = T.corpora(); names = sorted(C); E = []; B = []; Bl = []
for i in range(400):
    l, c = T.chunk(C[names[i % len(names)]], rng); E.append(st(l, c)); B.append(st(rng.permutation(l), c))
for i in range(400): Bl.append(st(rng.permutation(L), cl))
E, B, Bl = map(np.array, (E, B, Bl))
out = dict(lp2=real, E_mean=E.mean(0).tolist(), E_sd=E.std(0).tolist(), B_mean=B.mean(0).tolist(), B_sd=B.std(0).tolist(),
           P_lp2_vs_ownB_upper=[float((Bl[:, j] >= real[j]).mean()) for j in range(3)], P_lp2_vs_E_lower=[float((E[:, j] <= real[j]).mean()) for j in range(3)])
print(json.dumps(out, indent=1)); json.dump(out, open('result.json', 'w'), indent=1)
