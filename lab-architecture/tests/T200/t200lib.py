"""Python side of T200: ctypes wrapper, CPython reference program, planting."""
import sys, os, ctypes, random, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture')
from bench import data, lm
HERE = os.path.dirname(os.path.abspath(__file__))
C = ctypes.CDLL(HERE + '/libt200.so'); C.decode.restype = ctypes.c_float
T = lm.trigram()
L3 = T.L3.astype(np.float32).ravel(); L2 = T.L2.astype(np.float32).ravel(); L1 = T.L1.astype(np.float32)
C.set_lm(L3.ctypes.data_as(ctypes.c_void_p), L2.ctypes.data_as(ctypes.c_void_p), L1.ctypes.data_as(ctypes.c_void_p))
REAL = data.lp2().c.astype(np.int8)
Q = 0.8
def set_ct(ct):
    ct = np.ascontiguousarray(ct, dtype=np.int8); C.set_ct(ct.ctypes.data_as(ctypes.c_void_p), len(ct))
set_ct(REAL)
def words(s, n):
    W = np.zeros(n, dtype=np.uint32); C.words(ctypes.c_uint32(s), W.ctypes.data_as(ctypes.c_void_p), n); return W
def reference_encrypt(s, pl, map_, mode, q=Q):
    """The literal CPython program (cm3: key call, then coin call, on every loop test)."""
    r = random.Random(s); out = []; prev = None
    for p in pl:
        while True:
            k = r.randrange(29) if map_ == 0 else int(r.random() * 29)
            u = r.random()
            c = (p + k) % 29 if mode == 0 else ((p - k) % 29 if mode == 1 else (k - p) % 29)
            if c == prev and u < q: continue
            break
        out.append(c); prev = c
    return np.array(out, dtype=np.int8)
def c_encrypt(s, pl, map_, mode, q=Q):
    pl = np.ascontiguousarray(pl, dtype=np.int8); out = np.zeros(len(pl), dtype=np.int8)
    C.encrypt(ctypes.c_uint32(s), map_, mode, ctypes.c_double(q), pl.ctypes.data_as(ctypes.c_void_p), len(pl), out.ctypes.data_as(ctypes.c_void_p))
    return out
def decode(s, map_, mode, n=40, start=0, t_ab=0, thr=-99.0, nw=None, want_plain=False):
    nw = nw or (200 if n <= 40 else n * 8 + 200)
    W = words(s, nw); pl = np.zeros(400, dtype=np.int8)
    sc = C.decode(map_, mode, ctypes.c_double(Q), W.ctypes.data_as(ctypes.c_void_p), nw, start, n, t_ab, ctypes.c_float(thr),
                  pl.ctypes.data_as(ctypes.c_void_p) if want_plain else None)
    return (sc, pl[:n].copy()) if want_plain else sc
def sweep(lo, hi, t_ab, thr_ab, thr40, cap=10000):
    hits = np.zeros(4 * cap, dtype=np.float32); b = ctypes.c_float(-99); na = ctypes.c_long(0)
    nh = C.sweep(ctypes.c_uint32(lo), ctypes.c_uint32(hi), ctypes.c_double(Q), t_ab, ctypes.c_float(thr_ab), ctypes.c_float(thr40),
                 hits.ctypes.data_as(ctypes.c_void_p), cap, ctypes.byref(b), ctypes.byref(na))
    out = [dict(score=float(h[0]), seed=int(np.frombuffer(np.float32(h[1]).tobytes(), dtype=np.uint32)[0]), map=int(h[2]), mode=int(h[3]))
           for h in hits[:4 * nh].reshape(-1, 4)]
    return b.value, out, na.value
def plant(s, map_, mode, n=300, rng=None):
    """Real stream with English encrypted by seed s from rune 0 (stream start = page 0)."""
    p = lm.heldout_text(n, rng).astype(np.int8)
    ct = REAL.copy(); ct[:n] = reference_encrypt(s, p, map_, mode)
    return ct, p
