"""T211 helpers: math key streams, the scoring tables and the alignment kernel (sw2.c)."""
import sys, os, ctypes, math
sys.path.insert(0, '/mnt/project-files/lab-architecture')
import numpy as np
from bench import lm, gp

HERE = os.path.dirname(os.path.abspath(__file__))
_lib = ctypes.CDLL(os.path.join(HERE, 'libsw2.so'))
_D = np.ctypeslib.ndpointer(np.float64, flags='C'); _I = np.ctypeslib.ndpointer(np.int32, flags='C')
_lib.sw2.argtypes = [_D, _I, _D, _I, _I, ctypes.c_int, ctypes.c_int, ctypes.c_double, _D]
M = gp.M
SIGNS = ('vig', 'beau', 'varb')
LSKIP, LESC = math.log(0.8), math.log(0.2)


def unigram():
    """English rune frequencies, half letter-by-letter spelling and half the book's rune spelling (TH, NG, EA... as one rune),
    so that neither spelling is scored as impossible."""
    f = 0
    for sp in ('letters', 'book'):
        s = np.concatenate([lm.corpus_stream(n, sp) for n in lm.TRAIN])
        f = f + 0.5 * np.bincount(s, minlength=M) / len(s)
    return np.log(M * np.maximum(f, 1e-4))


U = unigram()


def _dec(c, k, sign, s):
    return (c - k - s) % M if sign == 'vig' else (k + s - c) % M if sign == 'beau' else (c + k + s) % M


def align(c, K, sign, shift, U=U):
    c = np.asarray(c, dtype=np.int64); K = np.asarray(K, dtype=np.int64) % M
    n, N = len(c), len(K)
    ks = np.arange(M)
    tab = np.ascontiguousarray(U[_dec(c[:, None], ks[None, :], sign, shift)], dtype=np.float64)
    dc = np.r_[-1, (c[1:] - c[:-1]) % M] if sign != 'varb' else np.r_[-1, (c[:-1] - c[1:]) % M]
    esc = np.r_[0.0, np.where(c[1:] == c[:-1], LESC, 0.0)]
    dK = np.r_[-2, (K[1:] - K[:-1]) % M]
    out = np.zeros(5)
    _lib.sw2(tab, np.ascontiguousarray(dc, dtype=np.int32), np.ascontiguousarray(esc), np.ascontiguousarray(K, dtype=np.int32),
             np.ascontiguousarray(dK, dtype=np.int32), n, N, LSKIP, out)
    return dict(score=float(out[0]), end=(int(out[1]), int(out[2])), start=(int(out[3]), int(out[4])), sign=sign, shift=shift)


def best_all(c, K):
    """Max over 3 signs x 29 shifts."""
    return max((align(c, K, sg, s) for sg in SIGNS for s in range(M)), key=lambda r: r['score'])


# ---------------- streams ----------------
def primes_upto(m):
    s = np.ones(m + 1, dtype=bool); s[:2] = False
    for i in range(2, int(m ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]


def totients(m):
    phi = np.arange(m + 1)
    for p in primes_upto(m):
        phi[p::p] -= phi[p::p] // p
    return phi


def sigma(m):
    s = np.zeros(m + 1, dtype=np.int64)
    for d in range(1, m + 1):
        s[d::d] += d
    return s


def base_digits(x_str_digits, base):
    raise NotImplementedError


def const_digits_base29(name, n):
    """n base-29 digits of a constant after the point (mpmath)."""
    import mpmath as mp
    mp.mp.dps = int(n * math.log10(29)) + 30
    x = {'pi': mp.pi, 'e': mp.e, 'phi': (1 + mp.sqrt(5)) / 2, 'sqrt2': mp.sqrt(2)}[name]
    x = x - mp.floor(x)
    out = []
    v = int(mp.floor(x * mp.mpf(29) ** n))
    for _ in range(n):
        out.append(v % 29); v //= 29
    return np.array(out[::-1])


def collatz_steps(m):
    out = np.zeros(m + 1, dtype=np.int64)
    for k in range(2, m + 1):
        x, s = k, 0
        while x >= k:
            x = x // 2 if x % 2 == 0 else 3 * x + 1; s += 1
        out[k] = s + out[x]
    return out


def partitions_mod(m, mod=29):
    p = [1] + [0] * m
    for k in range(1, m + 1):
        tot, j = 0, 1
        while True:
            g1 = j * (3 * j - 1) // 2
            if g1 > k: break
            sgn = 1 if j % 2 else -1
            tot += sgn * p[k - g1]
            g2 = j * (3 * j + 1) // 2
            if g2 <= k: tot += sgn * p[k - g2]
            j += 1
        p[k] = tot % mod
    return np.array(p)


def streams(N):
    """name -> integer stream of length >= N (values reduced mod 29 by the kernel)."""
    P = primes_upto(int(N * (math.log(N) + math.log(math.log(N)) + 3)))[:N + 2]
    S = {}
    S['primes'] = P[:N]
    S['primes-1 (phi of primes)'] = P[:N] - 1
    S['prime gaps'] = np.diff(P)[:N]
    S['primes mod 1033'] = P[:N] % 1033
    S['primes mod 3301'] = P[:N] % 3301
    S['prime running sum'] = np.cumsum(P[:N] % 29)
    S['prime index pi(n)'] = np.searchsorted(P, np.arange(1, N + 1), side='right')
    S['totient phi(n)'] = totients(N + 1)[1:N + 1]
    S['sigma(n)'] = sigma(N + 1)[1:N + 1] % 29
    S['collatz steps'] = collatz_steps(N + 1)[1:N + 1]
    S['partitions p(n)'] = partitions_mod(N)[1:N + 1] if N <= 60000 else partitions_mod(60000)[1:]
    phi = (1 + 5 ** 0.5) / 2
    nn = np.arange(1, N + 1, dtype=np.float64)
    S['beatty n*phi'] = np.floor(nn * phi).astype(np.int64)
    S['beatty n*pi'] = np.floor(nn * math.pi).astype(np.int64)
    S['beatty n*e'] = np.floor(nn * math.e).astype(np.int64)
    for k in ('pi', 'e', 'phi', 'sqrt2'):
        S[k + ' base-29 digits'] = const_digits_base29(k, min(N, 40000))
    return S
