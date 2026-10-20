# NM4 (added 13 Oct ~16:05 local after the user's "primes and totients" message, before any NM4 score):
# number-theory word orderings. Families (max over members, both directions):
#  PR  powers of each primitive root g mod prime p, 2897 <= p <= 3400 (incl. 3301), keep values <= 2896 in order g^1, g^2, ...
#  PW  power map x -> x^e mod p (RSA-style), p prime in [2897, 3400], e coprime to p-1, 3 <= e <= 199, words sorted by x^e mod p (x = 1..2896)
#  AR  arithmetic orders: stable sort of positions n = 1..2896 by phi(n), -phi(n), smallest prime factor, number of prime factors, n/phi(n), primes first
import sys, json, numpy as np
sys.path.insert(0, '/mnt/project-files/nature-math/scripts'); import nm
N = nm.N; K = 13
def primes(a, b): return [p for p in range(a, b + 1) if p > 1 and all(p % q for q in range(2, int(p ** .5) + 1))]
def factors(n):
    f = set(); d = 2
    while d * d <= n:
        while n % d == 0: f.add(d); n //= d
        d += 1
    if n > 1: f.add(n)
    return f
def primroot(p):
    fs = factors(p - 1)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fs): return g
PS = primes(N + 1, 3400)
PR = {}
for p in PS:
    g = primroot(p); pw = np.array([pow(g, k, p) for k in range(p - 1)])   # g^k, k = 0..p-2
    js = np.array([j for j in range(1, p - 1) if np.gcd(j, p - 1) == 1])
    PR[p] = (pw, js)
def pr_sigmas(p, js):
    pw, _ = PR[p]; k = np.arange(1, p)                       # exponents 1..p-1
    vals = pw[(np.outer(js, k)) % (p - 1)]                    # (nj, p-1)
    m = vals <= N; return (vals[m].reshape(len(js), N) - 1)   # sigma rows: r-th kept power -> position
def batch_score(L, S, M):
    """S: (m, N) sigma rows. returns max over rows of both directions, and argmax info"""
    Lc = nm.cap(L)
    s2 = M[Lc[S[:, :-1]], Lc[S[:, 1:]]].sum(1)
    R = np.empty_like(S); R[np.arange(len(S))[:, None], S] = np.arange(N)[None, :]
    s1 = M[Lc[R[:, :-1]], Lc[R[:, 1:]]].sum(1)
    return s2, s1
def powmod(x, e, p):
    r = np.ones_like(x); b = x % p
    while e:
        if e & 1: r = r * b % p
        b = b * b % p; e >>= 1
    return r
def arith_sigmas():
    n = np.arange(1, N + 1); phi = np.array([m for m in n]); spf = np.zeros(N + 1, int); om = np.zeros(N + 1, int)
    for i in range(2, N + 1):
        if spf[i] == 0:
            spf[i::i][spf[i::i] == 0] = i; phi[i - 1::i] = phi[i - 1::i] // i * (i - 1); om[i::i] += 1
    keys = {'phi': phi, '-phi': -phi, 'spf': spf[1:], 'omega': om[1:], 'n/phi': n / phi, 'primes_first': (om[1:] != 1) | (spf[1:] != n)}
    return {k: np.argsort(v, kind='stable') for k, v in keys.items()}
AR = arith_sigmas()
def families(L, M, chunk=400):
    out = {}
    best = (-1e9,)
    for p in PS:
        js = PR[p][1]
        for a in range(0, len(js), chunk):
            s2, s1 = batch_score(L, pr_sigmas(p, js[a:a + chunk]), M)
            for s, d in ((s2, 2), (s1, 1)):
                i = int(s.argmax())
                if s[i] > best[0]: best = (float(s[i]), p, int(js[a + i]), d)
    out['PR'] = best; best = (-1e9,); x = np.arange(1, N + 1, dtype=np.int64)
    for p in PS:
        es = [e for e in range(3, 200) if np.gcd(e, p - 1) == 1]
        S = np.array([np.argsort(powmod(x, e, p), kind='stable') for e in es])
        s2, s1 = batch_score(L, S, M)
        for s, d in ((s2, 2), (s1, 1)):
            i = int(s.argmax())
            if s[i] > best[0]: best = (float(s[i]), p, es[i], d)
    out['PW'] = best
    S = np.array(list(AR.values())); s2, s1 = batch_score(L, S, M); names = list(AR)
    out['AR'] = max([(float(s2[i]), names[i], 2) for i in range(len(names))] + [(float(s1[i]), names[i], 1) for i in range(len(names))])
    # named: 3301 primitive-root orders (smallest root) and x^e mod 3301 for e in 3, 17, 1033
    pw, js = PR[3301]; S = pr_sigmas(3301, np.array([1])); s2, s1 = batch_score(L, S, M); named = {'3301_root%d' % pw[1]: max(s2[0], s1[0])}
    for e in (3, 17, 1033):
        if np.gcd(e, 3300) == 1:
            S = np.argsort(powmod(x, e, 3301), kind='stable')[None]; s2, s1 = batch_score(L, S, M); named['x^%d mod 3301' % e] = float(max(s2[0], s1[0]))
    out['named'] = {k: float(v) for k, v in named.items()}
    return out
if __name__ == '__main__':
    import time; tr, te = nm.corpora(); M = nm.model([np.array(sum(v, [])) for v in tr.values()])
    print(len(PS), 'primes', sum(len(v[1]) for v in PR.values()), 'PR members')
    t = time.time(); print(families(nm.lp2()[::-1].copy(), M), time.time() - t)
