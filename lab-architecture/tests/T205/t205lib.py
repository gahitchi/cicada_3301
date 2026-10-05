"""T205 helpers: decimal digit streams, digit-to-key rules, the swd kernel wrapper, and the literal digit program (for plants)."""
import sys, os, ctypes, math, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture'); sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T211'); sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T202')
import t202lib as X
HERE = os.path.dirname(os.path.abspath(__file__)); M = 29
_lib = ctypes.CDLL(HERE + '/libswd.so')
_F = np.ctypeslib.ndpointer(np.float32, flags='C'); _I = np.ctypeslib.ndpointer(np.int32, flags='C')
_lib.swd.argtypes = [_F, _I, _I, _I, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_float, ctypes.c_float, _F, _I, _I]
ND = 200_000

def digits(name, nd=ND):
    cache = HERE + f'/digits_{name}.npy'
    if os.path.exists(cache): return np.load(cache)
    if name in ('pi', 'e', 'phi', 'sqrt2'):
        import mpmath as mp
        mp.mp.dps = nd + 20
        x = {'pi': mp.pi, 'e': mp.e, 'phi': (1 + mp.sqrt(5)) / 2, 'sqrt2': mp.sqrt(2)}[name]
        s = mp.nstr(+x, nd + 10, strip_zeros=False).replace('.', '')
    else:
        parts = []; tot = 0; k = 1
        if name == 'primes_concat':
            lim = 400000; sv = np.ones(lim, bool); sv[:2] = False
            for q in range(2, int(lim ** .5) + 1):
                if sv[q]: sv[q * q::q] = False
            gen = (str(p) for p in np.nonzero(sv)[0])
        elif name == 'champernowne': gen = (str(i) for i in range(1, 10 ** 7))
        elif name == 'pow3301': gen = (str(3301 ** i) for i in range(1, 10 ** 5))
        elif name == 'fib_concat':
            def fg():
                a, b = 1, 1
                while True: yield str(a); a, b = b, a + b
            gen = fg()
        for t in gen:
            parts.append(t); tot += len(t)
            if tot > nd + 10: break
        s = ''.join(parts)
    d = np.frombuffer(s[:nd].encode(), dtype=np.uint8).astype(np.int32) - 48
    np.save(cache, d); return d

RULES = {'2d': (2, 100), '2d_rej87': (2, 87), '3d': (3, 1000), '3d_rej986': (3, 986)}
def key_tables(d, rule):
    w, lim = RULES[rule]; N = len(d)
    val = np.full(N, -1, np.int64)
    for t in range(w): val[:N - w + 1] = (val[:N - w + 1] if t else 0) * 10 + d[t:N - w + 1 + t]
    val[N - w + 1:] = -1
    K = np.zeros(N, np.int32); A = np.full(N, -1, np.int32)
    for s in range(N - 1, -1, -1):
        if val[s] < 0: continue
        if val[s] < lim: K[s] = val[s] % M; A[s] = s + w
        elif s + w < N and A[s + w] >= 0: K[s] = K[s + w]; A[s] = A[s + w]
    return K, A

def align(c, K, A, sign):
    c32 = np.ascontiguousarray(np.asarray(c) % M, dtype=np.int32)
    KK = np.ascontiguousarray((-K) % M if sign == 'varb' else K, dtype=np.int32)
    R = X.R_BEAU if sign == 'beau' else X.R_VIG
    ob = np.zeros(32, np.float32); oi = np.zeros(32, np.int32); oj = np.zeros(32, np.int32)
    _lib.swd(R, c32, KK, np.ascontiguousarray(A, dtype=np.int32), len(c32), len(KK), int(sign == 'beau'), math.log(0.8), math.log(0.2), ob, oi, oj)
    b = int(np.argmax(ob[:M])); return dict(score=float(ob[b]), b=b, end=(int(oi[b]), int(oj[b])), sign=sign)

def best(c, K, A):
    return max((align(c, K, A, sg) for sg in ('vig', 'beau', 'varb')), key=lambda r: r['score'])

def program(p, d, rule, start, b, sign, prev, rng=None, keep=(0, 1)):
    """The literal digit program. Returns (c, end position)."""
    w, lim = RULES[rule]; pos = start; out = []; last = prev
    def readkey():
        nonlocal pos
        while True:
            v = int(''.join(map(str, d[pos:pos + w]))); pos += w
            if v < lim: return v % M
    for x in p:
        while True:
            k = (readkey() + b) % M
            y = (x + k) % M if sign == 'vig' else (k - x) % M if sign == 'beau' else (x - k) % M
            if last is None or y != last: break
            coin = int(d[pos]); pos += 1
            if coin in keep: break
        out.append(y); last = y
    return np.array(out), pos
