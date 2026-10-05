"""T206 helpers: hex (base-16) digit streams and nibble rules on top of T205's swd kernel."""
import sys, os, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T205')
import t205lib as D
HERE = os.path.dirname(os.path.abspath(__file__)); M = 29; NH = 200_000
RULES = {'2h': (2, 256), '2h_rej232': (2, 232), '3h': (3, 4096), '3h_rej4089': (3, 4089)}

def hexdigits(name, nh=NH):
    cache = HERE + f'/hex_{name}.npy'
    if os.path.exists(cache): return np.load(cache)
    import mpmath as mp
    mp.mp.dps = int(nh * 1.2042) + 30
    x = {'pi': mp.pi, 'e': mp.e, 'phi': (1 + mp.sqrt(5)) / 2, 'sqrt2': mp.sqrt(2)}[name]
    i = int(mp.floor(x * mp.mpf(16) ** nh)); s = format(i, 'x')[:nh]
    d = np.array([int(ch, 16) for ch in s], dtype=np.int32); np.save(cache, d); return d

def key_tables(d, rule):
    w, lim = RULES[rule]; N = len(d)
    val = np.full(N, -1, np.int64)
    for t in range(w): val[:N - w + 1] = (val[:N - w + 1] if t else 0) * 16 + d[t:N - w + 1 + t]
    val[N - w + 1:] = -1
    K = np.zeros(N, np.int32); A = np.full(N, -1, np.int32)
    for s in range(N - 1, -1, -1):
        if val[s] < 0: continue
        if val[s] < lim: K[s] = val[s] % M; A[s] = s + w
        elif s + w < N and A[s + w] >= 0: K[s] = K[s + w]; A[s] = A[s + w]
    return K, A

def program(p, d, rule, start, b, sign, prev, keep=(0, 1, 2)):
    w, lim = RULES[rule]; pos = start; out = []; last = prev
    def readkey():
        nonlocal pos
        while True:
            v = 0
            for t in range(w): v = v * 16 + int(d[pos + t])
            pos += w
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
best = D.best

import hashlib
SEEDS = {'anend': bytes.fromhex('36367763ab73783c7af284446c59466b4cd653239a311cb7116d4618dee09a8425893dc7500b464fdaf1672d7bef5e891c6e2274568926a49fb4f45132c2a8b4'),
         'pgpfpr': bytes.fromhex('6D854CD7933322A601C3286D181F01E57A35090F'), '3301': b'3301', 'liberprimus': b'LIBER PRIMUS'}
def hashstream(seed, alg, nh=40_000):
    h = getattr(hashlib, alg); out = b''; d = h(SEEDS[seed]).digest()
    while len(out) * 2 < nh: out += d; d = h(d).digest()
    s = out.hex()[:nh]; return np.array([int(ch, 16) for ch in s], dtype=np.int32)
def stream(name):
    if name.startswith('hash_'):
        _, seed, alg = name.split('_'); return hashstream(seed, alg)
    return hexdigits(name)
