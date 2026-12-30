# T422: one toy encrypter vs all LP2 fingerprints. See prereg.md. Run: python3 t422.py [draws]
import sys, csv, json, collections, os, numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/lab-architecture')
from bench.pipeline import lp1_plain
OUT = os.path.dirname(os.path.abspath(__file__)); P, _ = lp1_plain()
W = collections.OrderedDict()
for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')):
    if r['kind'] == 'rune' and 17 <= int(r['img']) <= 72: W.setdefault(r['word_gid'], [int(r['img']), []])[1].append(int(r['value']))
IMG = np.array([v[0] for v in W.values()]); LP2 = [v[1] for v in W.values()]
NW = len(LP2); NA = int((IMG <= 44).sum()); N16 = int((IMG <= 49).sum())
f = np.bincount([v for w in P for v in w], minlength=29) / sum(map(len, P))
prof = np.array([(f * np.roll(f, -d)).sum() for d in range(29)])[1:]   # plaintext difference profile, d=1..28 (symmetric)
BASE = dict(order='book', mix=0.0, echo=None, near=None, nx=0.02, nblock=1, first=0.0, aff=0.0, avoid6=0.0, q=0.8)

def order(ws, o, rng):
    n = len(ws); idx = np.arange(n); hi = {'book': 0, 'fixed12': n, 'split': N16}[o['order']]
    pm = rng.permutation(12)
    for i in range(0, hi - 11, 12): idx[i:i + 12] = i + pm
    if hi < n: idx[hi:] = hi + rng.permutation(n - hi)
    if o['mix']:
        s = np.where(rng.random(hi) < o['mix'])[0]; idx[s] = idx[rng.permutation(s)]
    return [ws[i] for i in idx]

def build(o, rng, text=None):   # text= added for T423: encrypt these words as they stand; default path unchanged
    if text is None:
        st = rng.integers(len(P)); ws = order([P[(st + i) % len(P)] for i in range(NW)], o, rng)
    else: ws = text
    R = rng.random; K = lambda: int(R() * 29); out = []; ev = []; prev = -1
    for p in ws:
        flag = o['echo'] is not None; m = flag and R() < 0.5; chk = R() < o['first']
        src = []
        if m and o['near']:
            src = [w for w, e in zip(out[-5:], ev[-5:]) if e]
            if o['near'] == 'skip1': src = src[:-1]
        rec = {h[0] for h, e in zip(out[-5:], ev[-5:]) if not e and len(h) == len(p)} if chk else ()
        for _ in range(500):
            base = [K() for _ in range(5)] if m and o['echo'] == 'key5' else None
            c = []; last = prev; blk = 0; nb = None
            for j, v in enumerate(p):
                y = None
                if nb is not None:
                    y = nb[j] if j < min(5, len(nb)) else None; nb = None
                elif src and j < 5 and R() < o['nx']:
                    s = src[int(R() * len(src))]
                    if j < len(s):
                        y = s[j]
                        if o['nblock'] == 2: nb = s
                if y is None and m and j >= 5 and o['echo'] in ('copy1', 'copy2'):
                    if blk: y = c[j - 5]; blk = 0
                    elif R() < (0.045 if o['echo'] == 'copy1' else 0.022): y = c[j - 5]; blk = o['echo'] == 'copy2'
                if y is None and j >= 6 and R() < o['aff']: y = (24 - 2 * c[j - 6]) % 29
                if y is None: y = (v + (base[j % 5] if base else K())) % 29
                if j >= 6 and y == c[j - 6] and R() < o['avoid6']: y = (y + 1 + int(R() * 28)) % 29
                if y == last and R() < o['q']:
                    while y == last: y = K()
                c.append(y); last = y
            if flag and sum(c) % 2 != (0 if m else 1): continue
            if chk and not m and flag and c[0] in rec: continue
            break
        out.append(c); ev.append(m if flag else sum(c) % 2 == 0); prev = c[-1]
    return out

def lag(L, k):
    z = (L - L.mean()) / L.std(); return float((z[:-k] * z[k:]).mean())
def part(ws, raw=None):
    n = len(ws); L = np.array([len(w) for w in ws]); M = L.max(); X = np.full((n, M), -1)
    for i, w in enumerate(ws): X[i, :len(w)] = w
    even = np.array([sum(w) % 2 == 0 for w in ws]); fl = np.concatenate(ws)
    ok5 = X[:, 5:] >= 0; e5 = (X[:, :-5] == X[:, 5:]) & ok5; ok6 = X[:, 6:] >= 0
    aff = (X[:, 6:] == (24 - 2 * X[:, :-6]) % 29) & ok6
    c = {}
    c['F1'] = ((fl[1:] == fl[:-1]).sum(), len(fl) - 1)
    c['F2'] = (e5[even].sum(), ok5[even].sum()); c['F3'] = (e5[~even].sum(), ok5[~even].sum())
    c['F4'] = ((e5[:, :-1] & e5[:, 1:]).sum(), (e5[:, :-1] & ok5[:, 1:]).sum())
    E = np.where(even)[0]; Y = X[E, :5]; hn = np.zeros(29); hf = np.zeros(29); rk = np.zeros((5, 2)); b = [0, 0]
    for k in range(1, 21):
        if k >= len(E): break
        g = E[k:] - E[:-k]; A, B = Y[:-k], Y[k:]; good = (A >= 0) & (B >= 0); D = (A - B) % 29
        ne = good & (g <= 5)[:, None]; fa = good & ((g >= 6) & (g <= 20))[:, None]
        hn += np.bincount(D[ne], minlength=29); hf += np.bincount(D[fa], minlength=29)
        rk[min(k, 4)] += [(ne & (D == 0)).sum(), ne.sum()]
        h = ne[:, :-1] & (D[:, :-1] == 0) & ne[:, 1:]; b[0] += (h & (D[:, 1:] == 0)).sum(); b[1] += h.sum()
    rn, rf = hn / hn.sum(), hf / hf.sum(); ex = 1000 * rk[1:, 0] / rk[1:, 1]
    v = {k: h / max(t, 1) for k, (h, t) in c.items()}
    v['F5'] = 1000 * (rn[0] - rf[0]); v['F6'] = ex[0] - ex[1:].mean(); v['F7'] = np.corrcoef((rn - rf)[1:], prof)[0, 1]
    v['F8'] = aff.sum() / ok6.sum(); v['F9'] = ((X[:, :-6] == X[:, 6:]) & ok6).sum() / ok6.sum()
    h = t = 0
    for d in range(1, 6):
        s = ~even[d:] & ~even[:-d] & (L[d:] == L[:-d]); t += s.sum(); h += (X[d:, 0] == X[:-d, 0])[s].sum()
    v['F12'] = h / t
    d5 = ((X[:, 5:] - X[:, :-5]) % 29)[even][ok5[even]]; hd = np.bincount(d5, minlength=29).astype(float); hd = (hd + hd[-np.arange(29) % 29])[1:]
    a2 = aff[:, :-1] & ok6[:, 1:]
    v['H1'] = b[0] / max(b[1], 1); v['H2'] = np.corrcoef(hd, prof)[0, 1]; v['H3'] = (aff[:, :-1] & aff[:, 1:]).sum() / max(a2.sum(), 1)
    if raw is not None:
        raw.update({k: '%d/%d' % x for k, x in c.items()}); raw.update(F5='%d/%d vs %d/%d' % (hn[0], hn.sum(), hf[0], hf.sum()), F8='%d/%d' % (aff.sum(), ok6.sum()),
                   F9='%d/%d' % (((X[:, :-6] == X[:, 6:]) & ok6).sum(), ok6.sum()), F12='%d/%d' % (h, t), H1='%d/%d' % tuple(b), H3='%d/%d' % ((aff[:, :-1] & aff[:, 1:]).sum(), a2.sum()))
    return v
FN = ['F%d' % i for i in range(1, 13)]; HF = [k for k in FN if k != 'F11']
CELLS = FN + [k + 'a' for k in HF] + [k + 'b' for k in HF if k != 'F10']; HN = ['H1', 'H2', 'H3']
KEYS = CELLS + [h + s for h in HN for s in ('', 'a', 'b')]
def measure(ws):
    L = np.array([len(w) for w in ws], float); r = {}
    for s, w in (('', ws), ('a', ws[:NA]), ('b', ws[NA:])): r.update({k + s: x for k, x in part(w).items()})
    r['F10'], r['F11'], r['F10a'] = lag(L[:N16], 12), lag(L[N16:], 12), lag(L[:NA], 12)
    return [float(r[k]) for k in KEYS]
def job(a):
    o, seed = a; return measure(build(o, np.random.default_rng(seed)))
REAL = np.array(measure(LP2)); nC = len(CELLS)

def score(name, o, pool, N, seed):
    X = np.array(pool.map(job, [(o, [422, seed, i]) for i in range(N)], chunksize=5)); np.save('/tmp/t422_%s.npy' % name.replace('/','_').replace(' ','_'), X)
    lo, hi = np.percentile(X, [2.5, 97.5], axis=0); inn = (REAL >= lo) & (REAL <= hi)
    own = ((X >= lo) & (X <= hi))[:, :nC].sum(1)
    Z = X[:, :12]; mu = Z.mean(0); iC = np.linalg.pinv(np.cov(Z.T)); d = lambda z: float((z - mu) @ iC @ (z - mu)); dd = np.array([d(z) for z in Z]); dr = d(REAL[:12])
    res = dict(name=name, rules=o, cells_in=int(inn[:nC].sum()), whole_in=int(inn[:12].sum()), out=[CELLS[i] for i in range(nC) if not inn[i]],
               own_cells_5_50=[float(np.percentile(own, 5)), float(np.median(own))], joint=round(dr, 1), odder=int((dd >= dr).sum()), n=N,
               band={k: [round(float(a), 4), round(float(np.median(X[:, i])), 4), round(float(b), 4)] for i, (k, a, b) in enumerate(zip(KEYS, lo, hi))})
    print('%-26s cells %d/%d whole %d/12 | own books: 5th %d median %d | joint dist %.1f, odder machine books %d/%d | out: %s' %
          (name, res['cells_in'], nC, res['whole_in'], *res['own_cells_5_50'], dr, res['odder'], N, ' '.join(res['out'])), flush=True)
    print('      ' + ' '.join('%s %.4g..%.4g' % (k, res['band'][k][0], res['band'][k][2]) for k in FN + HN), flush=True)
    return res

if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    print('words', NW, 'half A', NA, 's1-s6', N16)
    for s, w in (('all', LP2), ('A', LP2[:NA]), ('B', LP2[NA:])):
        raw = {}; part(w, raw); print('LP2', s, {k: v for k, v in raw.items() if k[0] == 'F'})
    print('LP2 values', {k: round(REAL[i], 4) for i, k in enumerate(CELLS)}, flush=True)
    allr = []; sd = [0]
    with Pool(4) as pool:
        def run(name, o): sd[0] += 1; r = score(name, o, pool, N, sd[0]); allr.append(r); return r
        def stage(opts):
            rs = [run(n, o) for n, o in opts]; best = max(range(len(rs)), key=lambda i: (rs[i]['cells_in'], rs[i]['whole_in'], -i)); print('  -> keep', opts[best][0]); return opts[best][1]
        cur = stage([('S0/S1 book', BASE), ('S1 fixed12', {**BASE, 'order': 'fixed12'}), ('S1 split', {**BASE, 'order': 'split'}), ('S1 split+mix20', {**BASE, 'order': 'split', 'mix': 0.2})])
        cur = stage([('S2 ' + e, {**cur, 'echo': e}) for e in ('key5', 'copy1', 'copy2')])
        cur = stage([('S3 near ' + e, {**cur, 'near': e}) for e in ('any', 'skip1')])
        for n, kv in (('S4 first-rune', {'first': 0.9}), ('S5 affine', {'aff': 0.03}), ('S6 avoid6 FULL', {'avoid6': 0.3})):
            cur = {**cur, **kv}; run(n, cur)
        print('== ablations of the full machine')
        for n, kv in (('minus word order', {'order': 'book', 'mix': 0.0}), ('minus near copy', {'near': None}), ('minus first-rune', {'first': 0.0}), ('minus affine', {'aff': 0.0}), ('minus doublet', {'q': 0.0})):
            run(n, {**cur, **kv})
        print('== rivals for the held-out predictions')
        run('near 2-rune pieces', {**cur, 'nblock': 2, 'nx': 0.01})
        for e in ('key5', 'copy1', 'copy2'):
            if e != cur['echo']: run('echo ' + e, {**cur, 'echo': e})
    print('== HELD-OUT, LP2')
    for s, w in (('all', LP2), ('A', LP2[:NA]), ('B', LP2[NA:])):
        raw = {}; v = part(w, raw); print(s, 'H1', raw['H1'], 'H2 r=%.3f' % v['H2'], 'H3', raw['H3'])
    json.dump(dict(real=dict(zip(KEYS, map(float, REAL))), runs=allr), open(OUT + '/T422_raw.json', 'w'))
