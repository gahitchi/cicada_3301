"""Chain probe C7: the key is the book's own operations applied to the ciphertext written so far.
k_i = sign * f(S_i) + b (mod 29), S_i = running sum of g(c_j) over the runes before i,
g in {rune index, GP prime}; f in {S, S-1, phi(S), sigma-free set below, S-th prime, pi(S), S mod 1033, S mod 3301};
S restarted at: LP2 start only / every red-opening run / every page.
Decrypt p_i = c_i - k_i ignoring the skip rule (it changes only ~2.8% of key values) and score IoC*29 of the decoded
runes (flat 1.00, LP1 English ~1.7). Controls: LP1 plaintext encrypted with each chain plus the skip rule.
Key-free in the sense that the ciphertext is known; seconds per chain."""
import csv, json, math, random, bisect, sys
B = '/mnt/project-files/'
GP = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109]
rows = [r for r in csv.DictReader(open(B+'atomic/runes.csv'))]
lp2 = [(int(r['page']), int(r['value'])) for r in rows if 15 <= int(r['page']) <= 70]
c = [v for _, v in lp2]; pages = [p for p, _ in lp2]
runs = [15,18,23,30,38,42,48,55,69]
plain1 = [int(r['plain_value']) for r in rows if int(r['page']) <= 14 and r['plain_value'] not in ('', None)]
N = 1_100_000
phi = list(range(N))
for i in range(2, N):
    if phi[i] == i:
        for j in range(i, N, i): phi[j] -= phi[j] // i
LIM = 17_000_000
sieve = bytearray([1]) * LIM; sieve[0:2] = b'\x00\x00'
for i in range(2, int(LIM**0.5)+1):
    if sieve[i]: sieve[i*i::i] = bytearray(len(range(i*i, LIM, i)))
primes = [i for i in range(LIM) if sieve[i]]
F = {
 'S': lambda S: S, 'S-1': lambda S: S-1, 'phi(S)': lambda S: phi[S],
 'p_S': lambda S: primes[S], 'p_S-1': lambda S: primes[S]-1, 'pi(S)': lambda S: bisect.bisect_right(primes, S),
 'S%1033': lambda S: S % 1033, 'S%3301': lambda S: S % 3301,
}
G = {'idx': lambda v: v, 'gp': lambda v: GP[v]}
def starts(mode, pg):
    if mode == 'book': return {0}
    if mode == 'run': return {i for i in range(len(pg)) if pg[i] in runs and (i == 0 or pg[i-1] != pg[i])}
    return {i for i in range(len(pg)) if i == 0 or pg[i-1] != pg[i]}
def keys(cs, f, g, st):
    S = 0; out = []
    for i, v in enumerate(cs):
        if i in st: S = 0
        out.append(f(S) % 29); S += g(v)
    return out
def ioc(x):
    n = len(x); cnt = [0]*29
    for v in x: cnt[v] += 1
    return 29*sum(k*(k-1) for k in cnt)/(n*(n-1))
def encrypt(plain, f, g, sgn, b, rng):
    out = []; S = 0
    for p in plain:
        k = (sgn*f(S)+b) % 29; x = (p+k) % 29; j = 1
        while out and x == out[-1] and rng.random() < 0.81:
            k = (sgn*f(S+j)+b) % 29; x = (p+k) % 29; j += 1
        out.append(x); S += g(x)
    return out
rng = random.Random(3301)
res = []; ctrl = []
print("LP1 plaintext IoC*29 = %.3f over %d runes" % (ioc(plain1), len(plain1)))
for fn, f in F.items():
    for gn, g in G.items():
        # control: LP1 plaintext under this chain with the skip rule, decoded the same way (book mode)
        cc = encrypt(plain1, f, g, 1, 0, rng)
        kk = keys(cc, f, g, {0}); ctrl.append((fn, gn, round(ioc([(a-k) % 29 for a, k in zip(cc, kk)]), 3)))
        for mode in ('book', 'run', 'page'):
            st = starts(mode, pages); kk = keys(c, f, g, st)
            for sgn in (1, -1):
                for b in range(29):
                    d = [(a - sgn*k - b) % 29 for a, k in zip(c, kk)]
                    res.append((round(ioc(d), 4), fn, gn, mode, sgn, b))
res.sort(reverse=True)
vals = [r[0] for r in res]; mu = sum(vals)/len(vals); sd = math.sqrt(sum((v-mu)**2 for v in vals)/len(vals))
# null: same decode with S built from a shuffled ciphertext copy (destroys any feedback link, keeps everything else)
cs = c[:]; rng.shuffle(cs); nul = []
for fn, f in F.items():
    for gn, g in G.items():
        kk = keys(cs, f, g, {0})
        for sgn in (1, -1):
            for b in range(29): nul.append(ioc([(a - sgn*k - b) % 29 for a, k in zip(c, kk)]))
print("controls (decoded IoC*29, should be ~1.7):", ctrl)
print("real: %d decodes, top 5:" % len(res)); [print("  ", r) for r in res[:5]]
print("real mean %.4f sd %.4f; null max %.4f over %d" % (mu, sd, max(nul), len(nul)))
json.dump({'top': res[:50], 'controls': ctrl, 'null_max': max(nul), 'n': len(res)}, open(B+'solved-template/chains/probe_feedback_chains.json', 'w'))
