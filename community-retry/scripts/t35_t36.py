"""T35 block/ECB repeats and T36 word-level deterministic cipher tests."""
import numpy as np, json, collections
from crlib import *
c, page, word = load_lp2()
out = {}
# ---- T36 ----
cr = json.load(open(ROOT + '/cribs/cribs_lp2.json'))['cribs']
one = [x['c'] for x in cr if x['kind'] == '1-rune word']
out['T36_one_rune'] = {'n': len(one), 'distinct': len(set(one)), 'hist': collections.Counter(one).most_common()}
ws = collections.defaultdict(list)
for i, w in enumerate(word): ws[w].append(c[i])
W = [tuple(v) for v in ws.values()]
def rep(W):
    cnt = collections.Counter(w for w in W if 2 <= len(w) <= 4)
    return sum(v * (v - 1) // 2 for v in cnt.values())
real = rep(W); rng = np.random.default_rng(0); flat = np.concatenate([np.array(w) for w in W])
nulls = []
for t in range(200):
    p = rng.permutation(flat); k = 0; W2 = []
    for w in W: W2.append(tuple(p[k:k+len(w)])); k += len(w)
    nulls.append(rep(W2))
ew = english_words(12956); Eng = [tuple(w) for w in ew]
out['T36_repeats'] = {'real': real, 'null_mean': float(np.mean(nulls)), 'null_sd': float(np.std(nulls)),
                      'english_plain_repeats': rep(Eng)}
# ---- T35 ----
def blockrep(x, n, phase, wid=None):
    if wid is None:
        b = x[phase:]; b = b[:len(b)//n*n].reshape(-1, n)
    else:  # word-aligned blocks, restart at each word start, phase = skip first phase runes of each word
        rows = []; s = 0
        for i in range(1, len(x)+1):
            if i == len(x) or wid[i] != wid[i-1]:
                w = x[s+phase:i]; rows += [w[j:j+n] for j in range(0, len(w)-n+1, n)]; s = i
        if not rows: return 0, 0
        b = np.array(rows)
    codes = (b * (29 ** np.arange(n))).sum(1)
    _, cn = np.unique(codes, return_counts=True)
    return int((cn * (cn - 1) // 2).sum()), len(b)
cells = [(n, ph, al) for n in range(2, 7) for ph in range(n) for al in ('stream', 'word')]
NS = [null_stream(len(c), seed=100 + s) for s in range(20)]
res = []
for (n, ph, al) in cells:
    r, nb = blockrep(c, n, ph, word if al == 'word' else None)
    nv = [blockrep(x, n, ph, word if al == 'word' else None)[0] for x in NS]
    mu = np.mean(nv); sd = max(np.std(nv), np.sqrt(max(mu, 1)))
    res.append({'n': n, 'phase': ph, 'align': al, 'real': r, 'blocks': nb, 'null_mean': mu, 'null_sd': sd, 'z': (r - mu) / sd})
out['T35'] = res
# positive controls: English under random Hill 2x2 / 3x3
def hill(p, n, rng):
    while True:
        A = rng.integers(29, size=(n, n))
        if round(np.linalg.det(A)) % 29: break  # invertibility check is loose; fine for a control
    b = p[:len(p)//n*n].reshape(-1, n)
    return ((b @ A.T) % 29).reshape(-1)
pe = np.concatenate([np.array(w) for w in ew])[:12956]
ctl = {}
for n in (2, 3):
    h = hill(pe, n, np.random.default_rng(n))
    r, _ = blockrep(h, n, 0); nv = [blockrep(x, n, 0)[0] for x in NS]
    ctl[f'hill{n}'] = {'ioc': ioc(h), 'real': r, 'null_mean': float(np.mean(nv)), 'z': (r - np.mean(nv)) / max(np.std(nv), np.sqrt(np.mean(nv)))}
out['T35_controls'] = ctl
json.dump(out, open('../results/t35_t36.json', 'w'), indent=1, default=float)
print(json.dumps({k: v for k, v in out.items() if k != 'T35'}, default=float, indent=0)[:1500])
zs = sorted(res, key=lambda r: -abs(r['z']))[:6]
for r in zs: print(r)
print('cells', len(res), 'Bonferroni z bar ~', 3.9)
