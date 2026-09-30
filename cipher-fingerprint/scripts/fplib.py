"""Cipher fingerprint lane (thread "Which cipher fits the unsolved pages", 2026-09-30).
Real LP2 unsolved stream + word/line/page/segment structure, book-spelling plaintext pools, fingerprint features."""
import csv, re, collections, random, os
import numpy as np
ROOT = '/mnt/project-files'
HERE = ROOT + '/cipher-fingerprint'
LAT = ["F","U","TH","O","R","C","G","W","H","N","I","J","EO","P","X","S","T","B","E","M","L","NG","OE","D","A","AE","Y","IA","EA"]
L2I = {l: i for i, l in enumerate(LAT)}
DG = ['TH', 'EO', 'NG', 'OE', 'AE', 'IA', 'IO', 'EA']

def runes_of(word):
    """book spelling (LP2 solved pages): digraphs TH EO NG OE AE IA(IO) EA as one rune; K,Q->C, V->U, Z->S"""
    t = re.sub('[^A-Z]', '', word.upper().replace('K', 'C').replace('Q', 'C').replace('V', 'U').replace('Z', 'S'))
    out, i = [], 0
    while i < len(t):
        m = [d for d in DG if t.startswith(d, i)]
        if m: out.append(L2I['IA' if m[0] == 'IO' else m[0]]); i += 2; continue
        if t[i] in L2I: out.append(L2I[t[i]])
        i += 1
    return out

# ---------- real stream ----------
_R = sorted([r for r in csv.DictReader(open(ROOT + '/atomic/runes.csv')) if r['kind'] == 'rune' and r['part'] == 'LP2' and r['solved'] != 'True'],
            key=lambda r: int(r['rune_gid']))
REAL = np.array([int(r['value']) for r in _R], dtype=np.int64)
N = len(REAL)
def _ids(key):
    out, m = [], {}
    for r in _R: out.append(m.setdefault(r[key], len(m)))
    return np.array(out)
WORD = _ids('word_gid'); LINE = _ids('line_gid'); PAGE = _ids('page'); SEG = _ids('segment'); CLAUSE = _ids('clause_gid')
POS = np.zeros(N, dtype=np.int64)
for i in range(1, N): POS[i] = POS[i-1] + 1 if WORD[i] == WORD[i-1] else 0
WLEN = np.bincount(WORD)
WORDLENS = [int(x) for x in WLEN]           # in order
WSTART = np.r_[0, np.cumsum(WLEN)[:-1]]
def starts(unit):
    u = {'word': WORD, 'line': LINE, 'page': PAGE, 'segment': SEG, 'clause': CLAUSE}[unit]
    s = np.zeros(N, dtype=bool); s[0] = True; s[1:] = u[1:] != u[:-1]; return s

# ---------- plaintext pools (book spelling), grouped by rune length, text order kept ----------
def _pool_from_words(words):
    by = collections.defaultdict(list)
    for w in words:
        x = runes_of(w)
        if x: by[len(x)].append(x)
    return by
def pool(name):
    if name == 'lp':    # solved Liber Primus plaintext words (LP1 + LP2 solved sections), from decryption-schema
        import json
        secs = json.load(open(ROOT + '/decryption-schema/results/sections.json'))
        words = []
        for s in secs: words += re.findall(r"[A-Z]+", s['plaintext'])
        by = _pool_from_words(words)
        # LP has few long words: top up lengths with < 12 examples from Pride and Prejudice (flagged in the report)
        pp = pool('pp')
        for L in range(1, 20):
            if len(by[L]) < 12: by[L] += pp[L][:200]
        return by
    f = {'pp': 'pp.txt', 'moby': '2701.txt', 'holmes': '1661.txt'}[name]
    txt = open(HERE + '/corpus/' + f, errors='ignore').read()
    a = txt.find('*** START'); txt = txt[a if a > 0 else 0:]
    return _pool_from_words(re.findall(r"[A-Za-z]+", txt)[200:])
def text_stream(name, n, rng):
    f = {'pp': 'pp.txt', 'moby': '2701.txt', 'holmes': '1661.txt'}[name]
    txt = open(HERE + '/corpus/' + f, errors='ignore').read()
    seq = []
    for w in re.findall(r"[A-Za-z]+", txt)[500:]: seq += runes_of(w)
    a = rng.randrange(len(seq) - n - 1); return np.array(seq[a:a+n])
def plaintext(by, rng):
    """one plaintext stream with the real word-length sequence; words taken in corpus order per length from random starts"""
    ptr = {L: rng.randrange(len(v)) for L, v in by.items() if v}
    out = []
    for L in WORDLENS:
        lst = by.get(L) or by[max(k for k in by if by[k])]
        w = lst[ptr.get(L, 0) % len(lst)]; ptr[L] = ptr.get(L, 0) + 1
        out += w[:L] if len(w) >= L else (w + [rng.randrange(29) for _ in range(L - len(w))])
    return np.array(out, dtype=np.int64)

# ---------- features ----------
SAME = [None] + [WORD[k:] == WORD[:-k] for k in range(1, 13)]
def features(c):
    c = np.asarray(c, dtype=np.int64); f = collections.OrderedDict()
    cnt = np.bincount(c, minlength=29)
    f['ioc'] = float((cnt * (cnt - 1)).sum() / (N * (N - 1)) * 29)
    f['uni_chi2'] = float(((cnt - N / 29) ** 2 / (N / 29)).sum())
    f['F_frac'] = float(cnt[0] / N * 29)
    for k in range(1, 13):
        eq = c[k:] == c[:-k]; s = SAME[k]
        f['in%d' % k] = float(eq[s].mean() * 29)
        f['x%d' % k] = float(eq[~s].mean() * 29)
    f['lag5_contrast'] = f['in5'] - np.mean([f['in%d' % k] for k in (2, 3, 4, 6, 7, 8)])
    for k in range(1, 7):     # difference-distribution flatness (autokey / feedback detector), zero bin excluded
        d = (c[k:] - c[:-k]) % 29; h = np.bincount(d, minlength=29)[1:]
        f['dchi%d' % k] = float(((h - h.mean()) ** 2 / h.mean()).sum())
    d = (c[1:] - c[:-1]) % 29; h = np.bincount(d, minlength=29)
    f['d1_pm1'] = float((h[1] + h[28]) / h[1:].mean() / 2)          # redraw-by-output+1 detector
    first = c[WSTART[WLEN >= 2]]; last = c[(WSTART + WLEN - 1)[WLEN >= 2]]
    for nm, v in (('first_chi2', first), ('last_chi2', last)):
        h = np.bincount(v, minlength=29); e = len(v) / 29; f[nm] = float(((h - e) ** 2 / e).sum())
    s = 0.0
    for j in range(6):
        v = c[POS == j]; h = np.bincount(v, minlength=29); e = len(v) / 29; s += ((h - e) ** 2 / e).sum()
    f['pos_chi2'] = float(s)
    one = c[WSTART[WLEN == 1]]; h = np.bincount(one, minlength=29)
    f['oneword_max'] = float(h.max())                                 # word-level determinism detector (83 one-rune words)
    # periodic key detector: max mean column IoC over periods 2..40
    best = 0
    for p in range(2, 41):
        tot = 0
        for r in range(p):
            col = c[r::p]; h = np.bincount(col, minlength=29); n = len(col); tot += (h * (h - 1)).sum() / (n * (n - 1)) * 29
        best = max(best, tot / p)
    f['period_max_ioc'] = float(best)
    # repeated n-grams and word-split agreement
    for n in (4, 5, 6):
        key = np.zeros(N - n + 1, dtype=np.int64)
        for j in range(n): key = key * 29 + c[j:N - n + 1 + j]
        _, inv, cn = np.unique(key, return_inverse=True, return_counts=True)
        f['rep%d' % n] = float((cn * (cn - 1) // 2).sum())
        if n == 5:
            spl = np.zeros(N - 4, dtype=np.int64)
            for j in range(4): spl = spl * 2 + (WORD[j + 1:N - 3 + j] != WORD[j:N - 4 + j])
            same = tot = 0
            grp = collections.defaultdict(list)
            for i in np.nonzero(cn[inv] > 1)[0]: grp[inv[i]].append(i)
            for lst in grp.values():
                for a in range(len(lst)):
                    for b in range(a + 1, len(lst)):
                        tot += 1; same += spl[lst[a]] == spl[lst[b]]
            f['rep5_samesplit'] = float(same) ; f['rep5_pairs'] = float(tot)
    # isomorphs: 10-windows with >=2 internal repeats sharing the same repeat pattern (vectorised)
    W = 10; M = N - W; code = np.zeros(M, dtype=np.int64); nrep = np.zeros(M, dtype=np.int64)
    for j in range(W):
        fi = np.full(M, j, dtype=np.int64)
        for m in range(j - 1, -1, -1):
            fi = np.where(c[m:m + M] == c[j:j + M], m, fi)
        code = code * 10 + fi; nrep += fi != j
    v = code[nrep >= 2]; _, cn = np.unique(v, return_counts=True)
    f['iso10'] = float((cn * (cn - 1) // 2).sum())
    return f

def features_b(c):
    """T91b in-word difference profile (addendum A)"""
    c = np.asarray(c, dtype=np.int64); f = collections.OrderedDict()
    for k in range(2, 8):
        s = SAME[k]; d = ((c[k:] - c[:-k]) % 29)[s]; h = np.bincount(d, minlength=29)[1:]
        f['indchi%d' % k] = float(((h - h.mean()) ** 2 / h.mean()).sum())
    return f
