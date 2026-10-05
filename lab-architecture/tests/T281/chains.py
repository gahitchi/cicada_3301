# T281: two-step shuffle chains on the real LP2 (prereg tests/T281/prereg.md)
import sys, csv, json, math, numpy as np, importlib.util as u
def load(name, path):
    s = u.spec_from_file_location(name, path); m = u.module_from_spec(s); s.loader.exec_module(m); return m
NM = load('nm', '/mnt/project-files/nature-math/scripts/nm.py')
LK = load('lk', '/mnt/project-files/lab-architecture/tests/T280/linked.py')
T = LK.T; N = 2896; OUT = '/mnt/project-files/lab-architecture/tests/T281/'
tr, te = NM.corpora(); RC = {**tr, **te}; M = NM.model([s for S in RC.values() for s in S])   # rune-length English PMI
# ---- LP2 data and units ----
rows = [r for r in csv.DictReader(open('/mnt/project-files/atomic/words.csv')) if int(r['page_start']) >= 15 and r['solved'] == 'False']
rows.sort(key=lambda r: int(r['word_gid'])); LP = np.array([int(r['length']) for r in rows]); pg = np.array([int(r['page_start']) for r in rows])
run = np.searchsorted([15, 18, 23, 30, 38, 42, 48, 55, 69], pg, side='right') - 1
_, cl = T.lp2()
def sizes_of(lab): return np.bincount(lab).tolist()
UNITS = {'book': [N], 'sections': sizes_of(run), 'sentences': sizes_of(cl)}
assert all(sum(v) == N for v in UNITS.values())
# ---- orderings ----
def isprime(p): return p > 1 and all(p % q for q in range(2, int(p ** .5) + 1))
def nextprime(n):
    while not isprime(n): n += 1
    return n
def proot(p):
    f = [q for q in range(2, p) if (p - 1) % q == 0 and isprime(q)]
    return next(g for g in range(2, p) if all(pow(g, (p - 1) // q, p) != 1 for q in f))
def phi(n):
    r = n; m = n; q = 2
    while q * q <= m:
        if m % q == 0:
            while m % q == 0: m //= q
            r -= r // q
        q += 1
    return r - r // m if m > 1 else r
PH = np.array([phi(i) for i in range(1, N + 2)])
ALPHA = {'golden': (5 ** .5 - 1) / 2, 'ga': 1 / ((1 + 5 ** .5) / 2) ** 2, 'sqrt2': 2 ** .5 - 1, 'sqrt3': 3 ** .5 - 1, 'e': math.e - 2, 'pi': math.pi - 3, 'ln2': math.log(2)}
STR = [p for p in range(2, 62) if isprime(p)] + [1033, 3301]
def fam(name, n):
    i = np.arange(n)
    if n <= 1 or name == 'id': return i
    k, _, a = name.partition(':')
    if k == 'rev': return i[::-1].copy()
    if k == 'alpha': return np.argsort((i * ALPHA[a]) % 1.0, kind='stable')
    if k == 'stride': return np.argsort((i * int(a)) % n, kind='stable')
    if k == 'vdc': return np.argsort(NM.radinv(i, int(a)), kind='stable')
    if k == 'proot':
        p = nextprime(n + 1) if a == 'next' else 3301
        if p - 1 < n: return i
        g = proot(p); v = np.array([pow(g, kk, p) for kk in range(p - 1)]) - 1; return v[v < n]
    if k == 'xe':
        e = int(a); p = nextprime(n + 1)
        while math.gcd(e, p - 1) != 1: p = nextprime(p + 1)
        return np.argsort(np.array([pow(int(x) + 1, e, p) for x in i]), kind='stable')
    if k == 'phi': return np.argsort(PH[:n], kind='stable')
    raise ValueError(name)
FNAMES = ['id', 'rev'] + [f'alpha:{a}' for a in ALPHA] + [f'stride:{s}' for s in STR] + [f'vdc:{b}' for b in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]] + \
         ['proot:next', 'proot:3301'] + [f'xe:{e}' for e in [3, 5, 7, 11, 13, 17]] + ['phi']
def inv(p): q = np.empty_like(p); q[p] = np.arange(len(p)); return q
_cache = {}
def blockperm(name, sizes, d):
    key = (name, tuple(sizes), d)
    if key not in _cache:
        out = []; s0 = 0
        for n in sizes:
            p = fam(name, n); p = p if d == 0 else inv(p); out.append(s0 + p); s0 += n
        _cache[key] = np.concatenate(out)
    return _cache[key]
INNER = [(f, d) for f in FNAMES for d in (0, 1) if not (d == 1 and f in ('id', 'rev'))]
def outer_list():
    O = []; names = []
    for f, d in INNER: O.append(blockperm(f, [N], d)); names.append(f'{f}/{d}')
    for s in range(2, N):
        if math.gcd(s, N) == 1: O.append((np.arange(N) * s) % N); names.append(f'allstride:{s}')
    for W in range(2, 61):
        p = np.argsort(np.arange(N) % W, kind='stable'); O.append(p); names.append(f'col:{W}/0'); O.append(inv(p)); names.append(f'col:{W}/1')
    return np.array(O, dtype=np.int64), names
OM, ONAMES = outer_list()
def sentperm(sizes, sp):
    """word perm that puts sentences in order sp (undo of a sentence reorder)."""
    ed = np.r_[0, np.cumsum(sizes)]; return np.concatenate([np.arange(ed[j], ed[j + 1]) for j in sp]), [sizes[j] for j in sp]
def meanpmi(S): return M[S[..., :-1], S[..., 1:]].mean(-1)
def search(L):
    """L: printed rune lengths. Returns per-type best score, best chain, and top list."""
    X = NM.cap(L); res = {}
    for typ in ('TA', 'TB'):
        for un, sz in UNITS.items():
            if typ == 'TB' and un == 'book': continue
            for f, d in INNER:
                I = blockperm(f, sz, d)
                Q = OM[:, I] if typ == 'TA' else I[OM]
                sc = meanpmi(X[Q]); j = int(sc.argmax())
                res[f'{typ}|{un}|{f}/{d}|{ONAMES[j]}'] = float(sc[j])
    sz = UNITS['sentences']
    for f, d in INNER:
        sp = blockperm(f, [len(sz)], d); P1, sz2 = sentperm(sz, sp)
        Q = np.array([P1[blockperm(g, sz2, e)] for g, e in INNER])
        sc = meanpmi(X[Q]); j = int(sc.argmax()); res[f'TC|{f}/{d}|{INNER[j][0]}/{INNER[j][1]}'] = float(sc[j])
    return res
def search_TE(Lr, mu, sd):
    """Lr: true lengths for link offsets (letters/runes); z per rule from T280 null."""
    S = Lr[OM]; X = np.minimum(S, 12); idx = np.arange(N); best = {}
    for name, f in LK.A.items():
        D = LK.offs_A(np.minimum(S, 39), f)
        for sdir in (1, -1):
            r = f'A:{name}:{sdir:+d}'; v = LK.PMI[X, np.take_along_axis(X, (idx + sdir * D) % N, 1)].mean(1)
            z = (v - mu[r]) / sd[r]; j = int(z.argmax()); best[f'TE|{r}|{ONAMES[j]}'] = float(z[j])
    return best
def summarize(res):
    out = {}
    for typ in ('TA', 'TB', 'TC', 'TE'):
        ks = [k for k in res if k.startswith(typ)]
        if ks: k = max(ks, key=res.get); out[typ] = (res[k], k)
    return out
def t280_null():
    import glob
    null = sum((json.load(open(f)) for f in sorted(glob.glob('/mnt/project-files/lab-architecture/tests/T280/null_*.json'))), [])
    ks = [k for k in null[0] if k.startswith('A:')]; A = np.array([[r[k] for k in ks] for r in null])
    return dict(zip(ks, A.mean(0))), dict(zip(ks, A.std(0, ddof=1)))
if __name__ == '__main__':
    mode = sys.argv[1]; seed = int(sys.argv[2]); rng = np.random.default_rng(seed); mu, sd = t280_null()
    if mode == 'lp2':
        r = search(LP); r.update(search_TE(LP, mu, sd)); json.dump(dict(summary=summarize(r), all=r), open(OUT + 'lp2.json', 'w'))
    elif mode == 'null':
        n = int(sys.argv[3]); out = []
        for _ in range(n):
            x = rng.permutation(LP); r = search(x); r.update(search_TE(x, mu, sd)); out.append(summarize(r)); print(len(out), flush=True); json.dump(out, open(OUT + f'null_{seed}.json', 'w'))
        json.dump(out, open(OUT + f'null_{seed}.json', 'w'))
# ---- planted two-step controls: X[Q] = P so the decoder's chain restores the plaintext exactly ----
def oidx(name): return ONAMES.index(name)
def Q_TA(un, f, d, oname): return OM[oidx(oname)][blockperm(f, UNITS[un], d)]
def Q_TB(un, f, d, oname): return blockperm(f, UNITS[un], d)[OM[oidx(oname)]]
def Q_TC(f, d, g, e):
    sz = UNITS['sentences']; P1, sz2 = sentperm(sz, blockperm(f, [len(sz)], d)); return P1[blockperm(g, sz2, e)]
PLANTS = [('TA', lambda: Q_TA('sections', 'alpha:golden', 0, 'allstride:1033')), ('TA', lambda: Q_TA('sentences', 'rev', 0, 'col:13/0')),
          ('TA', lambda: Q_TA('book', 'vdc:3', 1, 'stride:17/0')), ('TB', lambda: Q_TB('sections', 'phi', 0, 'proot:3301/0')),
          ('TB', lambda: Q_TB('sentences', 'xe:3', 1, 'allstride:29')), ('TC', lambda: Q_TC('alpha:golden', 0, 'rev', 0))]
def plant_main(seed):
    rng = np.random.default_rng(seed); names = sorted(RC); out = []
    for i, (typ, qf) in enumerate(PLANTS):
        for rep in range(2):
            P = NM.chunk(RC[names[(2 * i + rep) % len(names)]], rng); Q = qf(); X = np.empty_like(P); X[Q] = P
            s = summarize(search(X)); out.append(dict(type=typ, plant=i, best=s[typ], truth=float(meanpmi(NM.cap(X)[Q]))))
            print(out[-1], flush=True)
    mu, sd = t280_null(); C = T.corpora(); cn = sorted(C)
    for i, (rule, oname) in enumerate([('len*7', 'allstride:13'), ('len+13', 'rev/0')]):
        for rep in range(2):
            Lc, _ = T.chunk(C[cn[(2 * i + rep) % len(cn)]], rng); Lc = np.clip(Lc, 1, 39)
            Y = LK.place(LK.gen_A(LK.A[rule], 1), Lc, rng); X = np.empty_like(Y); X[OM[oidx(oname)]] = Y
            r = search_TE(X, mu, sd); k = max(r, key=r.get); out.append(dict(type='TE', plant=f'{rule}+{oname}', best=(r[k], k)))
            print(out[-1], flush=True)
    json.dump(out, open(OUT + 'plants.json', 'w'))
if __name__ == '__main__' and sys.argv[1] == 'plant': plant_main(int(sys.argv[2]))
