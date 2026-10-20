# Shared helpers for NM1-NM3 (nature-math). Read-only use of lab data.
import re, glob, csv, json, ctypes, numpy as np
ROOT = '/mnt/project-files/'
EXCL = ('Paradise', 'Raven', 'Leaves', 'whitman', 'milton', 'shakespeare', 'blake', 'bible', 'Tao', 'Art-of-War', 'cicada-questions', 'Upanishads')
TEXTS = {'sherlock': 'cipher-fingerprint/corpus/1661.txt', 'mobydick2': 'cipher-fingerprint/corpus/2701.txt', 'pride': 'cipher-fingerprint/corpus/pp.txt', 'emerson': 'directions/sources/extra_emerson_essays.txt'}
N = 2896; KC = 13
DIG = {'TH', 'EO', 'NG', 'OE', 'AE', 'IA', 'IO', 'EA'}
def runelen(w):
    w = w.upper(); k = 0; n = 0
    while k < len(w):
        k += 2 if w[k:k + 2] in DIG else 1; n += 1
    return n
def strip_pg(raw):
    m = re.search(r'\*\*\* ?START OF.*?\*\*\*', raw); raw = raw[m.end():] if m else raw
    m = re.search(r'\*\*\* ?END OF', raw); return raw[:m.start()] if m else raw
def sentences(raw):
    raw = raw.replace("'", '').replace('’', '').replace('‘', ''); out = []
    for s in re.split(r'[.!?]+', raw):
        L = [runelen(w) for w in re.findall(r'[A-Za-z]+', s)]
        if L: out.append(L)
    return out
def corpora():
    C = {}
    for f in sorted(glob.glob(ROOT + 'warmth-signal/corpora_extra/*.txt')):
        if any(p in f for p in EXCL): continue
        C[f.split('/')[-1][:-4]] = sentences(strip_pg(open(f, errors='ignore').read()))
    for k, v in TEXTS.items(): C[k] = sentences(strip_pg(open(ROOT + v, errors='ignore').read()))
    C = {k: v for k, v in C.items() if sum(map(len, v)) > 20000}
    names = sorted(C); train = {k: C[k] for k in names[0::2]}; test = {k: C[k] for k in names[1::2]}
    return train, test
def cap(x): return np.minimum(np.asarray(x), KC - 1)
def model(seqs, a=0.5):
    J = np.full((KC, KC), a)
    for x in seqs: x = cap(x); np.add.at(J, (x[:-1], x[1:]), 1)
    P = J / J.sum(); pa = P.sum(1, keepdims=True); pb = P.sum(0, keepdims=True)
    return np.log(P / pa / pb)   # log P(b|a)/P(b) = log P(a,b)/(P(a)P(b))
def score(x, M): x = cap(x); return float(M[x[:-1], x[1:]].sum())
def chunk(S, rng, n=N):
    i = int(rng.integers(0, len(S))); L = []
    while len(L) < n: L += S[i % len(S)]; i += 1
    return np.array(L[:n])
def lp2():
    rows = [r for r in csv.DictReader(open(ROOT + 'atomic/words.csv')) if int(r['page_start']) >= 15 and r['solved'] == 'False']
    rows.sort(key=lambda r: int(r['word_gid'])); return np.array([int(r['length']) for r in rows])
def lp1():
    rows = [r for r in csv.DictReader(open(ROOT + 'atomic/words.csv')) if r['solved'] == 'True']
    rows.sort(key=lambda r: int(r['word_gid'])); return np.array([int(r['length']) for r in rows])
_lib = ctypes.CDLL(ROOT + 'nature-math/scripts/libfarey.so')
_lib.farey_search.restype = ctypes.c_long
def farey(L, M, keep=False):
    L = np.ascontiguousarray(cap(L), dtype=np.int32); M = np.ascontiguousarray(M, dtype=np.float64)
    b = ctypes.c_double(); ba = ctypes.c_double(); bd = ctypes.c_int(); capn = 2600000
    allv = np.zeros(2 * capn, np.float32) if keep else None; al = np.zeros(capn) if keep else None
    n = _lib.farey_search(ctypes.c_int(len(L)), L.ctypes.data_as(ctypes.c_void_p), M.ctypes.data_as(ctypes.c_void_p), ctypes.byref(b), ctypes.byref(ba), ctypes.byref(bd),
                          allv.ctypes.data_as(ctypes.c_void_p) if keep else None, ctypes.c_long(capn), al.ctypes.data_as(ctypes.c_void_p) if keep else None)
    out = dict(best=b.value, alpha=ba.value, dir=bd.value, n=n)
    if keep: out['all'] = allv[:2 * n].reshape(n, 2); out['alphas'] = al[:n]
    return out
def sigma_alpha(a, n=N): return np.argsort((np.arange(n) * a) % 1.0, kind='stable')
def apply(L, sig, d):
    """undo: d=2 seq[r]=L[sig[r]]; d=1 seq[i]=L[rank[i]]"""
    if d == 2: return L[sig]
    rank = np.empty_like(sig); rank[sig] = np.arange(len(sig)); return L[rank]
def plant(P, sig, d):
    """make a cipher order from plaintext P so that apply(cipher, sig, d) == P"""
    C = np.empty_like(P)
    if d == 2: C[sig] = P
    else: rank = np.empty_like(sig); rank[sig] = np.arange(len(sig)); C[rank] = P
    return C
def radinv(i, b):
    r = np.zeros(len(i)); f = 1.0 / b; i = i.copy()
    while i.any(): r += (i % b) * f; i //= b; f /= b
    return r
def sigma_vdc(b, o, n=N): return np.argsort(radinv(np.arange(n) + o, b), kind='stable')
def sigma_crt(orient, off, n=N):
    # blocks of 221 starting at off; head (0..off-1) and tail left in place
    pos = np.arange(n); i = np.arange(221)
    loc = (i % 13) * 17 + (i % 17) if orient == 0 else (i % 17) * 13 + (i % 13)
    sig = pos.copy(); s = off
    while s + 221 <= n: sig[s + loc] = s + i; s += 221   # sigma[r]: block slot loc[i] holds index i
    return sig
PHI = (1 + 5 ** 0.5) / 2
