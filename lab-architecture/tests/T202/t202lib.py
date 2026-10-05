"""T202 helpers: difference score table, the sw3 kernel wrapper, affine maps of T211's streams."""
import sys, os, ctypes, math, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture'); sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T211')
from bench import lm, gp
HERE = os.path.dirname(os.path.abspath(__file__))
_lib = ctypes.CDLL(HERE + '/libsw3.so')
_D = np.ctypeslib.ndpointer(np.float64, flags='C'); _I = np.ctypeslib.ndpointer(np.int32, flags='C')
_lib.sw3.argtypes = [_D, _I, _D, _I, ctypes.c_int, ctypes.c_int, ctypes.c_double, _D]
M = 29; LSKIP, LESC = math.log(0.8), math.log(0.2)

def diff_table():
    """log(29 P(p_i - p_{i-1})) for English (half letter, half book spelling; adjacent runes inside the running stream)."""
    f = 0
    for sp in ('letters', 'book'):
        s = np.concatenate([lm.corpus_stream(n, sp) for n in lm.TRAIN])
        f = f + 0.5 * np.bincount((s[1:] - s[:-1]) % M, minlength=M) / (len(s) - 1)
    return np.log(M * np.maximum(f, 1e-4))
SD = diff_table(); SD_REF = np.ascontiguousarray(SD[(-np.arange(M)) % M])

def align(c, K, reflect=False):
    c = np.asarray(c, dtype=np.int64); K = np.ascontiguousarray(np.asarray(K, dtype=np.int64) % M, dtype=np.int32)
    dc = np.ascontiguousarray(np.r_[0, (c[1:] - c[:-1]) % M], dtype=np.int32)
    esc = np.ascontiguousarray(np.r_[0.0, np.where(c[1:] == c[:-1], LESC, 0.0)])
    out = np.zeros(5)
    _lib.sw3(SD_REF if reflect else np.ascontiguousarray(SD), dc, esc, K, len(c), len(K), LSKIP, out)
    return dict(score=float(out[0]), end=(int(out[1]), int(out[2])), start=(int(out[3]), int(out[4])))

def best_affine(c, T):
    """Max over multipliers a = 1..28 and both score orientations (covers vig/beau/varb and every shift b)."""
    T = np.asarray(T, dtype=np.int64) % M; best = None
    for a in range(1, M):
        for ref in (False, True):
            r = align(c, (a * T) % M, ref); r.update(a=a, reflect=ref)
            if best is None or r['score'] > best['score']: best = r
    return best

# ---- sw4: unigram scorer, all 29 shifts b per pass (the difference scorer above has ~0.05 nats/rune of signal: too weak) ----
import t211lib as T211
_lib4 = ctypes.CDLL(HERE + '/libsw4.so')
_F = np.ctypeslib.ndpointer(np.float32, flags='C')
_lib4.sw4.argtypes = [_F, _I, _F, _I, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_float, _F, _I, _I]
U = T211.U
def _rot(beau):
    R = np.full((M, 32), -50.0, dtype=np.float32)
    for x in range(M):
        for b in range(M):
            # vig: p = c - (K + b) = x - b ; beau: p = (K + b) - c = x + b
            R[x, b] = U[(x + b) % M] if beau else U[(x - b) % M]
    return np.ascontiguousarray(R)
R_VIG, R_BEAU = _rot(False), _rot(True)

def align4(c, K, beau):
    """K = a*T mod 29 (b-free). Returns best over b for this (a, sign)."""
    c32 = np.ascontiguousarray(np.asarray(c) % M, dtype=np.int32); K32 = np.ascontiguousarray(np.asarray(K) % M, dtype=np.int32)
    esc = np.ascontiguousarray(np.r_[0.0, np.where(c32[1:] == c32[:-1], LESC, 0.0)], dtype=np.float32)
    ob = np.zeros(32, np.float32); oi = np.zeros(32, np.int32); oj = np.zeros(32, np.int32)
    _lib4.sw4(R_BEAU if beau else R_VIG, c32, esc, K32, len(c32), len(K32), int(beau), LSKIP, ob, oi, oj)
    b = int(np.argmax(ob[:M]))
    return dict(score=float(ob[b]), b=b, end=(int(oi[b]), int(oj[b])))

def best_affine4(c, T, a_list=range(1, M)):
    """Max over a (1..28), b (0..28), vig (covers varb via -a,-b) and beau. Start found by one sw2 rerun at the best (a, b, sign)."""
    T = np.asarray(T, dtype=np.int64) % M; best = None
    for a in a_list:
        for beau in (False, True):
            r = align4(c, (a * T) % M, beau); r.update(a=a, sign='beau' if beau else 'vig')
            if best is None or r['score'] > best['score']: best = r
    return best
