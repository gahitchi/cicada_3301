"""T208 helpers: book-phrase hash streams (hex digits), fast key tables, anchored short alignments (shift b = 0 only)."""
import sys, os, ctypes, math, hashlib, json, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T205'); sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T202'); sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T211'); sys.path.insert(0, '/mnt/project-files/lab-architecture')
import t205lib as D, t202lib as X
HERE = os.path.dirname(os.path.abspath(__file__)); M = 29
_k = ctypes.CDLL(HERE + '/libktab.so'); _I = np.ctypeslib.ndpointer(np.int32, flags='C')
_k.ktab.argtypes = [_I, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, _I, _I]
RULES = {'2h': (2, 256), '2h_rej232': (2, 232), '3h': (3, 4096), '3h_rej4089': (3, 4089)}
HASHES = ('md5', 'sha1', 'sha256', 'sha512'); MODES = ('chain', 'ctr')
NH = 320

def seeds():
    d = json.load(open('/mnt/project-files/book-seeded-prng/results/seeds.json'))
    return list(dict.fromkeys(list(d['strings']) + [str(int(x)) for x in d['numbers']]))

def hexstream(seed, alg, mode, nh=NH):
    h = getattr(hashlib, alg); s = seed.encode() if isinstance(seed, str) else seed; out = b''
    if mode == 'chain':
        x = h(s).digest()
        while len(out) * 2 < nh: out += x; x = h(x).digest()
    else:
        i = 0
        while len(out) * 2 < nh: out += h(s + str(i).encode()).digest(); i += 1
    return np.frombuffer(out.hex()[:nh].encode(), np.uint8).astype(np.int32) - np.where(np.frombuffer(out.hex()[:nh].encode(), np.uint8) >= 97, 87, 48).astype(np.int32)

def tables(d, rule):
    w, lim = RULES[rule]; N = len(d); K = np.zeros(N, np.int32); A = np.zeros(N, np.int32)
    _k.ktab(np.ascontiguousarray(d, dtype=np.int32), N, w, 16, lim, K, A); return K, A

_ob = np.zeros(32, np.float32); _oi = np.zeros(32, np.int32); _oj = np.zeros(32, np.int32)
def score0(c, K, A, sign):
    """local alignment score with shift b = 0 (lane 0)."""
    KK = np.ascontiguousarray((-K) % M if sign == 'varb' else K, dtype=np.int32)
    D._lib.swd(X.R_BEAU if sign == 'beau' else X.R_VIG, c, KK, A, len(c), len(KK), int(sign == 'beau'), math.log(0.8), math.log(0.2), _ob, _oi, _oj)
    return float(_ob[0]), int(_oi[0]), int(_oj[0])
