# T282 engine: sacred-parameter chains, one step per level (sentence, section, book), all 6 level orders.
import sys, json, math, hashlib, itertools, numpy as np, importlib.util as u
def load(name, path):
    s = u.spec_from_file_location(name, path); m = u.module_from_spec(s); s.loader.exec_module(m); return m
CH = load('ch', '/mnt/project-files/lab-architecture/tests/T281/chains.py')
SA = load('sa', '/mnt/project-files/lab-architecture/tests/T282/sacred.py')
N = CH.N; NM = CH.NM; OUT = '/mnt/project-files/lab-architecture/tests/T282/'
isprime, proot_of, inv = CH.isprime, CH.proot, CH.inv
NAT = {'golden': (5 ** .5 - 1) / 2, 'pi': math.pi - 3, 'e': math.e - 2}
def is_proot(g, q):
    if g % q == 0: return False
    f = [p for p in range(2, q) if (q - 1) % p == 0 and isprime(p)]
    return all(pow(g, (q - 1) // p, q) != 1 for p in f)
def op_specs(params):
    vals = sorted(set(params.values())); Q = [q for q in vals if isprime(q)]
    S = [('id',), ('rev',), ('phi',), ('primes',)] + [('nat', a) for a in NAT] + [('key', w) for w in SA.KEYS]
    S += [('stride', p) for p in vals] + [('col', p) for p in vals]
    S += [('proot', g, q) for q in Q for g in vals if q > 2 and is_proot(g, q)]
    S += [('xe', e, q) for q in Q for e in vals if e > 1 and math.gcd(e, q - 1) == 1 and e % (q - 1) != 1]
    return S
def opperm(spec, n):
    i = np.arange(n); k = spec[0]
    if n <= 1 or k == 'id': return i
    if k == 'rev': return i[::-1].copy()
    if k == 'phi': return np.argsort(CH.PH[:n], kind='stable')
    if k == 'primes': pr = np.array([isprime(x + 1) for x in i]); return np.r_[i[pr], i[~pr]]
    if k == 'nat': return np.argsort((i * NAT[spec[1]]) % 1.0, kind='stable')
    if k == 'key':
        key = SA.runes(spec[1]); K = len(key)
        if K > n: return i
        order = np.argsort(np.array(key), kind='stable'); return np.concatenate([i[i % K == c] for c in order])
    if k == 'stride':
        p = spec[1] % n
        return i if p in (0, 1) else np.argsort((i * p) % n, kind='stable')
    if k == 'col':
        p = spec[1]
        return i if not 2 <= p <= n // 2 else np.argsort(i % p, kind='stable')
    if k == 'proot':
        g, q = spec[1:]
        if q - 1 < n: return i
        v = np.array([pow(g, kk, q) for kk in range(q - 1)]) - 1; return v[v < n]
    if k == 'xe':
        e, q = spec[1:]
        if q - 1 < n: return i
        return np.argsort(np.array([pow(int(x) + 1, e, q) for x in i]), kind='stable')
def level_perms(sizes, specs):
    """all distinct undo perms (forward and inverted) for one level; returns (matrix, names)."""
    seen = {}; mats = []; names = []
    cache = {}
    for sp in specs:
        blocks = []
        for n in sizes:
            if (sp, n) not in cache: cache[(sp, n)] = opperm(sp, n)
            blocks.append(cache[(sp, n)])
        ed = np.r_[0, np.cumsum(sizes)][:-1]; P = np.concatenate([e + b for e, b in zip(ed, blocks)])
        for d, Pd in ((0, P), (1, inv(P))):
            h = hashlib.md5(Pd.astype(np.int32).tobytes()).hexdigest()
            if h in seen: continue
            seen[h] = 1; mats.append(Pd); names.append(f'{"/".join(map(str, sp))}/{d}')
    return np.array(mats, dtype=np.int64), names
def build(params):
    specs = op_specs(params); U = CH.UNITS
    return {lv: level_perms(U[lv], specs) for lv in ('sentences', 'sections', 'book')}
def run(X, LV, topk=5):
    """X: capped printed lengths. Undo order = reverse of encryption order. For encryption order (a,b,c): Q = Uc[Ub[Ua]].
    Vectorize over the last-undone level a's matrix... we put the largest matrix as rows."""
    best = []; Mpmi = CH.M; tot = 0
    for order in itertools.permutations(('sentences', 'sections', 'book')):
        a, b, c = order                       # encryption: a first, c last; undo: c, then b, then a -> seq = X[Uc][Ub][Ua] = X[Uc[Ub[Ua]]]
        Ma, Na = LV[a]; Mb, Nb = LV[b]; Mc, Nc = LV[c]
        XC = X[Mc]                            # rows: undo of c
        for jb in range(len(Mb)):
            Ub = Mb[jb]; inner = Ub[Ma]       # (len a, N): Ub[Ua]
            for ja in range(len(Ma)):
                S = XC[:, inner[ja]]; sc = Mpmi[S[:, :-1], S[:, 1:]].mean(1); tot += len(sc)
                jc = int(sc.argmax()); best.append((float(sc[jc]), '>'.join(order), Na[ja], Nb[jb], Nc[jc]))
        best.sort(reverse=True); best = best[:topk]
    return best, tot
if __name__ == '__main__':
    LV = build(SA.SACRED); print({k: len(v[1]) for k, v in LV.items()}, flush=True)
