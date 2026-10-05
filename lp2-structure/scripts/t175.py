import numpy as np, pandas as pd, random, json, sys
from math import gcd
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/lp2-structure/scripts')
from t170 import load_corpus, tok, B, V, ROOT, chunks
corp = load_corpus()
C = np.full((V, V), 0.5)
for s in corp.values():
    a = np.asarray(s); m = (a[:-1] != B) & (a[1:] != B); np.add.at(C, (a[:-1][m], a[1:][m]), 1)
P = C / C.sum(); PMI = np.log(P / (P.sum(1, keepdims=True) * P.sum(0, keepdims=True)))
w = pd.read_csv(ROOT + 'atomic/words.csv').sort_values('word_gid'); u = w[(w.page_start >= 15) & (~w.solved)].reset_index(drop=True)
X = np.array([tok(L) for L in u.length]); PG = u.page_start.values; CL = u.clause_gid.values
NUMS = {'gp': u.gp_sum.values, 'vs': u.value_sum.values, 'gp29': u.gp_sum.values % 29, 'vs29': u.value_sum.values % 29,
        'first': np.array([0] * len(u))}
RUNES = 'ᚠᚢᚦᚩᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛟᛞᚪᚫᚣᛡᛠ'
NUMS['first'] = np.array([RUNES.index(r[0]) for r in u.runes])
def groups(lab):
    out, start = [], 0
    for i in range(1, len(lab) + 1):
        if i == len(lab) or lab[i] != lab[i - 1]: out.append(np.arange(start, i)); start = i
    return out
UNITS = {'text': [np.arange(len(X))], 'page': groups(PG), 'clause': groups(CL)}
SMAX = {'text': 2895, 'page': 60, 'clause': 40}
PR = set(p for p in range(2, 4000) if all(p % q for q in range(2, int(p ** .5) + 1)))
FIB = {1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597, 2584}
def perms(n, unit):
    """yield (name, order) where plaintext = printed[order]"""
    for s in range(2, SMAX[unit] + 1):
        if s >= n: break
        if gcd(s, n) == 1:
            o = (s * np.arange(n)) % n; yield f'dec{s}', o; yield f'dec{s}inv', np.argsort(o)
        o = np.array([r * s + c for c in range(s) for r in range(-(-n // s)) if r * s + c < n]); yield f'col{s}', o; yield f'col{s}inv', np.argsort(o)
    for nm, S in (('prime', PR), ('fib', FIB)):
        o = np.array([i for i in range(n) if i + 1 in S] + [i for i in range(n) if i + 1 not in S]); yield f'{nm}first', o; yield f'{nm}firstinv', np.argsort(o)
def score(seq):
    return PMI[seq[:-1], seq[1:]].mean(), PMI[seq[1:], seq[:-1]].mean()
def family(x, nums=NUMS):
    """returns dict name -> (fwd, bwd) raw scores for every candidate (same name across units = same rule applied in every unit)"""
    res = {}
    for unit, gs in UNITS.items():
        cand = {}
        for g in gs:
            n = len(g)
            if n < 3: continue
            for nm, o in perms(n, unit):
                cand.setdefault(nm, np.arange(len(x)).copy())
                cand[nm][g] = g[o]
        for nm, order in cand.items(): res[f'{unit}:{nm}'] = score(x[order])
        if unit != 'text':
            for k, v in nums.items():
                for d in (1, -1):
                    order = np.arange(len(x))
                    for g in gs: order[g] = g[np.argsort(d * v[g], kind='stable')]
                    res[f'{unit}:sort_{k}{"+" if d > 0 else "-"}'] = score(x[order])
    return res
def shuffled(x, seed):
    r = np.random.default_rng(seed); y = x.copy()
    for g in UNITS['page']: y[g] = r.permutation(x[g])
    return y
NULL_MU, NULL_SD = None, None
def zmax(res):
    names = list(res); a = np.array([res[k] for k in names])
    z = (a - NULL_MU) / NULL_SD; i = np.unravel_index(np.argmax(z), z.shape)
    return float(z[i]), names[i[0]] + (' fwd' if i[1] == 0 else ' bwd'), z, names
def _fam(seed): return family(shuffled(X, seed))
if __name__ == '__main__':
    mode = sys.argv[1]
    # null scale: adjacent-PMI mean of a random order has the same distribution for any fixed permutation; estimate from page shuffles
    sc = np.array([score(shuffled(X, 10000 + i)) for i in range(1000)]); NULL_MU, NULL_SD = sc.mean(0), sc.std(0)
    out = {}
    if mode == 'controls':
        e = np.array([t for t in chunks(corp['emerson'], 2896)[5] if t != B])[:len(X)]
        def apply(fn):
            y = e.copy()
            for g in fn[0]:
                n = len(g); o = fn[1](n); y[g[o]] = e[g]   # printed[o[j]] = plain[j]  -> plaintext = printed[o]
            return y
        tests = {'page_dec7': (UNITS['page'], lambda n: (7 * np.arange(n)) % n if gcd(7, n) == 1 else np.arange(n)),
                 'text_dec1033': (UNITS['text'], lambda n: (1033 * np.arange(n)) % n),
                 'page_col5': (UNITS['page'], lambda n: np.array([r * 5 + c for c in range(5) for r in range(-(-n // 5)) if r * 5 + c < n])),
                 'page_primefirst': (UNITS['page'], lambda n: np.array([i for i in range(n) if i + 1 in PR] + [i for i in range(n) if i + 1 not in PR]))}
        for k, fn in tests.items():
            y = apply(fn); m, nm, _, _ = zmax(family(y)); out[k] = (m, nm); print(k, round(m, 2), nm, flush=True)
    else:
        m, nm, z, names = zmax(family(X))
        with Pool(4) as pool: nulls = pool.map(_fam, range(200))
        nm_ = [zmax(r)[0] for r in nulls]
        top = sorted([(float(z[i, j]), names[i] + (' fwd' if j == 0 else ' bwd')) for i in range(len(names)) for j in range(2)], reverse=True)[:10]
        out = dict(n_candidates=len(names), real_max=m, real_best=nm, top10=top, null_max_mean=float(np.mean(nm_)), null_max_sd=float(np.std(nm_)),
                   P=float((1 + sum(v >= m for v in nm_)) / 201))
        print(json.dumps(out, indent=1))
    json.dump(out, open(ROOT + f'lp2-structure/results/t175_{mode}.json', 'w'), indent=1)
