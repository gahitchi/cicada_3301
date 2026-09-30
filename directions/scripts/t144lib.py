"""T144 shared pieces: quote positions, candidate key streams, 13-gram codes, skip-rule encryption/decoding for running streams."""
import sys, os, re, glob, csv, json, functools
import numpy as np
sys.path.insert(0, '/mnt/project-files/book-seeded-prng/scripts')
_cwd = os.getcwd(); os.chdir('/mnt/project-files/book-seeded-prng/scripts')
import bsplib as B
os.chdir(_cwd)
F = B.F
PF = '/mnt/project-files'
SP = '/tmp/claude-0/-home-claude/f8801f13-53a6-5088-8d76-3e7c5d2a4c3c/scratchpad'
CACHE = PF + '/directions/t144/streams'
Q55, Q68 = 9811, 12522
REAL = B.REAL.astype(np.int64)
P29 = np.array([29 ** j for j in range(13)], dtype=np.uint64)

def d_of(ct):
    return (np.asarray(ct[Q55:Q55 + 21], dtype=np.int64) - np.asarray(ct[Q68:Q68 + 21], dtype=np.int64)) % 29

def codes(S, n=13):
    """13-gram codes G[o] = sum_j S[o+j] 29^j (uint64; 29^13 < 2^64)."""
    S = np.asarray(S, dtype=np.uint64); L = len(S) - n + 1
    if L <= 0: return np.zeros(0, dtype=np.uint64)
    G = np.zeros(L, dtype=np.uint64)
    for j in reversed(range(n)): G = G * np.uint64(29) + S[j:j + L]
    return G

# ---------------- streams ----------------
def _words(text):
    return re.findall(r'[A-Za-z]+', re.sub(r"[’'`]", '', text))
def _letter(ws):
    t = re.sub('[^A-Z]', '', ''.join(ws).upper().replace('K', 'C').replace('Q', 'C').replace('V', 'U').replace('Z', 'S'))
    return np.array([F.L2I[ch] for ch in t if ch in F.L2I], dtype=np.int8)
def _book(ws):
    out = []
    for w in ws: out += F.runes_of(w)
    return np.array(out, dtype=np.int8)
def strip_pgp(s):
    s = re.sub(r'-----BEGIN PGP SIGNATURE-----.*?-----END PGP SIGNATURE-----', ' ', s, flags=re.S)
    return re.sub(r'^(Hash|Version|Comment):.*$', ' ', s, flags=re.M)
def text_sources():
    src = []
    for f in sorted(glob.glob(PF + '/directions/sources/*.txt')):
        if 'thomas' in f and 'clean' in f: continue
        src.append(('src_' + os.path.basename(f)[:-4], open(f, errors='ignore').read()))
    for f in ('pp.txt', '2701.txt', '1661.txt'): src.append(('fp_' + f[:-4], open(PF + '/cipher-fingerprint/corpus/' + f, errors='ignore').read()))
    for f in sorted(glob.glob(SP + '/nltk/gutenberg/*.txt')): src.append(('nltk_' + os.path.basename(f)[:-4], open(f, errors='ignore').read()))
    src.append(('nltk_brown', ' '.join(re.sub(r'/\S+', '', open(f, errors='ignore').read()) for f in sorted(glob.glob(SP + '/nltk/brown/c[a-r]*')))))
    cic = ' '.join(strip_pgp(open(f, errors='ignore').read()) for f in sorted(glob.glob(PF + '/external/primary/signed-messages/messages/*.asc'))
                   if 'interconnectedness' not in f)
    src.append(('cicada_signed_messages', cic))
    return src
def _primes(n):
    s = np.ones(n, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]
def number_streams():
    import gmpy2
    N = 3_000_000; out = {}
    pr = _primes(50_000_000)
    out['primes'] = pr % 29; out['primes_minus_1'] = (pr - 1) % 29; out['prime_gaps'] = np.diff(pr) % 29
    phi = np.arange(N, dtype=np.int64)
    for p in _primes(N): phi[p::p] -= phi[p::p] // p
    out['totient_n'] = phi[1:] % 29
    sig = np.zeros(N, dtype=np.int64); dn = np.zeros(N, dtype=np.int64)
    for k in range(1, N): sig[k::k] += k; dn[k::k] += 1
    out['sigma_n'] = sig[1:] % 29; out['divisors_n'] = dn[1:] % 29
    n = np.arange(1, N, dtype=np.int64)
    out['squares'] = (n * n) % 29; out['cubes'] = (n * n % 29 * n) % 29; out['triangular'] = (n * (n + 1) // 2) % 29
    fib = [0, 1]; luc = [2, 1]
    for _ in range(20000): fib.append((fib[-1] + fib[-2]) % 29); luc.append((luc[-1] + luc[-2]) % 29)
    out['fibonacci'] = np.array(fib); out['lucas'] = np.array(luc)
    D = 60000; gmpy2.get_context().precision = int(D * 4.86) + 128
    for name, x in (('pi', gmpy2.const_pi()), ('e', gmpy2.exp(1)), ('phi', (1 + gmpy2.sqrt(5)) / 2), ('sqrt2', gmpy2.sqrt(2))):
        m = gmpy2.mpz(gmpy2.floor((x - gmpy2.floor(x)) * gmpy2.mpz(29) ** D))
        s = gmpy2.digits(m, 29).rjust(D, '0')
        out['base29_' + name] = np.array([int(ch, 29) for ch in s])
    pis = gmpy2.digits(gmpy2.mpz(gmpy2.floor(gmpy2.const_pi() * gmpy2.mpz(10) ** 100000)))
    out['pi_decimal'] = np.array([int(ch) for ch in pis])
    return {k: np.asarray(v, dtype=np.int8) for k, v in out.items()}
def oeis_stream():
    vals = []
    for line in open(PF + '/external/community/cadrypt/mod29_oeis_sequences.txt'):
        parts = line.split(None, 1)
        if len(parts) == 2: vals.extend(int(x) % 29 for x in parts[1].strip().split(',') if x.strip().lstrip('-').isdigit())
    return np.array(vals, dtype=np.int8)
def lp_streams():
    R = [r for r in csv.DictReader(open(PF + '/atomic/runes.csv')) if r['kind'] == 'rune']
    out = {'lp2_unsolved_ct': REAL.astype(np.int8)}
    out['lp_all_ct'] = np.array([int(r['value']) for r in R], dtype=np.int8)
    out['lp_solved_plain'] = np.array([int(r['plain_value']) for r in R if r['solved'] == 'True' and r['plain_value'] != ''], dtype=np.int8)
    return out
def all_streams(refresh=False):
    os.makedirs(CACHE, exist_ok=True); fn = CACHE + '/streams.npz'
    if os.path.exists(fn) and not refresh:
        z = np.load(fn); return {k: z[k] for k in z.files}
    S = {}
    for name, text in text_sources():
        ws = _words(text)
        S[name + '|letter'] = _letter(ws); S[name + '|book'] = _book(ws)
    S.update(number_streams()); S['oeis_concat'] = oeis_stream(); S.update(lp_streams())
    for k in list(S):
        if k.split('|')[0].startswith(('src_', 'fp_', 'nltk_', 'cicada_')) or k == 'lp_solved_plain': S[k + '|rev'] = S[k][::-1].copy()
    np.savez_compressed(fn, **S)
    return S

# ---------------- skip-rule cipher on a running stream ----------------
def kval(mode, c, p):
    return (c - p) % 29 if mode == 0 else ((p - c) % 29 if mode == 1 else (c + p) % 29)
def cval(mode, p, k):
    return (p + k) % 29 if mode == 0 else ((p - k) % 29 if mode == 1 else (k - p) % 29)
def encrypt_stream(S, pos, pl, mode, prev, rng, q=0.8):
    c = []
    for p in pl:
        while True:
            x = cval(mode, int(p), int(S[pos])); pos += 1
            if x == prev and rng.random() < q: continue
            break
        c.append(x); prev = x
    return np.array(c, dtype=np.int64), pos
def decode_stream(S, pos, ct, at, n, mode):
    """greedy decoder: a discard is assumed when the skipped key value would have produced the previous rune and the next one fits."""
    out = []; prev = int(ct[at - 1])
    for i in range(at, at + n):
        c = int(ct[i])
        if pos + 1 < len(S) and c != prev:
            p_skip = (prev - S[pos]) % 29 if mode == 0 else ((prev + S[pos]) % 29 if mode == 1 else (S[pos] - prev) % 29)
            if cval(mode, p_skip, int(S[pos])) == prev and cval(mode, p_skip, int(S[pos + 1])) == c:
                out.append(p_skip); pos += 2; prev = c; continue
        k = int(S[pos]); out.append(((c - k) % 29) if mode == 0 else (((c + k) % 29) if mode == 1 else ((k - c) % 29))); pos += 1; prev = c
    return np.array(out, dtype=np.int64)
def lat(v): return B.lat([int(x) for x in v])
