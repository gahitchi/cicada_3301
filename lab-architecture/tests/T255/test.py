import re, glob, csv, json, sys, numpy as np
ROOT = '/mnt/project-files/'
POETRY = ('Paradise', 'Raven', 'Leaves', 'whitman', 'milton', 'shakespeare', 'blake', 'bible', 'Tao', 'Art-of-War', 'cicada-questions', 'Upanishads')
TEXTS = {'sherlock': 'cipher-fingerprint/corpus/1661.txt', 'mobydick2': 'cipher-fingerprint/corpus/2701.txt', 'pride': 'cipher-fingerprint/corpus/pp.txt', 'emerson': 'directions/sources/extra_emerson_essays.txt'}
def strip_pg(raw):
    m = re.search(r'\*\*\* ?START OF.*?\*\*\*', raw); raw = raw[m.end():] if m else raw
    m = re.search(r'\*\*\* ?END OF', raw); return raw[:m.start()] if m else raw
def sentences(raw):
    raw = raw.replace("'", '').replace('’', '').replace('‘', '')
    out = []
    for s in re.split(r'[.!?]+', raw):
        L = [len(w) for w in re.findall(r'[A-Za-z]+', s)]
        if L: out.append(L)
    return out
def corpora():
    C = {}
    for f in sorted(glob.glob(ROOT + 'warmth-signal/corpora_extra/*.txt')):
        if any(p in f for p in POETRY): continue
        C[f.split('/')[-1][:-4]] = sentences(strip_pg(open(f, errors='ignore').read()))
    for k, v in TEXTS.items(): C[k] = sentences(strip_pg(open(ROOT + v, errors='ignore').read()))
    return {k: v for k, v in C.items() if sum(map(len, v)) > 20000}
def lp2():
    rows = [r for r in csv.DictReader(open(ROOT + 'atomic/words.csv')) if int(r['page_start']) >= 15 and r['solved'] == 'False']
    rows.sort(key=lambda r: int(r['word_gid'])); L = np.array([int(r['length']) for r in rows]); cl = np.array([int(r['clause_gid']) for r in rows])
    return L, np.unique(cl, return_inverse=True)[1]
def lp1():
    secs = json.load(open(ROOT + 'decryption-schema/results/sections.json')); S = []
    for s in secs: S += sentences(s['plaintext'])
    return S
N = 2896
def chunk(S, rng, n=N):
    i = int(rng.integers(0, len(S))); L = []; cl = []; k = 0
    while len(L) < n:
        s = S[i % len(S)]; i += 1; L += s; cl += [k] * len(s); k += 1
    return np.array(L[:n]), np.array(cl[:n])
def construct(L, cl, kind, rng):
    L = L.copy(); cl = cl.copy()
    if kind == 'E':
        for c in np.unique(cl): ix = np.flatnonzero(cl == c); L[ix] = rng.permutation(L[ix])
    elif kind == 'F':
        for a in range(0, len(L), 53): L[a:a + 53] = rng.permutation(L[a:a + 53])
    elif kind == 'B': L = rng.permutation(L)
    elif kind == 'C':
        L = rng.permutation(L); nb = cl.max(); cuts = np.sort(rng.choice(np.arange(1, len(L)), nb, replace=False)); cl = np.zeros(len(L), int)
        for c in cuts: cl[c:] += 1
    return L, cl
def mi(a, b, K=13):
    j = np.zeros((K, K)); np.add.at(j, (a, b), 1); j /= j.sum(); pa = j.sum(1); pb = j.sum(0); m = j > 0
    return float((j[m] * np.log(j[m] / np.outer(pa, pb)[m])).sum())
def stats(L, cl):
    x = np.minimum(L, 12); s1 = mi(x[:-1], x[1:]); s2 = sum(mi(x[:-k], x[k:]) for k in range(2, 6))
    nb = len(x) // 100; bm = x[:nb * 100].reshape(nb, 100).mean(1); s3 = float(bm.var() / (x.var() / 100))
    last = np.r_[cl[1:] != cl[:-1], True]; first = np.r_[True, cl[1:] != cl[:-1]]
    s4 = float(x[last].mean() - x.mean()); s5 = float(x[first].mean() - x.mean())
    sz = np.bincount(cl); s6 = float(sz.std() / sz.mean())
    ml = np.array([x[cl == c].mean() for c in range(cl.max() + 1)]); big = sz >= np.median(sz); s7 = float(ml[big].mean() - ml[~big].mean())
    return [s1, s2, s3, s4, s5, s6, s7]
if __name__ == '__main__':
    rng = np.random.default_rng(255); C = corpora(); names = sorted(C); print(len(names), names, flush=True)
    KINDS = ['A', 'E', 'F', 'B', 'C']; NS = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    sims = {k: [] for k in KINDS}
    for i in range(NS):
        S = C[names[i % len(names)]]; L, cl = chunk(S, rng)
        for k in KINDS: sims[k].append(stats(*construct(L, cl, k, rng)))
    sims = {k: np.array(v) for k, v in sims.items()}
    def classify(v):
        out = {}
        for k in KINDS:
            mu = sims[k].mean(0); cov = np.cov(sims[k].T) + 1e-12 * np.eye(7); d = v - mu
            m2 = float(d @ np.linalg.solve(cov, d)); out[k] = dict(mahal2=m2, loglik=float(-0.5 * m2 - 0.5 * np.linalg.slogdet(cov)[1]), z=[float(x) for x in d / np.sqrt(np.diag(cov))])
        return out
    real = stats(*lp2()); res = dict(lp2_stats=real, lp2=classify(np.array(real)))
    S1 = lp1(); L1 = np.array(sum(S1, [])); cl1 = np.repeat(np.arange(len(S1)), [len(s) for s in S1])
    # LP1 is shorter than 2,896 words: compare at its own length against same-length sims is not done; report descriptively
    res['lp1_stats'] = stats(L1, cl1); res['lp1_n_words'] = int(len(L1))
    # calibration: held-out-style chunks classified (leave the source in; descriptive check)
    cal = {k: [] for k in KINDS}
    for i in range(60):
        S = C[names[(i * 7) % len(names)]]; L, cl = chunk(S, rng)
        for k in KINDS:
            r = classify(np.array(stats(*construct(L, cl, k, rng)))); cal[k].append(max(r, key=lambda q: r[q]['loglik']))
    res['calibration_confusion'] = {k: {q: v.count(q) for q in KINDS} for k, v in cal.items()}
    res['sim_means'] = {k: sims[k].mean(0).tolist() for k in KINDS}; res['sim_sds'] = {k: sims[k].std(0).tolist() for k in KINDS}
    json.dump(res, open(ROOT + 'lab-architecture/tests/T255/result.json', 'w'), indent=1)
    print(json.dumps({k: (round(v['loglik'], 1), round(v['mahal2'], 1), [round(z, 2) for z in v['z']]) for k, v in res['lp2'].items()}, indent=0))
    print('LP2 stats', [round(x, 4) for x in real]); print('calibration', res['calibration_confusion'])
