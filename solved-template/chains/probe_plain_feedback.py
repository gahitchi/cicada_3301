"""Chain probe C8: the key is the book's own operations applied to the plaintext written so far.
k_i = sign*f(S_i) + b, S_i = running sum of g(p_j) (rune index or GP prime) since the last restart.
A redraw (skip rule) breaks a plain decode from that point on, so only the head of each unit is used:
the first H runes after every page start (restart per page) or every red-opening run start (restart per run).
Mean distance to the first redraw is ~36 runes, so heads of 30 are mostly clean.
Score: IoC*29 of the pooled decoded heads. Controls: LP1 plaintext cut into units, encrypted with the chain and
the skip rule, decoded the same way."""
import csv, json, math, random, bisect
B = '/mnt/project-files/'
GP = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109]
rows = list(csv.DictReader(open(B+'atomic/runes.csv')))
lp2 = [(int(r['page']), int(r['value'])) for r in rows if 15 <= int(r['page']) <= 70]
plain1 = [int(r['plain_value']) for r in rows if int(r['page']) <= 14 and r['plain_value'] not in ('', None)]
runs = [15,18,23,30,38,42,48,55,69]
N = 20000
phi = list(range(N))
for i in range(2, N):
    if phi[i] == i:
        for j in range(i, N, i): phi[j] -= phi[j] // i
LIM = 400000; sv = bytearray([1])*LIM; sv[0:2] = b'\x00\x00'
for i in range(2, int(LIM**0.5)+1):
    if sv[i]: sv[i*i::i] = bytearray(len(range(i*i, LIM, i)))
primes = [i for i in range(LIM) if sv[i]]
F = {'S': lambda S: S, 'S-1': lambda S: S-1, 'phi(S)': lambda S: phi[S], 'p_S': lambda S: primes[S],
     'p_S-1': lambda S: primes[S]-1, 'pi(S)': lambda S: bisect.bisect_right(primes, S),
     'S%1033': lambda S: S % 1033, 'S%3301': lambda S: S % 3301}
G = {'idx': lambda v: v, 'gp': lambda v: GP[v]}
def heads(mode, H):
    out = []; cur = None
    for i, (p, v) in enumerate(lp2):
        new = (i == 0 or lp2[i-1][0] != p) and (mode == 'page' or p in runs)
        if new: cur = []; out.append(cur)
        if cur is not None and len(cur) < H: cur.append(v)
    return out
def ioc(x):
    n = len(x); cnt = [0]*29
    for v in x: cnt[v] += 1
    return 29*sum(k*(k-1) for k in cnt)/(n*(n-1))
def dec(unit, f, g, sgn, b):
    S = 0; out = []
    for cv in unit:
        p = (cv - sgn*f(S) - b) % 29; out.append(p); S += g(p)
    return out
def enc(unit, f, g, sgn, b, rng):
    S = 0; out = []
    for p in unit:
        x = (p + sgn*f(S) + b) % 29; j = 1
        while out and x == out[-1] and rng.random() < 0.81:
            x = (p + sgn*f(S+j) + b) % 29; j += 1
        out.append(x); S += g(p)
    return out
rng = random.Random(1033); res = []; ctrl = []
for mode, H in (('page', 30), ('run', 60)):
    U = heads(mode, H)
    for fn, f in F.items():
        for gn, g in G.items():
            # control: same number and size of units cut from LP1 plaintext
            cu = [plain1[k*len(plain1)//len(U):][:len(u)] for k, u in enumerate(U)]
            ce = [enc(u, f, g, 1, 5, rng) for u in cu]
            ctrl.append((mode, fn, gn, round(ioc(sum((dec(u, f, g, 1, 5) for u in ce), [])), 3)))
            for sgn in (1, -1):
                for b in range(29):
                    d = sum((dec(u, f, g, sgn, b) for u in U), [])
                    res.append((round(ioc(d), 4), mode, fn, gn, sgn, b, len(d)))
res.sort(reverse=True)
# null: same decodes on shuffled-within-unit ciphertext heads
nul = []
for mode, H in (('page', 30), ('run', 60)):
    U = [rng.sample(u, len(u)) for u in heads(mode, H)]
    for fn, f in F.items():
        for gn, g in G.items():
            for sgn in (1, -1):
                for b in range(29): nul.append((ioc(sum((dec(u, f, g, sgn, b) for u in U), [])), mode))
for mode in ('page', 'run'):
    r = [x for x in res if x[1] == mode]; nm = max(v for v, m in nul if m == mode)
    print(mode, "decodes", len(r), "pooled runes", r[0][6], "best", r[:3], "null max %.4f" % nm)
print("controls min %.3f max %.3f" % (min(x[3] for x in ctrl), max(x[3] for x in ctrl)))
json.dump({'top': res[:40], 'controls': ctrl}, open(B+'solved-template/chains/probe_plain_feedback.json', 'w'))
