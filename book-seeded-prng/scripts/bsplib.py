"""Book-seeded PRNG lane (T120). Python side: families, seeds -> init words, ctypes wrappers, data (stream, starts, oracle, unigram)."""
import ctypes, hashlib, json, csv, sys, os, re
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = '/mnt/project-files'
lib = ctypes.CDLL(HERE + '/libbsp.so')
lib.decode.restype = ctypes.c_float
MAXW = 6000
# family: raw generator, init (0 by_array, 1 genrand, 2 int seed), key maps, coin-float id
FAM = {
 'py3':    dict(raw=0, init=0, maps=[0, 1, 2], cf=0),
 'py2':    dict(raw=0, init=0, maps=[1], cf=0),          # py2 randrange/randint/choice = int(random()*n)
 'php7':   dict(raw=0, init=1, maps=[3, 4], cf=1),
 'php5':   dict(raw=1, init=1, maps=[5], cf=1),
 'ruby':   dict(raw=0, init=0, maps=[6, 1], cf=0),       # Ruby 1.9-2.x style: init_by_array for every seed
 'rubyg':  dict(raw=0, init=1, maps=[6, 1], cf=0),       # Ruby 3.x: init_genrand for seeds < 2^32
 'java':   dict(raw=2, init=2, maps=[7, 8], cf=2),
 'perl':   dict(raw=3, init=2, maps=[9], cf=3),
 'glibc':  dict(raw=4, init=2, maps=[10, 11], cf=4),
 'msvc':   dict(raw=5, init=2, maps=[12, 13], cf=5),
}
def programs(fam):
    f = FAM[fam]; out = []
    for m in f['maps']:
        for cm in (0, 1, 2, 3):
            if cm == 2 and f['cf'] not in (0, 2): continue      # coin float already 1 unit
            out.append((m, f['cf'], cm))
    return out
def words_of_int(n):
    n = abs(int(n)); w = []
    while True:
        w.append(n & 0xffffffff); n >>= 32
        if not n: break
    return w
def py3_str_int(s):
    b = s.encode('utf-8'); return int.from_bytes(b + hashlib.sha512(b).digest(), 'big')
def py2_hash(s):
    if not s: return 0
    b = s.encode('utf-8'); M = (1 << 64) - 1          # py2 byte str (UTF-8 source)
    x = (b[0] << 7) & M
    for ch in b: x = ((1000003 * x) & M) ^ ch
    x ^= len(b)
    if x >= 1 << 63: x -= 1 << 64
    if x == -1: x = -2
    return x
def init_words(fam, seed):
    """seed: int, or ('str', s). Returns uint32 key words for gen_raw, or None if the family has no such seed form."""
    f = FAM[fam]
    if isinstance(seed, tuple):
        s = seed[1]
        if fam == 'py3': return words_of_int(py3_str_int(s))
        if fam == 'py2': return words_of_int(py2_hash(s))
        return None
    n = int(seed)
    if f['init'] == 0: return words_of_int(n)
    if fam in ('java',): return [n & 0xffffffff, (n >> 32) & 0xffffffff]
    return [n & 0xffffffff]
def raw(fam, words, n=MAXW):
    W = np.zeros(n, dtype=np.uint64); k = np.array(words, dtype=np.uint32)
    lib.gen_raw(FAM[fam]['raw'], FAM[fam]['init'] if FAM[fam]['init'] < 2 else 0, k.ctypes.data_as(ctypes.c_void_p), len(k),
                W.ctypes.data_as(ctypes.c_void_p), n)
    return W
def encrypt(prog, mode, W, pl, q=0.8, ext=None):
    m, cf, cm = prog; pl = np.asarray(pl, dtype=np.int8); c = np.zeros(len(pl), dtype=np.int8)
    e = np.asarray(ext if ext is not None else np.zeros(len(pl) + 10), dtype=np.float64)
    used = lib.encrypt(m, cf, cm, mode, ctypes.c_double(q), W.ctypes.data_as(ctypes.c_void_p), pl.ctypes.data_as(ctypes.c_void_p), len(pl),
                       e.ctypes.data_as(ctypes.c_void_p), c.ctypes.data_as(ctypes.c_void_p))
    return c, used
# ---------------- data ----------------
sys.path.insert(0, ROOT + '/cipher-fingerprint/scripts')
import fplib as F
REAL = F.REAL.astype(np.int8); N = len(REAL)
def _starts():
    s = set(np.nonzero(F.starts('page'))[0]) | set(np.nonzero(F.starts('segment'))[0])
    red = [float(r['red'] or 0) > 0.5 for r in F._R]                      # red-heading starts, as in T92
    s |= {i for i in range(N) if red[i] and (i == 0 or not red[i - 1])}
    return sorted(int(x) for x in s if x < N - 100)
STARTS = _starts()
PAGESTART = sorted(set(int(x) for x in np.nonzero(F.starts('page'))[0]) | set(STARTS))
def window_len(st, cap=300):
    return min(cap, N - st)                         # fixed 300-rune window (pre-registered)
def letters_runes(w):
    t = re.sub('[^A-Z]', '', w.upper().replace('K', 'C').replace('Q', 'C').replace('V', 'U').replace('Z', 'S'))
    return [F.L2I[ch] for ch in t if ch in F.L2I]
def _train(digraph):
    seq = []
    for f in ('pp.txt', '2701.txt'):
        for w in re.findall(r"[A-Za-z]+", open(F.HERE + '/corpus/' + f, errors='ignore').read())[500:]:
            seq += F.runes_of(w) if digraph else letters_runes(w)
    return np.array(seq)
SEQ_L = _train(False); SEQ_B = _train(True)
_pl = (np.bincount(SEQ_L, minlength=29) + 1) / (len(SEQ_L) + 29); _pb = (np.bincount(SEQ_B, minlength=29) + 1) / (len(SEQ_B) + 29)
UNI = (np.log(0.5 * _pl + 0.5 * _pb) + np.log(29)).astype(np.float32)     # order-free: letter-level and book-spelling English mixed
def oracle(fn='vig'):
    """ORC[i][p] = log(29 * P(plaintext rune p | short-word shape at i)). The crib posteriors (key_posterior_*.csv) are converted back to plaintext:
    with a uniform key prior the key posterior at a crib is the plaintext reading prior shifted by the real ciphertext (vig k = c - p, beau k = c + p).
    Mode-independent, so it also scores planted controls."""
    O = np.zeros((20000, 29), dtype=np.float32)
    for r in csv.DictReader(open(ROOT + '/short-word-cribs/results/key_posterior_%s.csv' % fn)):
        i = int(r['i']); c = int(REAL[i]); p = np.zeros(29)
        ks = [(int(r['k%d' % j]), float(r['p%d' % j])) for j in (1, 2, 3)]
        rest = max(1e-3, 1 - sum(x[1] for x in ks)) / 26; p[:] = rest
        for k, pr in ks:
            pp = (c - k) % 29 if fn == 'vig' else (k - c) % 29
            p[pp] = max(pr, rest)
        p /= p.sum(); O[i] = np.log(29 * p)
    return O
ORC = oracle()
def setup(ct=None):
    ct = REAL if ct is None else np.asarray(ct, dtype=np.int8)
    lib.set_ct(ct.ctypes.data_as(ctypes.c_void_p), len(ct))
    lib.set_uni(UNI.ctypes.data_as(ctypes.c_void_p))
    lib.set_orc(ORC.ctypes.data_as(ctypes.c_void_p), 0)
def decode(prog, mode, W, start, n, abandon=-99.0, worc=1.0, want_plain=True):
    m, cf, cm = prog; u = ctypes.c_float(); o = ctypes.c_float(); no = ctypes.c_int(); pl = np.zeros(420, dtype=np.int8)
    sc = lib.decode(m, cf, cm, mode, W.ctypes.data_as(ctypes.c_void_p), start, n, ctypes.c_float(abandon), ctypes.c_float(worc),
                    ctypes.byref(u), ctypes.byref(o), ctypes.byref(no), pl.ctypes.data_as(ctypes.c_void_p) if want_plain else None)
    return dict(score=float(sc), uni=float(u.value), orc=float(o.value), norc=int(no.value), plain=pl[:n].copy())
def lat(v): return ''.join(F.LAT[x] if len(F.LAT[x]) == 1 else '(' + F.LAT[x] + ')' for x in v)

def holmes(n, rng, digraph=False):
    txt = open(F.HERE + '/corpus/1661.txt', errors='ignore').read(); ws = re.findall(r"[A-Za-z]+", txt)[500:]
    a = rng.randrange(len(ws) - 3 * n); seq = []
    for w in ws[a:]:
        seq += F.runes_of(w) if digraph else letters_runes(w)
        if len(seq) >= n: break
    return np.array(seq[:n], dtype=np.int8)
def plant(fam, seed, prog, mode, start, n=300, q=0.8, rng=None, digraph=False):
    """real stream with a planted n-rune stretch at start, encrypted by the literal program (coin external for cm 0)."""
    pl = holmes(n, rng, digraph); W = raw(fam, init_words(fam, seed))
    ext = np.array([rng.random() for _ in range(n + 10)])
    c, used = encrypt(prog, mode, W, pl, q, ext)
    ct = REAL.copy(); ct[start:start + n] = c
    return ct, pl
_POOLL = None
def pool_letters():
    global _POOLL
    if _POOLL is None:
        import collections
        by = collections.defaultdict(list)
        txt = open(F.HERE + '/corpus/1661.txt', errors='ignore').read()
        for w in re.findall(r"[A-Za-z]+", txt)[500:]:
            x = letters_runes(w)
            if x: by[len(x)].append(x)
        _POOLL = by
    return _POOLL
def plain_aligned(start, n, rng, digraph=False):
    """held-out Holmes words with the real LP2 word lengths at [start, start+n) (so the short-word oracle applies to plants)"""
    by = F.pool('holmes') if digraph else pool_letters()
    full = F.plaintext(by, rng); return full[start:start + n].astype(np.int8)
def plant_aligned(fam, seed, prog, mode, start, n=300, q=0.8, rng=None, digraph=False):
    pl = plain_aligned(start, n, rng, digraph); W = raw(fam, init_words(fam, seed))
    ext = np.array([rng.random() for _ in range(n + 10)])
    c, used = encrypt(prog, mode, W, pl, q, ext)
    ct = REAL.copy(); ct[start:start + n] = c
    return ct, pl
