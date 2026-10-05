# T264: does any local word order survive in LP2? Repeated word-length n-grams (n = 4..8) beyond what a within-sentence
# or global shuffle gives. Motivated by the two LP2 quotes (p55, p68) that open with the same lengths 5,7,2,3,4.
import json, numpy as np, importlib.util as u
from collections import Counter
s = u.spec_from_file_location('t255', '/mnt/project-files/lab-architecture/tests/T255/test.py'); T = u.module_from_spec(s); s.loader.exec_module(T)
L, cl = T.lp2()
def reps(L, n):
    c = Counter(tuple(L[i:i + n]) for i in range(len(L) - n + 1)); return int(sum(v * (v - 1) // 2 for v in c.values()))
NS = range(4, 9); real = {n: reps(L, n) for n in NS}
rng = np.random.default_rng(264); E = {n: [] for n in NS}; B = {n: [] for n in NS}
for _ in range(1000):
    e, _c = T.construct(L, cl, 'E', rng); b = rng.permutation(L)
    for n in NS: E[n].append(reps(e, n)); B[n].append(reps(b, n))
C = T.corpora(); names = sorted(C); A = {n: [] for n in NS}
for i in range(60):
    l, c = T.chunk(C[names[i % len(names)]], rng)
    for n in NS: A[n].append(reps(l, n))
out = {}
for n in NS:
    e = np.array(E[n]); b = np.array(B[n]); a = np.array(A[n])
    out[n] = dict(lp2=real[n], E_mean=float(e.mean()), P_vs_E=float((e >= real[n]).mean()), B_mean=float(b.mean()), P_vs_B=float((b >= real[n]).mean()), English_ordered_mean=float(a.mean()))
print(json.dumps(out, indent=1)); json.dump(out, open('result.json', 'w'), indent=1)
