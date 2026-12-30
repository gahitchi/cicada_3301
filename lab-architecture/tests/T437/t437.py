# T437: PDD153 operator on rune DIFFERENCES (CicadaSolvers suggestion), PDTH vs all 24,389 three-rune keys. Quick check, not a key search:
# the only question is whether PDTH stands out among keys once the text is differenced. Run: python3 t437.py
import sys, itertools, json, os, numpy as np
sys.path.insert(0, '/mnt/project-files/state-machine/scripts')
import smlib as S
OUT = os.path.dirname(os.path.abspath(__file__))
pr = [p % 29 for p in S.GP]
flat = [S.IDX[ch] for w in S.W for ch in w['runes']]
start = sum(len(S.W[i]['runes']) for i in range(875))
D = S.dictionary(20000, 3)
DI = set(D); DP = {tuple(pr[v] for v in s) for s in D}
def diffwords(ws, st):
    out, i = [], st
    for w in ws:
        out.append([(flat[i + j] - flat[i + j - 1]) % 29 for j in range(len(w))]); i += len(w)
    return out
X = diffwords(S.PDD, start)
PDTH = (13, 23, 2)   # P D TH, as in T70
def count(key, words, dic):
    return sum(1 for w in words if len(w) >= 3 and S.op(key, w) in dic)
res = {}
for name, dic in (('index', DI), ('prime', DP)):
    keys3 = list(itertools.product(range(29), repeat=3))
    c3 = np.array([count(k, X, dic) for k in keys3])
    p = count(PDTH, X, dic)
    res[name] = dict(pdth=p, keys_ge=int((c3 >= p).sum()), n_keys=len(keys3), key_mean=float(c3.mean()), key_max=int(c3.max()),
                     plain_runes_pdth=count(PDTH, S.PDD, dic))
json.dump(res, open(OUT + '/result.json', 'w'), indent=1); print(res)
