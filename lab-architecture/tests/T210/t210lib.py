"""T210 helpers: score tables, the alignment kernel, the 8 scorings."""
import sys, ctypes, os
sys.path.insert(0, '/mnt/project-files/lab-architecture')
import numpy as np
from bench import lm, gp

HERE = os.path.dirname(os.path.abspath(__file__))
_lib = ctypes.CDLL(os.path.join(HERE, 'libsw.so'))
_I = np.ctypeslib.ndpointer(np.int32, flags='C'); _D = np.ctypeslib.ndpointer(np.float64, flags='C')
_lib.sw.argtypes = [_I, _I, ctypes.c_int, ctypes.c_int, ctypes.c_int, _D, ctypes.c_double, ctypes.c_int, _D]

M = gp.M


def tables(spelling='letters'):
    """log(29 P(x)) for x = p_j - p_i (Pd) and x = p_j + p_i (Ps), independent English letters."""
    s = np.concatenate([lm.corpus_stream(n, spelling) for n in lm.TRAIN])
    f = np.bincount(s, minlength=M) / len(s)
    Pd = np.array([sum(f[a] * f[(a + x) % M] for a in range(M)) for x in range(M)])
    Ps = np.array([sum(f[a] * f[(x - a) % M] for a in range(M)) for x in range(M)])
    return np.log(M * Pd), np.log(M * Ps)


TD, TS = tables()
# scorings: (name, op on ciphertexts, table). op 0 = c_j - c_i, op 1 = c_j + c_i
SCORINGS = [('diff/Pd', 0, TD), ('diff/Ps', 0, TS), ('sum/Pd', 1, TD), ('sum/Ps', 1, TS)]
GAP = float(np.log(1 / 36.))      # one key skip in either stretch, ~1 per 36 runes
MINSEP = 20


def align(c, op, T, rev, gap=GAP, minsep=MINSEP):
    a = np.ascontiguousarray(c, dtype=np.int32)
    b = np.ascontiguousarray(a[::-1] if rev else a)
    out = np.zeros(5)
    _lib.sw(a, b, len(a), op, rev, np.ascontiguousarray(T, dtype=np.float64), gap, minsep, out)
    n = len(a)
    bi, bj, si, sj = (int(v) for v in out[1:])
    if rev:   # back to original indices of the partner stretch
        bj, sj = n - 1 - bj, n - 1 - sj
    return dict(score=float(out[0]), i=(si, bi), j=(sj, bj))


def all_scorings(c):
    """8 results: 4 sign relations x {same direction, reversed key}."""
    res = {}
    for rev in (0, 1):
        for name, op, T in SCORINGS:
            res[('rev ' if rev else 'fwd ') + name] = align(c, op, T, rev)
    return res
