"""T34 drift-proof sequence keys: pairs (i,i+L), L=2..32, with S(i+o) = S(i+L+o) mod m should share a key."""
import numpy as np, json, sys, math
from crlib import *

NMAX = 16000
def sieve(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]
P = sieve(400000)[:NMAX + 10].astype(object)
def arith():
    n = NMAX + 10; phi = list(range(n)); sig = [0]*n; dn = [0]*n; mu = [1]*n; Om = [0]*n; om = [0]*n; rad = [1]*n
    for i in range(1, n):
        for j in range(i, n, i): sig[j] += i; dn[j] += 1
    for p in sieve(n):
        p = int(p)
        for j in range(p, n, p):
            phi[j] -= phi[j] // p; om[j] += 1; rad[j] *= p; mu[j] = -mu[j]
            q = p
            while j % q == 0: Om[j] += 1; q *= p
        for j in range(p*p, n, p*p): mu[j] = 0
    return phi, sig, dn, mu, Om, om, rad
phi, sig, dn, mu, Om, om, rad = arith()
def collatz(k):
    s = 0
    while k > 1: k = k // 2 if k % 2 == 0 else 3 * k + 1; s += 1
    return s
def rec(m, init, coef, n=NMAX + 10):
    a = list(init)
    while len(a) < n: a.append(sum(c * a[-1 - t] for t, c in enumerate(coef)) % m)
    return np.array(a[:n]) % m
def powm(b, m): return np.array([pow(b, i, m) for i in range(NMAX + 10)])
def catalan(m):
    # C_n mod m via exact ints up to NMAX is slow; use the recurrence with Python big ints once and cache
    global _cat
    if '_cat' not in globals():
        c = [1]
        for i in range(NMAX + 9): c.append(c[-1] * 2 * (2 * i + 1) // (i + 2))
        _cat = c
    return np.array([x % m for x in _cat])
def partitions(m):
    global _part
    if '_part' not in globals():
        n = NMAX + 10; p = [1] + [0] * (n - 1)
        for i in range(1, n):
            s = 0; k = 1
            while True:
                g1 = k * (3 * k - 1) // 2
                if g1 > i: break
                sg = 1 if k % 2 else -1
                s += sg * p[i - g1]; g2 = k * (3 * k + 1) // 2
                if g2 <= i: s += sg * p[i - g2]
                k += 1
            p[i] = s
        _part = p
    return np.array([x % m for x in _part])
def thue(n=NMAX + 10): return np.array([bin(i).count('1') % 2 for i in range(n)])
def stern(n=NMAX + 10):
    s = [0, 1]
    for i in range(2, n): s.append(s[i // 2] if i % 2 == 0 else s[i // 2] + s[i // 2 + 1])
    return np.array(s, dtype=object)
def recaman(n=NMAX + 10):
    a = [0]; seen = {0}
    for i in range(1, n):
        x = a[-1] - i
        if x < 0 or x in seen: x = a[-1] + i
        a.append(x); seen.add(x)
    return np.array(a, dtype=object)
def golomb(n=NMAX + 10):
    a = [0, 1, 2, 2]
    while len(a) < n: a.append(1 + a[len(a) - a[a[-1]]])
    return np.array(a[:n], dtype=object)
def lucky(n=NMAX + 10):
    L = list(range(1, 400000, 2)); i = 1
    while i < len(L) and L[i] <= len(L):
        L = [x for j, x in enumerate(L) if (j + 1) % L[i]]; i += 1
    return np.array(L[:n], dtype=object)
def happy(n=NMAX + 10):
    out = []; k = 1
    def h(x):
        s = set()
        while x != 1 and x not in s: s.add(x); x = sum(int(d) ** 2 for d in str(x))
        return x == 1
    while len(out) < n:
        if h(k): out.append(k)
        k += 1
    return np.array(out, dtype=object)
GPR = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109]
N_ = np.arange(NMAX + 10, dtype=object)
PS = np.cumsum(P)
PIDX = np.searchsorted(sieve(400000), np.arange(NMAX + 10), side='right')  # pi(n)
TW = [int(p) for p in sieve(400000) if (p + 2) in set(sieve(400002).tolist())][:NMAX + 10] if False else None
VAL = {  # exact-integer sequences, taken mod m
    'n': N_, 'prime': P, 'prime-1': P - 1, 'prime+1': P + 1, 'prime^2': P * P, 'gap': np.diff(P),
    'phi': np.array(phi, dtype=object), 'sigma': np.array(sig, dtype=object), 'd(n)': np.array(dn, dtype=object),
    'mu': np.array(mu, dtype=object), 'Omega': np.array(Om, dtype=object), 'omega': np.array(om, dtype=object),
    'rad': np.array(rad, dtype=object), 'pi(n)': PIDX.astype(object), 'square': N_ * N_, 'cube': N_ ** 3,
    'triangular': N_ * (N_ + 1) // 2, 'collatz': np.array([collatz(k) for k in range(NMAX + 10)], dtype=object),
    'digitsum_n': np.array([sum(map(int, str(k))) for k in range(NMAX + 10)], dtype=object),
    'digitsum_p': np.array([sum(map(int, str(int(p)))) for p in P], dtype=object),
    'n*p_n': N_ * P[:NMAX + 10], 'sum_primes': PS, 'thue_morse': thue().astype(object), 'stern': stern(),
    'recaman': recaman(), 'golomb': golomb(), 'lucky': lucky(), 'happy': happy(),
    '3301n': N_ * 3301, 'phi(p_n)*p_n': (P - 1) * P, 'gp_prime(n mod 29)': np.array([GPR[k % 29] for k in range(NMAX + 10)], dtype=object) * (N_ // 29 + 1),
    'semiprime_count': np.cumsum([1 if Om[k] == 2 else 0 for k in range(NMAX + 10)]).astype(object),
}
MODS = {  # sequences computed directly mod m
    'fibonacci': lambda m: rec(m, [0, 1], [1, 1]), 'lucas': lambda m: rec(m, [2, 1], [1, 1]),
    'pell': lambda m: rec(m, [0, 1], [2, 1]), 'tribonacci': lambda m: rec(m, [0, 0, 1], [1, 1, 1]),
    'padovan': lambda m: rec(m, [1, 1, 1], [0, 1, 1]), '2^n': lambda m: powm(2, m), '3^n': lambda m: powm(3, m),
    'catalan': catalan, 'partitions': partitions,
}
MLIST = list(range(2, 61)) + [87, 153, 3301]

def seqmod(name, m):
    if name in VAL: return np.array([int(v) % m for v in VAL[name][:NMAX + 10]], dtype=np.int64)
    return np.asarray(MODS[name](m), dtype=np.int64)

LAGS = range(2, 33)

W = 200; OMAX = 2100; KMAX = 16
def prep(c):
    N = len(c); pre = {}
    for L in LAGS:
        I = (c[L:] == c[:-L]); pre[L] = (np.nonzero(I)[0], I.mean(), len(I))
    return pre
def scan_drift(c, pre, R):
    """Excess coincidences X[w, o] per 200-rune window w and absolute key offset o, then the best
    non-decreasing offset path (increments 0..KMAX per window) = drift-following statistic."""
    N = len(c); nw = N // W; X = np.zeros((nw, OMAX + 1)); Ex = np.zeros((nw, OMAX + 1)); oo = np.arange(OMAX + 1)
    for L in LAGS:
        idx, pL, n = pre[L]
        eq = (R[L:] == R[:-L]).astype(np.int8)
        g = eq[idx[:, None] + oo[None, :]]            # hits per coincidence position and offset
        w = np.minimum(idx // W, nw - 1)
        np.add.at(X, w, g)
        cs = np.concatenate([[0], np.cumsum(eq, dtype=np.int64)])
        for k in range(nw):
            a = k * W; b = min((k + 1) * W, n) if k < nw - 1 else n
            Ex[k] += pL * (cs[oo + b] - cs[oo + a])
    D = X - Ex; V = np.maximum(Ex, 1)
    # DP over paths maximising sum of excess; score = sum D / sqrt(sum E) along path (approx with per-window sums)
    S = D[0].copy(); SV = V[0].copy()
    for k in range(1, nw):
        # best predecessor within o-KMAX..o, by current excess (greedy on D)
        best = S.copy(); bv = SV.copy()
        for t in range(1, KMAX + 1):
            sh = np.full_like(S, -1e18); sh[t:] = S[:-t]; shv = np.ones_like(SV); shv[t:] = SV[:-t]
            upd = sh > best; best = np.where(upd, sh, best); bv = np.where(upd, shv, bv)
        S = best + D[k]; SV = bv + V[k]
    z = S / np.sqrt(SV)
    return z[:OMAX + 1]
def run(c, page, names=None, mods=MLIST):
    pre = prep(c); best = []
    for nm in names or list(VAL) + list(MODS):
        for m in mods:
            R = seqmod(nm, m); z = scan_drift(c, pre, R)
            o = int(np.argmax(z)); best.append((float(z[o]), nm, m, o))
    best.sort(reverse=True); return best

if __name__ == '__main__':
    mode = sys.argv[1]; c, page, word = load_lp2(); out = {}
    if mode == 'controls':
        ew = english_words(14000, start=90000); rng = np.random.default_rng(11)
        for nm, m in (('prime', 29), ('phi', 29), ('fibonacci', 29), ('sigma', 37)):
            f = rng.integers(29, size=m); R = seqmod(nm, m)
            x, _ = encrypt(ew, lambda j: f[R[j + 17]], f_literal=False); x = x[:12956]
            pre = prep(x); z = scan_drift(x, pre, R)
            zn = scan_drift(null_stream(12956, seed=5), prep(null_stream(12956, seed=5)), R)
            out[f'{nm}_mod{m}_drift'] = {'z_max': float(z.max()), 'argmax_end_offset': int(z.argmax()), 'null_same_cell_max': float(zn.max())}
            print(nm, out[f'{nm}_mod{m}_drift'], flush=True)
    else:
        streams = {'real': c} if mode == 'real' else {f'null{s}': null_stream(len(c), seed=300 + s) for s in range(5)}
        for k, x in streams.items():
            b = run(x, page); out[k] = {'max': b[0], 'top10': b[:10], 'cells': len(b)}
            print(k, b[:3], flush=True)
    json.dump(out, open(f'../results/t34_{mode}.json', 'w'), indent=1, default=float)
