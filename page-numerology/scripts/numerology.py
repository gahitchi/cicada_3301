"""T40-T43 page numerology (see ../PREREG_T40-T44.md). Writes ../results/*.json and ../catalogue_pages.csv."""
import json, os, sys
import numpy as np, pandas as pd
from sympy import isprime, totient, primerange

A = '/mnt/project-files/atomic/'
OUT = '/mnt/project-files/page-numerology/'
rng = np.random.default_rng(3301)
FIB = {1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597, 2584, 4181, 6765, 10946, 17711}
CIC = {13, 17, 221, 29, 3301, 1033, 761}
PR = np.zeros(200000, bool)
for p in primerange(2, 200000): PR[p] = True
FIBA = np.zeros(200000, bool); FIBA[list(FIB)] = True
CICA = np.zeros(200000, bool); CICA[list(CIC)] = True

runes = pd.read_csv(A + 'runes.csv', low_memory=False)
chars = pd.read_csv(A + 'chars.csv', low_memory=False)
marks = pd.read_csv(A + 'marks.csv')
pages = pd.read_csv(A + 'pages.csv').dropna(subset=['page'])
pages['page'] = pages.page.astype(int)
GP = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109]

# clause marks from the images, as rune offsets within each page
cm = marks[(marks.kind == 'clause_mark') & marks.page.notna()]
grid = marks[(marks.kind == 'grid') & marks.page.notna()]


def offset(pg, line, col):
    r = runes[runes.page == pg]
    return int(((r.line < line) | ((r.line == line) & (r.col < col))).sum())


cm_off = {}
for _, r in cm.iterrows():
    cm_off.setdefault(int(r.page), []).append(offset(int(r.page), r.line, r.after_col + 1))
orn_off = {}
for _, r in grid.iterrows():
    orn_off.setdefault(int(r.page), []).append(offset(int(r.page), r.line, r.after_col + 1))

# word ends per page (candidate mark positions)
wends = {}
for pg, r in runes.groupby('page'):
    r = r.sort_values('rune_in_page')
    last = r.groupby('word_gid').rune_in_page.max().values + 1
    wends[pg] = np.unique(last)

rows = []
start = 0
for _, p in pages.iterrows():
    pg = p.page
    r = runes[runes.page == pg]
    wd = chars[(chars.page == pg) & (chars.kind == 'word_sep')]
    g = grid[grid.page == pg]
    rows.append(dict(page=pg, lp2_page=pg - 15 if pg >= 15 else None, part=p.part, solved=bool(p.solved == True),
                     runes=len(r), words=int(p.n_words), lines=int(p.n_lines),
                     clause_marks=len(cm_off.get(pg, [])), ornaments=len(g), ornament_dots=int(g.n.sum()),
                     word_dots=len(wd), gp_sum=int(sum(GP[v] for v in r.value)), value_sum=int(r.value.sum()),
                     lp2_start=start if pg >= 15 else None,
                     orn_types='/'.join(str(int(x)) for x in g.n),
                     clause_offsets=' '.join(map(str, sorted(cm_off.get(pg, []))))))
    if pg >= 15: start += len(r)
cat = pd.DataFrame(rows)
cat.to_csv(OUT + 'catalogue_pages.csv', index=False)

U = cat[(cat.page >= 15) & (cat.page <= 70) & (cat.runes > 0)].copy()
Q = ['runes', 'words', 'lines', 'clause_marks', 'ornaments', 'ornament_dots', 'word_dots', 'gp_sum', 'value_sum', 'lp2_start']


def t40(df, n=20000, plant=False):
    vals, pgs = [], []
    for q in Q:
        s = df[q].dropna().astype(int)
        vals += list(s.values); pgs += list(df.loc[s.index, 'page'].values)
    v = np.array(vals); pg = np.array(pgs)
    if plant:
        idx = rng.choice(len(v), int(0.3 * len(v)), replace=False)
        for i in idx:
            k = v[i]
            while not PR[k]: k += 1
            v[i] = k
    tot1 = np.array([int(totient(int(x))) % 29 if x > 0 else -1 for x in pg])
    tot2 = np.array([int(totient(int(x) - 15)) % 29 if x > 15 else -1 for x in pg])

    def score(v):
        ok = v > 0
        return dict(PRIME=(PR[v] & ok).sum(-1), FIB=FIBA[v].sum(-1), DIV13=((v % 13 == 0) & ok).sum(-1),
                    DIV17=((v % 17 == 0) & ok).sum(-1), CICADA=CICA[v].sum(-1),
                    TOT=((v % 29 == tot1) | (v % 29 == tot2)).sum(-1))
    real = score(v)
    w = np.maximum(3, np.round(0.1 * v)).astype(int)
    sim = v + (rng.random((n, len(v))) * (2 * w + 1)).astype(int) - w
    sim = np.clip(sim, 0, None)
    null = score(sim)
    res = {}
    for k in real:
        res[k] = dict(real=int(real[k]), null_mean=float(null[k].mean()), null_sd=float(null[k].std()),
                      p=float((1 + (null[k] >= real[k]).sum()) / (n + 1)))
    return res


def t41(pagesel, n=20000, plant=False):
    cells = {}
    realoff, reallen, realw, rel = [], [], [], []
    sims = []
    pl = set(rng.choice(pagesel, int(0.4 * len(pagesel)), replace=False)) if plant else set()
    data = []
    for pg in pagesel:
        offs = sorted(cm_off.get(pg, []))
        we = wends[pg]
        N = int((runes.page == pg).sum())
        if not offs: continue
        if pg in pl:
            pw = [x for x in we if PR[x]]
            if len(pw) >= len(offs): offs = sorted(rng.choice(pw, len(offs), replace=False))
        data.append((pg, np.array(offs), we, N))

    def feats(offs, we, N):
        o = np.sort(offs, axis=-1)
        b = np.concatenate([np.zeros(o.shape[:-1] + (1,), int), o, np.full(o.shape[:-1] + (1,), N)], -1)
        L = np.diff(b, axis=-1); L = L[..., :]
        wi = np.searchsorted(we, b)  # word index of each bound
        W = np.diff(wi, axis=-1)
        return o, L, W, o / N

    def sc(o, L, W, R):
        d = {}
        for name, x in (('off', o), ('len', L), ('wlen', W)):
            d['PRIME_' + name] = (PR[x] & (x > 0)).sum(-1)
            d['FIB_' + name] = FIBA[x].sum(-1)
            d['DIV13_' + name] = ((x % 13 == 0) & (x > 0)).sum(-1)
            d['DIV17_' + name] = ((x % 17 == 0) & (x > 0)).sum(-1)
        d['GOLD_off'] = ((np.abs(R - 0.382) <= 0.01) | (np.abs(R - 0.618) <= 0.01)).sum(-1)
        return d
    tot_r, tot_n = None, None
    for pg, offs, we, N in data:
        r = sc(*feats(offs, we, N))
        k = len(offs)
        cand = we[we < N] if (we < N).sum() >= k else we
        idx = np.argsort(rng.random((n, len(cand))), axis=1)[:, :k]
        s = sc(*feats(cand[idx], we, N))
        tot_r = r if tot_r is None else {a: tot_r[a] + r[a] for a in r}
        tot_n = s if tot_n is None else {a: tot_n[a] + s[a] for a in s}
    for a in tot_r:
        cells[a] = dict(real=int(tot_r[a]), null_mean=float(tot_n[a].mean()), null_sd=float(tot_n[a].std()),
                        p=float((1 + (tot_n[a] >= tot_r[a]).sum()) / (n + 1)))
    return cells


def t42(pagesel, plain=False, n=5000):
    col = 'plain_value' if plain else 'value'
    gpa = np.array(GP)
    real = {'clause': 0, 'word': 0}; nulls = {'clause': np.zeros(n, int), 'word': np.zeros(n, int)}
    for pg in pagesel:
        r = runes[runes.page == pg].sort_values('rune_in_page')
        if plain: r = r[r.plain_value.notna()]
        if len(r) == 0: continue
        v = r[col].astype(int).values
        for key, gcol in (('clause', 'clause_gid'), ('word', 'word_gid')):
            _, inv = np.unique(r[gcol].values, return_inverse=True)
            real[key] += int(PR[np.bincount(inv, gpa[v]).astype(int)].sum())
            perm = np.argsort(rng.random((n, len(v))), axis=1)
            sv = gpa[v[perm]]
            sums = np.zeros((n, inv.max() + 1))
            np.add.at(sums, (slice(None), inv), sv)
            nulls[key] += PR[sums.astype(int)].sum(1)
    return {k: dict(real=int(real[k]), null_mean=float(nulls[k].mean()), null_sd=float(nulls[k].std()),
                    p=float((1 + (nulls[k] >= real[k]).sum()) / (n + 1))) for k in real}


if __name__ == '__main__':
    res = {}
    unsolved = list(U.page)
    lp1 = list(range(0, 15))
    res['T40_unsolved'] = t40(U)
    res['T40_control_plant_primes'] = t40(U, plant=True)
    res['T40_solved_LP1_compare'] = t40(cat[cat.page < 15])
    res['T41_unsolved'] = t41(unsolved)
    res['T41_control_plant'] = t41(unsolved, plant=True)
    res['T41_solved_LP1_compare'] = t41(lp1)
    res['T42_unsolved_cipher'] = t42(unsolved)
    res['T42_control_LP1_plaintext'] = t42(lp1, plain=True)
    res['T42_LP1_cipher_compare'] = t42(lp1)
    json.dump(res, open(OUT + 'results/t40_t42.json', 'w'), indent=1)
    for k, v in res.items():
        print(k)
        for c, d in v.items(): print('  %-14s real %5d null %8.2f+-%6.2f p %.4f' % (c, d['real'], d['null_mean'], d['null_sd'], d['p']))
