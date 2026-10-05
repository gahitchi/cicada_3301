import numpy as np, pandas as pd, random, json, sys
from t170 import *
corp = load_corpus()
# English adjacent-pair PMI (within sentence)
C = np.full((V, V), 0.5)
for s in corp.values():
    a = np.asarray(s); m = (a[:-1] != B) & (a[1:] != B)
    np.add.at(C, (a[:-1][m], a[1:][m]), 1)
P = C / C.sum(); PMI = np.log(P / (P.sum(1, keepdims=True) * P.sum(0, keepdims=True)))
PMI[0, :] = 0; PMI[:, 0] = 0

def scan(x, pages, maxL, within):
    out = []
    for L in range(1, maxL + 1):
        a, b = x[:-L], x[L:]
        if within:
            m = pages[:-L] == pages[L:]; a, b = a[m], b[m]
        out.append((PMI[a, b].mean() if len(a) else 0, PMI[b, a].mean() if len(a) else 0))
    return np.array(out)  # (L, 2)

def shuffle(x, pages, r, within):
    if not within: return np.array(r.sample(list(x), len(x)))
    y = x.copy()
    for p in np.unique(pages):
        idx = np.where(pages == p)[0]; y[idx] = r.sample(list(x[idx]), len(idx))
    return y

def run(x, pages, maxL, within, nnull=2000, seed=1):
    r = random.Random(seed); real = scan(x, pages, maxL, within)
    nulls = np.array([scan(shuffle(x, pages, r, within), pages, maxL, within) for _ in range(nnull)])
    mu, sd = nulls.mean(0), nulls.std(0); z = (real - mu) / sd; zn = (nulls - mu) / sd
    mx = z.max(); fam = float(((zn.reshape(nnull, -1).max(1) >= mx).sum() + 1) / (nnull + 1))
    top = sorted([(float(z[i, j]), i + 1, 'fwd' if j == 0 else 'bwd') for i in range(z.shape[0]) for j in range(2)], reverse=True)[:8]
    return dict(max_z=float(mx), family_P=fam, top=top, z_lag1=z[0].tolist())

def lp2():
    w = pd.read_csv(ROOT + 'atomic/words.csv').sort_values('word_gid')
    w = w[(w.page_start >= 15) & (~w.solved)]
    return np.array([tok(L) for L in w.length]), w.page_start.values

def eng_chunk():
    s = chunks(corp['emerson'], 2896)[3]
    return np.array([t for t in s if t != B])

def columnar(x, width):
    n = len(x); rows = -(-n // width); order = [r * width + c for c in range(width) for r in range(rows) if r * width + c < n]
    return x[order]

if __name__ == '__main__':
    mode = sys.argv[1]; res = {}
    x, pages = lp2()
    if mode == 'controls':
        e = eng_chunk(); ep = pages[:len(e)] if len(e) <= len(pages) else np.resize(pages, len(e))
        res['ctl_colT7_global'] = run(columnar(e, 7), ep, 1450, False, 300)
        r = random.Random(4); y = e.copy()
        for p in np.unique(ep):
            idx = np.where(ep == p)[0]; rows = r.randint(6, 10); width = -(-len(idx) // rows)
            y[idx] = columnar(e[idx], width)
        res['ctl_colT_perpage'] = run(y, ep, 40, True, 300)
        res['ctl_shuffled'] = run(np.array(random.Random(7).sample(list(e), len(e))), ep, 1450, False, 300)
        res['ctl_plain_english'] = run(e, ep, 40, True, 300)
    else:
        res['LP2_global'] = run(x, pages, 1450, False, 1000)
        res['LP2_within_page'] = run(x, pages, 40, True)
    for k, v in res.items(): print(k, round(v['max_z'], 2), v['family_P'], v['top'][:4])
    json.dump(res, open(ROOT + f'lp2-structure/results/t172_{mode}.json', 'w'), indent=1)
