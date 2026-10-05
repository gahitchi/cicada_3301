# T280: linked shuffle (prereg tests/T280/prereg.md). Each word's successor sits far away at a rule-set place.
import sys, json, numpy as np, importlib.util as u
s = u.spec_from_file_location('t255', '/mnt/project-files/lab-architecture/tests/T255/test.py'); T = u.module_from_spec(s); s.loader.exec_module(T)
K = 13; N = 2896; OUT = '/mnt/project-files/lab-architecture/tests/T280/'
C = T.corpora(); allc = np.ones(K); J = np.ones((K, K))
for S in C.values():
    for snt in S: x = np.minimum(np.array(snt), 12); np.add.at(J, (x[:-1], x[1:]), 1)
J /= J.sum(); PMI = np.log(J / np.outer(J.sum(1), J.sum(0)))
def primes(n):
    s = np.ones(n, bool); s[:2] = 0
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i * i::i] = 0
    return np.flatnonzero(s)
P = primes(200000); FIB = [1, 1]
while len(FIB) < N + 5: FIB.append((FIB[-1] + FIB[-2]) % (10 ** 12))
import math
# ---- rules ----
A = {}  # name -> function len -> offset
for k in range(1, 61): A[f'len*{k}'] = lambda l, k=k: k * l
for k in range(1, 61): A[f'len+{k}'] = lambda l, k=k: l + k
for k in range(1, 11): A[f'prime(len)*{k}'] = lambda l, k=k: P[l - 1] * k
for k in range(1, 11): A[f'fib(len)*{k}'] = lambda l, k=k: FIB[l] * k
A['len^2'] = lambda l: l * l; A['len^3'] = lambda l: l ** 3; A['tri(len)'] = lambda l: l * (l + 1) // 2
A['2^len'] = lambda l: 2 ** l; A['len!'] = lambda l: math.factorial(l)
t = np.arange(1, N + 1)
B = {'t': t, 'tri(t)': t * (t + 1) // 2, 't^2': t * t, 'prime_t': P[:N], 'primegap_t': np.diff(P[:N + 1]),
     'fib(t)': np.array([FIB[i] % N for i in range(1, N + 1)]), '2^t': np.array([pow(2, int(i), N) for i in t])}
def offs_A(Lr, f): return np.array([f(int(l)) % N for l in range(0, 40)])[Lr]
def probe_pos(G, sd):
    """Content-free placement of word t at slot sd*G[t] (start 0), collisions to the next free slot; exact and shift-invariant."""
    free = np.ones(N, bool); out = np.zeros(N, int)
    nxt = list(range(N))
    def find(x):
        r = x
        while nxt[r] != r: r = nxt[r]
        while nxt[x] != r: nxt[x], x = r, nxt[x]
        return r
    for t_ in range(N):
        x = find(int(sd * G[t_]) % N); out[t_] = x; nxt[x] = (x + 1) % N
    return out
def score_all(Lr):
    """Lr: true lengths (for rule offsets); X clipped for PMI. Returns dict rule -> score."""
    X = np.minimum(Lr, 12); idx = np.arange(N); out = {}
    for name, f in A.items():
        d = offs_A(Lr, f)
        for sd in (1, -1): out[f'A:{name}:{sd:+d}'] = float(PMI[X, X[(idx + sd * d) % N]].mean())
    starts = np.r_[0, np.cumsum(Lr)[:-1]]; tot = int(Lr.sum()); w_of = np.repeat(idx, Lr)
    for k in range(1, 61):
        for sd in (1, -1): out[f'R:runes=len*{k}:{sd:+d}'] = float(PMI[X, X[w_of[(starts + sd * k * Lr) % tot]]].mean())
    for name, g in B.items():
        for sd in (1, -1):
            G = probe_pos(np.r_[0, np.cumsum(g % N)][:N] % N, sd); acc = np.zeros(N)
            for tt in range(N - 1):
                a = (idx + G[tt]) % N; b = (idx + G[tt + 1]) % N; acc += PMI[X[a], X[b]]
            out[f'B:{name}:{sd:+d}'] = float(acc.max() / (N - 1))
    for sd in (1, -1):  # running sum of rune lengths visited
        p = idx.copy(); c = np.zeros(N, int); acc = np.zeros(N)
        for tt in range(N - 1):
            c = c + Lr[p]; q = (p + sd * c) % N; acc += PMI[X[p], X[q]]; p = q
        out[f'B:runsum:{sd:+d}'] = float(acc.max() / (N - 1))
    return out
# ---- planting (collisions -> next free slot) ----
def place(seq_pos_fn, Lc, rng):
    nxt = np.arange(N + 1); nxt[N] = 0
    def find(x):
        r = x
        while nxt[r] != r: r = nxt[r]
        while nxt[x] != r: nxt[x], x = r, nxt[x]
        return r
    occ = np.full(N, -1); pos = np.zeros(N, int)
    for t_, intended in seq_pos_fn(Lc, rng, pos):
        x = find(intended % N)
        if x == N: x = find(0)
        occ[x] = t_; pos[t_] = x; nxt[x] = x + 1 if x + 1 <= N else 0
        if x + 1 == N: nxt[x] = N
    return Lc[occ]
def gen_A(f, sd):
    def g(Lc, rng, pos):
        p = int(rng.integers(N)); yield 0, p
        for t_ in range(1, N): p = pos[t_ - 1] + sd * (f(int(Lc[t_ - 1])) % N); yield t_, p
    return g
def gen_B(gs, sd):
    def g(Lc, rng, pos):
        G = np.r_[0, np.cumsum(gs % N)] % N; s0 = int(rng.integers(N))
        for t_ in range(N): yield t_, s0 + sd * int(G[t_])
    return g
def gen_runsum(sd):
    def g(Lc, rng, pos):
        p = int(rng.integers(N)); c = 0; yield 0, p
        for t_ in range(1, N): c += int(Lc[t_ - 1]); p = p + sd * c; yield t_, p
    return g
if __name__ == '__main__':
    mode = sys.argv[1]; rng = np.random.default_rng(int(sys.argv[2]))
    L, cl = T.lp2()
    if mode == 'lp2':
        json.dump(score_all(L), open(OUT + 'lp2.json', 'w'))
    elif mode == 'null':
        n = int(sys.argv[3]); res = [score_all(rng.permutation(L)) for _ in range(n)]
        json.dump(res, open(OUT + f'null_{sys.argv[2]}.json', 'w'))
    elif mode == 'plant':
        names = sorted(C); plants = [('A:len*1', gen_A(A['len*1'], 1), 'A:len*1:+1'), ('A:len*7', gen_A(A['len*7'], -1), 'A:len*7:-1'),
            ('A:len+13', gen_A(A['len+13'], 1), 'A:len+13:+1'), ('A:prime(len)*3', gen_A(A['prime(len)*3'], 1), 'A:prime(len)*3:+1'),
            ('A:fib(len)*1', gen_A(A['fib(len)*1'], -1), 'A:fib(len)*1:-1'), ('A:len^2', gen_A(A['len^2'], 1), 'A:len^2:+1'),
            ('B:tri', gen_B(B['tri(t)'], 1), 'B:tri(t):+1'), ('B:prime_t', gen_B(B['prime_t'], -1), 'B:prime_t:-1'),
            ('B:primegap', gen_B(B['primegap_t'], 1), 'B:primegap_t:+1'), ('B:t^2', gen_B(B['t^2'], 1), 'B:t^2:+1'),
            ('B:runsum', gen_runsum(1), 'B:runsum:+1')]
        res = []
        for i, (nm, g, rule) in enumerate(plants):
            for rep in range(2):
                Lc, _ = T.chunk(C[names[(i * 2 + rep) % len(names)]], rng); Lc = np.clip(Lc, 1, 39)
                sc = score_all(place(g, Lc, rng)); res.append(dict(plant=nm, rule=rule, scores=sc))
                print(nm, rep, sc[rule], flush=True)
        json.dump(res, open(OUT + 'plants.json', 'w'))
