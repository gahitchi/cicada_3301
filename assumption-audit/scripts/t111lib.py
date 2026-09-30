"""T111 helpers: drift-aware key-reuse log LR (kr.c) and control constructions."""
import sys, os, ctypes, random
import numpy as np
sys.path.insert(0, '/mnt/project-files/cipher-fingerprint/scripts')
import fplib as F, gen
HERE = os.path.dirname(os.path.abspath(__file__))
lib = ctypes.CDLL(HERE + '/libkr.so'); lib.klr.restype = ctypes.c_double
PAR = dict(Lmin=20, eps1=0.028, eps2=0.01, delta=1e-3, rho=1e-3)
def E_eq(ratio):
    k = ratio / 29; return np.r_[k * 29, np.full(28, (1 - k) * 29 / 28)]
def E_lang(freq):
    f = np.asarray(freq, float); f = f / f.sum(); return np.array([29 * sum(f[x] * f[(x - d) % 29] for x in range(29)) for d in range(29)])
def klr(c, E, occ=False, **kw):
    p = dict(PAR); p.update(kw); c = np.ascontiguousarray(np.asarray(c) % 29, dtype=np.int8); n = len(c)
    Lmax = p.get('Lmax', n - 100); NL = Lmax - p['Lmin'] + 1
    o = np.zeros(NL) if occ else None
    E = np.ascontiguousarray(E, dtype=np.float64)
    v = lib.klr(c.ctypes.data_as(ctypes.c_void_p), n, p['Lmin'], Lmax, E.ctypes.data_as(ctypes.c_void_p),
                ctypes.c_double(p['eps1']), ctypes.c_double(p['eps2']), ctypes.c_double(p['delta']), ctypes.c_double(p['rho']),
                o.ctypes.data_as(ctypes.c_void_p) if occ else None)
    return (v, o) if occ else v
def eng(rng): return F.plaintext(F.pool('holmes'), rng)
def irrational(p, rng):
    """English -> letters of each word shuffled (anagram) -> random monoalphabetic substitution"""
    p = p.copy(); sub = list(range(29)); rng.shuffle(sub)
    for w0, L in zip(F.WSTART, F.WLEN):
        seg = list(p[w0:w0 + L]); rng.shuffle(seg); p[w0:w0 + L] = seg
    return np.array([sub[x] for x in p])
def periodic(p, rng, P, rule='adv', q=0.8):
    return gen.run(p, rng, q, gen.seqkey([rng.randrange(29) for _ in range(P)]), rule)
def page_restart(p, rng, rule='adv', q=0.8):
    return gen.run(p, rng, q, gen.seqkey([rng.randrange(29) for _ in range(5000)]), rule, restart='page')
def reuse_once(p, rng, length, rule='adv', q=0.8):
    """i.i.d. key, except one stretch of `length` key values is used again later at a random place"""
    K = [rng.randrange(29) for _ in range(20000)]
    a = rng.randrange(0, 5000); b = rng.randrange(a + length + 500, 16000 - length); K[b:b + length] = K[a:a + length]
    return gen.run(p, rng, q, gen.seqkey(K), rule), (a, b)
def null(p, rng, q=0.8): return gen.make('F1 iid', p, rng, q)
import re
def letters_runes(w):
    t = re.sub('[^A-Z]', '', w.upper().replace('K', 'C').replace('Q', 'C').replace('V', 'U').replace('Z', 'S'))
    return [F.L2I[ch] for ch in t if ch in F.L2I]
def eng_freq(digraph, files=('pp.txt', '2701.txt')):
    """English rune frequencies from the model corpora (P&P + Moby-Dick; controls use Holmes, held out)"""
    cnt = np.zeros(29)
    for f in files:
        for w in re.findall(r"[A-Za-z]+", open(F.HERE + '/corpus/' + f, errors='ignore').read())[500:]:
            for x in (F.runes_of(w) if digraph else letters_runes(w)): cnt[x] += 1
    return cnt / cnt.sum()

def run_locked(p, K, rng, rule, q=0.8):
    """collision rules where the key index advances exactly once per printed rune (key and ciphertext stay locked, no drift).
    'skipplain': the plaintext rune that would repeat the previous output is dropped and the next plaintext rune takes the same key value;
    'null': a random null rune (not equal to the previous output) is printed with that key position, and the plaintext rune retries at the next position."""
    out = []; i = 0; j = 0; prev = -1; n = len(p)
    while len(out) < n and i < n:
        x = (p[i] + K[j % len(K)]) % 29
        if x == prev and rng.random() < q:
            if rule == 'skipplain': i += 1; continue
            x = rng.choice([v for v in range(29) if v != prev]); out.append(x); prev = x; j += 1; continue
        out.append(x); prev = x; i += 1; j += 1
    while len(out) < n: out.append(rng.randrange(29))
    return np.array(out[:n])
def exact_lag(c, E, Lmin=20):
    """max over lags L of z_L = (S_L - (n-L) mu0) / (sqrt(n-L) sd0), S_L = sum_i log E[(c_i - c_{i+L})]; mu0, sd0 under uniform differences"""
    c = np.asarray(c) % 29; n = len(c); lE = np.log(np.asarray(E)); mu0 = lE.mean(); sd0 = lE.std(); best = (-1e9, 0)
    for L in range(Lmin, n - 99):
        m = n - L; z = (lE[(c[:m] - c[L:]) % 29].sum() - m * mu0) / (np.sqrt(m) * sd0)
        if z > best[0]: best = (float(z), L)
    return best
