"""T177: do LP2's word lengths carry a message? (PREREG_T170-T171.md, T177)"""
import numpy as np, pandas as pd, json, sys, re
import mpmath
from multiprocessing import Pool
ROOT = '/mnt/project-files/'
w = pd.read_csv(ROOT + 'atomic/words.csv').sort_values('word_gid'); u = w[(w.page_start >= 15) & (~w.solved)]
L = u.length.values.astype(np.int64); SEG = u.segment.values
ND = 20000
def digits(x):
    mpmath.mp.dps = ND + 10; s = mpmath.nstr(x, ND + 5, strip_zeros=False).replace('.', '')
    return np.array([int(c) for c in s[:ND]])
def isprime(n): return n > 1 and all(n % q for q in range(2, int(n ** .5) + 1))
PR = [p for p in range(2, 250000) if isprime(p)][:ND]
def phi(n):
    r, m, p = n, n, 2
    while p * p <= m:
        if m % p == 0:
            while m % p == 0: m //= p
            r -= r // p
        p += 1
    return r - r // m if m > 1 else r
FIB = [1, 1]
while len(FIB) < 3000: FIB.append(FIB[-1] + FIB[-2])
def concat(seq): return np.array([int(c) for c in ''.join(str(x) for x in seq)][:ND])
def recip(n):
    mpmath.mp.dps = ND + 10; return np.array([int(c) for c in mpmath.nstr(mpmath.mpf(1) / n, ND + 5, strip_zeros=False).split('.')[1][:ND]])
SEQS = {'pi': digits(mpmath.pi), 'e': digits(mpmath.e), 'phi_golden': digits((1 + mpmath.sqrt(5)) / 2), 'sqrt2': digits(mpmath.sqrt(2)),
        'primes_digits': concat(PR), 'fib_digits': concat(FIB), 'totient_digits': concat(phi(n) for n in range(1, 8000)),
        '3301n_digits': concat(3301 * n for n in range(1, 6000)), '1033n_digits': concat(1033 * n for n in range(1, 6000)),
        'recip29': recip(29), 'recip1033': recip(1033), 'recip3301': recip(3301),
        'prime_gaps': np.minimum(np.diff(PR), 15), 'primes_mod10': np.array(PR) % 10, 'fib_mod10': np.array(FIB) % 10,
        'totient_mod10': np.array([phi(n) for n in range(1, ND + 1)]) % 10}
KMAX = 16
def packed(a, k):
    a = np.asarray(a, np.int64) & 15
    if len(a) < k: return np.array([], np.int64)
    v = np.zeros(len(a) - k + 1, np.int64)
    for j in range(k): v = (v << 4) | a[j:len(a) - k + 1 + j]
    return v
GRAMS = {nm: {k: np.unique(packed(s, k)) for k in range(1, KMAX + 1)} for nm, s in SEQS.items()}
TRANS = {'raw': lambda x: x, 'minus1': lambda x: x - 1, 'mod10': lambda x: x % 10}
def lcs(a, nm):
    lo, hi = 0, KMAX
    while lo < hi:
        k = (lo + hi + 1) // 2
        if np.isin(packed(a, k), GRAMS[nm][k], assume_unique=False).any(): lo = k
        else: hi = k - 1
    return lo
def part2(x):
    out = {}
    for tn, f in TRANS.items():
        y = f(x)
        if tn == 'raw': y = np.where(y > 15, 15, y)
        for d, yy in (('fwd', y), ('rev', y[::-1])):
            for nm in SEQS: out[f'{nm}|{tn}|{d}'] = lcs(yy, nm)
    return out
# ---- part 3
GP = {'F': 0, 'U': 1, 'V': 1, 'O': 3, 'R': 4, 'C': 5, 'K': 5, 'Q': 5, 'G': 6, 'W': 7, 'H': 8, 'N': 9, 'I': 10, 'J': 10, 'P': 13, 'X': 14,
      'S': 15, 'Z': 15, 'T': 16, 'B': 17, 'E': 18, 'M': 19, 'L': 20, 'D': 23, 'A': 24, 'Y': 26}
txt = re.sub('[^A-Z]', '', open(ROOT + 'cipher-fingerprint/corpus/2701.txt', encoding='utf-8', errors='ignore').read().upper())[:600000]
R = np.array([GP[c] for c in txt]); TRI = np.ones((29, 29, 29)); np.add.at(TRI, (R[:-2], R[1:-1], R[2:]), 1); TRI = np.log(TRI / TRI.sum(2, keepdims=True))
POLY = 'ABCDEFGHIKLMNOPQRSTUVWXYZ'
MAGIC = [b'PK\x03', b'%PDF', b'GIF8', b'\x89PNG', b'\xff\xd8\xff', b'BZh', b'\x1f\x8b', b'-----BEGIN', b'7z\xbc']
def tri(r, W=40):
    r = np.asarray(r) % 29
    if len(r) < W + 2: return -9
    t = TRI[r[:-2], r[1:-1], r[2:]]; c = np.r_[0, np.cumsum(t)]
    return float(((c[W:] - c[:-W]) / W).max())
def ascii_win(by, W=16):
    best = cur = 0
    for c in by:
        cur = cur + 1 if (65 <= c <= 90 or 97 <= c <= 122 or c in (32, 44, 46)) else 0; best = max(best, cur)
    return float(best)
def part3(x):
    out = {}; bits = x % 2
    for order in ('msb', 'lsb'):
        for ph in range(8):
            b = bits[ph:]; b = b[:len(b) // 8 * 8].reshape(-1, 8)
            wts = 2 ** np.arange(7, -1, -1) if order == 'msb' else 2 ** np.arange(8)
            by = bytes((b * wts).sum(1).astype(np.uint8).tolist())
            out[f'ascii|parity|{order}|{ph}'] = ascii_win(by)
            out[f'magic|parity|{order}|{ph}'] = float(any(m in by for m in MAGIC))
    for ph in (0, 1):
        a, b = x[ph::2][:len(x[ph + 1::2])], x[ph + 1::2]
        by = bytes((((a - 1) * 14 + (b - 1)) % 256).astype(np.uint8).tolist())
        out[f'ascii|base14pair|{ph}'] = ascii_win(by)
        out[f'tri|base14pair|{ph}'] = tri((a - 1) * 14 + (b - 1))
        out[f'tri|polybius|{ph}'] = tri([GP[POLY[(i % 5) * 5 + (j % 5)]] for i, j in zip(a - 1, b - 1)])
    out['tri|rune_L'] = tri(x); out['tri|rune_Lminus1'] = tri(x - 1)
    return out
def family(x): return {'p2': part2(x), 'p3': part3(x)}
def shuf(seed):
    r = np.random.default_rng(seed); y = L.copy()
    for s in np.unique(SEG):
        i = np.where(SEG == s)[0]; y[i] = r.permutation(L[i])
    return y
def summarise(f):
    p2 = max(f['p2'].values()); a = max(v for k, v in f['p3'].items() if k.startswith('ascii'))
    m = max(v for k, v in f['p3'].items() if k.startswith('magic')); t = max(v for k, v in f['p3'].items() if k.startswith('tri'))
    return dict(p2_lcs=p2, ascii=a, magic=m, tri=t)
def _null(seed): return summarise(family(shuf(seed)))
if __name__ == '__main__':
    res = {}
    # part 1: distribution
    eng = np.array([len(x) for x in re.findall('[A-Z]+', open(ROOT + 'cipher-fingerprint/corpus/pp.txt', encoding='utf-8', errors='ignore').read().upper().replace("'", ''))])
    def dist(a): h = np.bincount(np.minimum(a, 14), minlength=15)[1:]; return h / h.sum()
    lp, en = dist(L), dist(eng)
    def g(p, q): return float(2 * len(L) * np.sum(np.where(p > 0, p * np.log(p / np.maximum(q, 1e-9)), 0)))
    res['part1'] = {'lp2': lp.round(3).tolist(), 'english': en.round(3).tolist(), 'G_vs_english': g(lp, en),
                    **{f'G_vs_uniform_d+{c}': g(lp, dist(np.arange(10) + c)) for c in (1, 2, 3)}}
    print(res['part1'], flush=True)
    # controls
    r = np.random.default_rng(5); base = shuf(77)
    c1 = base.copy(); pd_ = SEQS['pi'][5000:5040]; c1[1200:1240] = np.where(pd_ == 0, 10, pd_ + 1)
    c2 = base.copy(); bits = np.unpackbits(np.frombuffer(b'LIBER PRIMUS IS THE WAY', np.uint8)); seg = c2[800:800 + len(bits)]
    c2[800:800 + len(bits)] = np.where(seg % 2 == bits, seg, np.where(seg > 1, seg - 1, 2))
    c3 = base.copy(); sent = 'WITHINTHEDEEPWEBTHEREEXISTSAPAGETHATHASHESTOTHEEND'
    pos = [(POLY.index(ch if ch != 'J' else 'I') // 5, POLY.index(ch if ch != 'J' else 'I') % 5) for ch in sent]
    flatp = [v + 1 + 5 * r.integers(0, 2) for pr in pos for v in pr]; c3[400:400 + len(flatp)] = flatp
    with Pool(4) as pool: nulls = pool.map(_null, range(200))
    def pv(key, v): return float((1 + sum(n[key] >= v for n in nulls)) / 201)
    for nm, x in (('control_pi', c1), ('control_ascii', c2), ('control_polybius', c3), ('LP2', L)):
        f = family(x); s = summarise(f)
        best = {'p2': max(f['p2'], key=f['p2'].get), 'ascii': max((k for k in f['p3'] if k.startswith('ascii')), key=f['p3'].get),
                'tri': max((k for k in f['p3'] if k.startswith('tri')), key=f['p3'].get)}
        res[nm] = dict(summary=s, best=best, P={k: pv(k, v) for k, v in s.items()})
        print(nm, res[nm], flush=True)
    res['null_means'] = {k: float(np.mean([n[k] for n in nulls])) for k in nulls[0]}
    json.dump(res, open(ROOT + 'lp2-structure/results/t177_v3.json', 'w'), indent=1, default=float)
