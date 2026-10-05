import numpy as np, pandas as pd, json, re
from t170 import load_corpus, chunks, clauses, tok, ROOT, B
import t173
def cls_of(seq): return [c for c in clauses(seq) if len(c) >= 5]
def feats(cl, p):
    out = []
    for lo, hi in ((1, 3), (7, 99)):
        pp = p[(lo, hi)]; dev = []
        for c in cl:
            n = len(c); k = sum(lo <= x <= hi for x in c); dev.append((k - n * pp) / np.sqrt(n * pp * (1 - pp)))
        out.append(np.array(dev))
    s, l = out
    return np.array([np.mean(s ** 2), np.mean(l ** 2), np.mean(s * l), sum(sum(1 <= x <= 3 for x in c) == 0 for c in cl)])
def test(cl, nnull=2000, seed=1):
    allw = np.array([x for c in cl for x in c]); sizes = [len(c) for c in cl]
    p = {(1, 3): np.mean((allw >= 1) & (allw <= 3)), (7, 99): np.mean(allw >= 7)}
    real = feats(cl, p); r = np.random.default_rng(seed); nl = []
    for _ in range(nnull):
        q = r.permutation(allw); i = 0; cc = []
        for z in sizes: cc.append(list(q[i:i + z])); i += z
        nl.append(feats(cc, p))
    nl = np.array(nl); mu, sd = nl.mean(0), nl.std(0)
    z = (real - mu) / sd; zn = (nl - mu) / sd
    comb = (z ** 2).sum(); P = float(((zn ** 2).sum(1) >= comb).sum() + 1) / (nnull + 1)
    return dict(n_clauses=len(cl), z=[round(float(x), 2) for x in z], combined=round(float(comb), 2), P=P)
if __name__ == '__main__':
    import sys
    corp = load_corpus(); res = {}
    if sys.argv[1] == 'calib':
        for t, s in corp.items():
            for i, ch in enumerate((chunks(s, 2896) or [s])[:6]):
                res[f'{t}{i}'] = test(cls_of(ch), 1000); print(t, i, res[f'{t}{i}'], flush=True)
        res['LP1'] = test(cls_of(t170_lp1 := __import__('t170').lp1_tokens())); print('LP1', res['LP1'])
        eng = [v for k, v in res.items() if k != 'LP1']
        res['power'] = sum(v['P'] < 0.01 for v in eng) / len(eng); print('power', res['power'])
    else:
        cl = [c for p in t173.units_lp2() for c in p if len(c) >= 5]
        res['LP2'] = test(cl); print(res)
    json.dump(res, open(ROOT + f'lp2-structure/results/t176_{sys.argv[1]}.json', 'w'), indent=1)
