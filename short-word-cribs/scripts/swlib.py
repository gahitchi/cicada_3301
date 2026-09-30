"""Short-word crib library (thread "Key values from short words", 2026-09-30). See ../PREREG_T100-T103.md."""
import csv, re, math, random, collections, os
import numpy as np

ROOT = '/mnt/project-files'
KJV = os.environ.get('KJV', '/tmp/claude-0/-home-claude/c2de9c75-c3e6-5496-ad17-1bc898793621/scratchpad/bible.txt')
LAT = ["F","U","TH","O","R","C","G","W","H","N","I","J","EO","P","X","S","T","B","E","M","L","NG","OE","D","A","AE","Y","IA","EA"]
L2I = {l: i for i, l in enumerate(LAT)}
DG = ['TH', 'EO', 'NG', 'OE', 'AE', 'IA', 'IO', 'EA']
RHO = 0.5
TOPN = 80
MODELS = ('vig', 'beau')  # variant Beaufort k=p-c is the mirror of Vigenere: identical statistics in T100-T103

def implied_key(m, c, p):
    if m == 'vig': return (c - p) % 29
    if m == 'beau': return (c + p) % 29
    return (p - c) % 29

def runes_of(word, digraph):
    t = re.sub('[^A-Z]', '', word.upper().replace('K', 'C').replace('Q', 'C').replace('V', 'U').replace('Z', 'S'))
    out, i = [], 0
    while i < len(t):
        if digraph:
            m = [d for d in DG if t.startswith(d, i)]
            if m: out.append(L2I['IA' if m[0] == 'IO' else m[0]]); i += 2; continue
        if t[i] in L2I: out.append(L2I[t[i]])
        i += 1
    return tuple(out)

def kjv_words(part):
    txt = open(KJV, encoding='utf-8', errors='ignore').read()
    cut = txt.find('The New Testament of the King James Bible')
    txt = txt[:cut] if part == 'OT' else txt[cut:]
    return re.findall(r"[A-Za-z]+", txt)

def load_runes():
    return [r for r in csv.DictReader(open(ROOT + '/atomic/runes.csv')) if r['kind'] == 'rune']

def priors(rows):
    """{L: (cands int array [n, L], prior float array [n])} for L = 1, 2, 3."""
    lp = collections.defaultdict(list)
    for r in rows:
        if r['solved'] == 'True' and r['plain_value'] != '':
            lp[r['word_gid']].append(int(r['plain_value']))
    lpc = collections.Counter(tuple(v) for v in lp.values())
    ws = kjv_words('OT')
    dg = collections.Counter(runes_of(w, True) for w in ws)
    lt = collections.Counter(runes_of(w, False) for w in ws)
    out = {}
    for L in (1, 2, 3):
        mix = collections.Counter()
        for src, wt in ((lpc, 0.5), (dg, 0.25), (lt, 0.25)):
            tot = sum(n for k, n in src.items() if len(k) == L)
            for k, n in src.items():
                if len(k) == L: mix[k] += wt * n / tot
        top = mix.most_common(TOPN)
        C = np.array([k for k, _ in top], dtype=np.int64); P = np.array([v for _, v in top]); P /= P.sum()
        out[L] = (C, P)
    return out

def dataset_from_slots(slots, vals, wordid):
    """slots: list of dicts with page, line, col, rune_in_page, segment, paragraph; vals: cipher values; wordid: word id per slot."""
    words, cur = [], None
    for i, w in enumerate(wordid):
        if cur is None or w != cur['wid']:
            cur = {'wid': w, 'start': i, 'L': 0}; words.append(cur)
        cur['L'] += 1
    unit_start = {}
    for i, s in enumerate(slots):
        for u in ('page', 'segment', 'paragraph'):
            unit_start.setdefault((u, s[u]), i)
    sw = []
    for w in words:
        if w['L'] > 3: continue
        i = w['start']; s = slots[i]
        d = {'start': i, 'L': w['L'], 'c': np.array(vals[i:i + w['L']], dtype=np.int64),
             'cprev': vals[i - 1] if i > 0 else None,
             'feat': {f: np.array([int(slots[i + r][f]) for r in range(w['L'])]) for f in ('col', 'line', 'rune_in_page')},
             'unit': {'book': (0, i)}}
        for u in ('page', 'segment', 'paragraph'):
            d['unit'][u] = (s[u], i - unit_start[(u, s[u])])
        d['page'] = s['page']
        sw.append(d)
    cross = [(j, j + 1) for j in range(len(sw) - 1) if sw[j + 1]['start'] == sw[j]['start'] + sw[j]['L']]
    unit_len = collections.Counter()
    for s in slots:
        for u in ('page', 'segment', 'paragraph'): unit_len[(u, s[u])] += 1
    unit_len[('book', 0)] = len(slots)
    return {'words': sw, 'cross': cross, 'unit_len': unit_len, 'n': len(vals)}

def real_dataset():
    rows = load_runes()
    U = [r for r in rows if r['solved'] == 'False']
    return rows, dataset_from_slots(U, [int(r['value']) for r in U], [r['word_gid'] for r in U]), U

def shuffled(ds, rng):
    """word-shuffle null: permute ciphertext among short words of equal length."""
    ws = ds['words']; out = dict(ds); nw = []
    byL = collections.defaultdict(list)
    for j, w in enumerate(ws): byL[w['L']].append(j)
    perm = {}
    for L, js in byL.items():
        p = js[:]; rng.shuffle(p); perm.update(zip(js, p))
    for j, w in enumerate(ws):
        w2 = dict(w); w2['c'] = ws[perm[j]]['c']; nw.append(w2)
    out['words'] = nw
    return out

# ---------------- T100 key marginal (EM) ----------------
def t100(ds, PR, fskip=False, iters=40):
    res = {}
    for m in MODELS:
        units = []
        for w in ds['words']:
            C, P = PR[w['L']]
            K = implied_key(m, w['c'][None, :], C)
            if fskip:
                isF = (C == 0); ok = np.all(~isF | (w['c'][None, :] == 0), axis=1)
                units.append((K, P * ok, ~isF))
            else:
                units.append((K, P, np.ones_like(K, dtype=bool)))
        pi = np.full(29, 1 / 29)
        def ll(pi):
            tot = 0.0; resp = []
            for K, P, use in units:
                f = np.where(use, pi[K] * 29, 29.0)
                lik = P * f.prod(axis=1); s = lik.sum(); tot += math.log(s) if s > 0 else -50; resp.append(lik / s if s > 0 else lik)
            return tot, resp
        base, _ = ll(np.full(29, 1 / 29))
        for _ in range(iters):
            tot, resp = ll(pi); cnt = np.full(29, 0.1)
            for (K, P, use), r in zip(units, resp):
                cnt += np.bincount(K[use], np.broadcast_to(r[:, None], K.shape)[use], minlength=29)
            pi = cnt / cnt.sum()
        tot, _ = ll(pi)
        res[m + ('_fskip' if fskip else '')] = 2 * (tot - base)
        res.setdefault('_pi', {})[m] = pi.round(4).tolist()
    return res

# ---------------- T101 local key relations ----------------
def t101_units(ds, PR, m, topcross=30):
    """unit = (K cand x runes, P, X dict per form -> array cand x npairs of predictor, knext cols)."""
    units = []
    for w in ds['words']:
        C, P = PR[w['L']]
        K = implied_key(m, w['c'][None, :], C)
        if w['L'] >= 2:
            pr = [(r, r + 1) for r in range(w['L'] - 1)]
            units.append({'P': P, 'kn': K[:, [b for a, b in pr]], 'k': K[:, [a for a, b in pr]],
                          'p': C[:, [a for a, b in pr]], 'c': np.broadcast_to(w['c'][[a for a, b in pr]], (len(P), len(pr)))})
        if w['cprev'] is not None:  # ciphertext autokey across the word start
            units.append({'P': P, 'kn': K[:, [0]], 'c': np.full((len(P), 1), w['cprev']), 'k': None, 'p': None})
    for j1, j2 in ds['cross']:
        a, b = ds['words'][j1], ds['words'][j2]
        C1, P1 = PR[a['L']]; C2, P2 = PR[b['L']]
        C1, P1, C2, P2 = C1[:topcross], P1[:topcross], C2[:topcross], P2[:topcross]
        K1 = implied_key(m, a['c'][None, -1], C1[:, -1]); K2 = implied_key(m, b['c'][None, 0], C2[:, 0])
        P = (P1[:, None] * P2[None, :]).ravel()
        units.append({'P': P, 'kn': np.repeat(K2[None, :], len(P1), 0).ravel()[:, None],
                      'k': np.repeat(K1[:, None], len(P2), 1).ravel()[:, None],
                      'p': np.repeat(C1[:, -1][:, None], len(P2), 1).ravel()[:, None], 'c': None})
    return units

def group_units(units):
    """stack units of equal shape: key (kind, ncand, npairs) -> dict of arrays with leading unit axis."""
    g = collections.defaultdict(list)
    for u in units:
        g[(tuple(f for f in ('k', 'c', 'p') if u[f] is not None), u['kn'].shape)].append(u)
    out = []
    for (forms, shp), us in g.items():
        d = {'P': np.stack([u['P'] for u in us]), 'kn': np.stack([u['kn'] for u in us])}
        for f in ('k', 'c', 'p'): d[f] = np.stack([np.asarray(u[f]) for u in us]) if f in forms else None
        out.append(d)
    return out

def affine_scores(groups, form):
    tot = np.zeros((29, 29)); A = np.arange(29)
    for g in groups:
        X = g[form]
        if X is None: continue
        kn = g['kn']; U, n, npair = kn.shape
        bneed = (kn[..., None] - A * X[..., None]) % 29  # U x cand x pair x a
        cons = np.all(bneed == bneed[:, :, :1, :], axis=2)  # U x cand x a
        idx = np.arange(U)[:, None, None] * 841 + A * 29 + bneed[:, :, 0, :]
        M = np.bincount(idx.ravel(), (g['P'][:, :, None] * cons).ravel(), minlength=U * 841).reshape(U, 29, 29)
        tot += np.log((1 - RHO) * M * 29.0 ** npair + RHO).sum(axis=0)
    return tot

def anyf_lrt(groups, form, iters=25):
    gs = [g for g in groups if g[form] is not None]
    Q = np.full((29, 29), 1 / 29)
    def step(Q):
        cnt = np.full((29, 29), 0.05); tot = 0.0
        for g in gs:
            X, kn = g[form], g['kn']
            lik = g['P'] * np.prod(Q[X, kn] * 29, axis=2); s = lik.sum(axis=1)
            tot += np.log(s).sum(); r = lik / s[:, None]
            cnt += np.bincount((X * 29 + kn).ravel(), np.repeat(r[..., None], X.shape[2], axis=2).ravel(), minlength=841).reshape(29, 29)
        return tot, cnt / cnt.sum(axis=1, keepdims=True)
    base, Q = step(Q)
    for _ in range(iters): tot, Q = step(Q)
    return 2 * (tot - base)

def t101(ds, PR):
    res = {}
    for m in MODELS:
        groups = group_units(t101_units(ds, PR, m))
        for form in ('k', 'c', 'p'):
            res[f'{m}_aff_{form}'] = float(affine_scores(groups, form).max())
            res[f'{m}_anyf_{form}'] = anyf_lrt(groups, form)
    return res

# ---------------- T102 position laws ----------------
def t102(ds, PR):
    res = {}; A = np.arange(29)
    for m in MODELS:
        for f in ('col', 'line', 'rune_in_page'):
            glob = np.zeros((29, 29)); perpage = collections.defaultdict(lambda: np.zeros((29, 29)))
            for w in ds['words']:
                C, P = PR[w['L']]
                K = implied_key(m, w['c'][None, :], C); x = w['feat'][f]
                bneed = (K[:, :, None] - A[None, None, :] * x[None, :, None]) % 29
                cons = np.all(bneed == bneed[:, :1, :], axis=1)
                M = np.bincount((A[None, :] * 29 + bneed[:, 0, :]).ravel(), (P[:, None] * cons).ravel(), minlength=841).reshape(29, 29)
                s = np.log((1 - RHO) * M * 29.0 ** w['L'] + RHO)
                glob += s; perpage[w['page']] += s
            res[f'{m}_{f}_glob'] = float(glob.max())
            res[f'{m}_{f}_page'] = float(sum(v.max(axis=1) for v in perpage.values()).max())
    return res

# ---------------- T103 number streams under drift ----------------
def sieve(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]
_SEQ = None
def sequences(N=14500):
    global _SEQ
    if _SEQ is not None: return _SEQ
    pr = sieve(2_600_000)
    n = np.arange(N, dtype=np.int64)
    _SEQ = {'primes': pr[:N] % 29, 'prime_of_prime': pr[pr[:N] - 1] % 29, 'prime_cumsum': np.cumsum(pr[:N]) % 29,
            'squares': (n * n) % 29, 'triangular': (n * (n + 1) // 2) % 29, 'n': n % 29}
    return _SEQ

def word_tables(ds, PR, m):
    """per word: dense table W over key tuples (29**L) of prior mass."""
    T = []
    for w in ds['words']:
        C, P = PR[w['L']]
        K = implied_key(m, w['c'][None, :], C)
        idx = np.zeros(len(P), dtype=np.int64)
        for r in range(w['L']): idx = idx * 29 + K[:, r]
        W = np.bincount(idx, P, minlength=29 ** w['L']); T.append(W * 29.0 ** w['L'])
    return T

def band(o):
    c = 0.028 * o; h = 3 * math.sqrt(c) + 5
    return max(0, math.ceil(c - h)), int(math.floor(c + h))

AA = np.arange(1, 29)[:, None, None]; BB = np.arange(29)[None, :, None]
def t103_one(ds, tables, seq, variant):
    words = ds['words']
    groups = collections.defaultdict(list)
    for j, w in enumerate(words):
        u, o = w['unit'][variant]; groups[u].append((o, j))
    total = np.zeros((28, 29))
    for u, lst in groups.items():
        lst.sort()
        Dmax = band(ds['unit_len'][(variant, u)])[1]
        V = None; prev_o = None; prev_lohi = None
        for o, j in lst:
            w = words[j]; lo, hi = band(o); hi = min(hi, Dmax)
            Ds = np.arange(lo, hi + 1)
            n = o + np.arange(w['L'])[:, None] + Ds[None, :]  # L x nD
            t = seq[n]
            idx = np.zeros((28, 29, len(Ds)), dtype=np.int64)
            for r in range(w['L']): idx = idx * 29 + (AA * t[r][None, None, :] + BB) % 29
            S = np.log((1 - RHO) * tables[j][idx] + RHO)
            if V is None:
                newV = S
            else:
                step = math.ceil(0.1 * (o - prev_o)) + 1
                plo, phi_ = prev_lohi
                best = np.full(S.shape, -np.inf)
                for s in range(step + 1):
                    src = Ds - s  # absolute D in prev
                    ok = (src >= plo) & (src <= phi_)
                    if ok.any():
                        cand = np.full(S.shape, -np.inf)
                        cand[:, :, ok] = V[:, :, src[ok] - plo]
                        best = np.maximum(best, cand)
                newV = S + best
            V = newV; prev_o = o; prev_lohi = (lo, hi)
        total += V.max(axis=2)
    return float(total.max()), np.unravel_index(int(total.argmax()), total.shape)

def t103(ds, PR, variants=('book', 'segment', 'paragraph', 'page'), models=('vig', 'beau')):
    res = {}; arg = {}
    S = sequences()
    for m in models:
        tables = word_tables(ds, PR, m)
        for sname, seq in S.items():
            for v in variants:
                s, (ai, b) = t103_one(ds, tables, seq, v)
                res[f'{m}_{sname}_{v}'] = s; arg[f'{m}_{sname}_{v}'] = (int(ai) + 1, int(b))
    return res, arg

# ---------------- synthetic control text ----------------
def control_plain(n, seed=0):
    ws = kjv_words('NT'); rng = random.Random(seed); st = rng.randrange(len(ws) - 20000)
    vals, wid = [], []
    for k, w in enumerate(ws[st:]):
        r = runes_of(w, True)
        for x in r: vals.append(x); wid.append(k)
        if len(vals) >= n: break
    return vals[:n], wid[:n]

def encrypt(plain, keyfn, slots, rng, redraw=0.81):
    """Vigenere with soft doublet redraw (key index advances); keyfn(n_in_unit, slot, prev_c) -> key."""
    out = []; n = 0; prev = None; seg = None
    for i, (p, s) in enumerate(zip(plain, slots)):
        if s['segment'] != seg: seg = s['segment']; n = 0
        while True:
            k = keyfn(n, s, prev); c = (p + k) % 29; n += 1
            if prev is not None and c == prev and rng.random() < redraw: continue
            break
        out.append(c); prev = c
    return out
