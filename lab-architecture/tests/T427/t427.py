# T427: what decides a word's even/odd class, and is the flag needed? See prereg.md.
import sys, csv, json, collections, numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/lab-architecture'); from bench import machine; T = machine.t422; FULL = machine.RULES
A = '/mnt/project-files/atomic/'; W = collections.OrderedDict(); first = {}
for r in csv.DictReader(open(A + 'runes.csv')):
    if r['kind'] == 'rune' and 17 <= int(r['img']) <= 72: W.setdefault(int(r['word_gid']), []).append(r)
G = list(W); n = len(G); LW = np.array([len(W[g]) for g in G]); at = {g: i for i, g in enumerate(G)}; f = lambda k: [W[g][0][k] for g in G]
def place(u):
    u = np.array(u); s = np.r_[True, u[1:] != u[:-1]]; e = np.r_[u[1:] != u[:-1], True]; return np.where(s, 0, np.where(e, 2, 1))
img = np.array([int(x) for x in f('img')]); sec = np.unique([int(x) for x in f('segment')], return_inverse=True)[1]
RED = [729, 1145, 1729, 1903, 1021, 1433, 1680, 3008, 308]; sec = np.searchsorted(np.cumsum(RED), np.r_[0, np.cumsum(LW)[:-1]], side='right')
third = np.zeros(n, int)
for k in np.unique(img): j = np.where(img == k)[0]; third[j] = np.arange(len(j)) * 3 // len(j)
ss = np.array([np.argmax(sec == s) for s in sec]); s16 = sec < 6
# words beside a comma (3-dot) or quote mark
C = [r for r in csv.DictReader(open(A + 'chars.csv'))]; byg = {int(r['gid']): i for i, r in enumerate(C)}; near = np.zeros(n, int); nmk = [0, 0]
def flank(i):
    for st in (-1, 1):
        j = i
        while 0 <= j < len(C) and (j == i or C[j]['kind'] != 'rune'): j += st
        if 0 <= j < len(C) and C[j]['word_gid'] and int(C[j]['word_gid']) in at: near[at[int(C[j]['word_gid'])]] = 1
for t in json.load(open(A + 'derived/quotes.json'))['ticks']:
    if t['kind'] == 'quote' and t['page'] >= 15: flank(byg[t['char_gid']]); nmk[0] += 1
pos = {(r['page'], r['line'], r['col']): i for i, r in enumerate(C)}
for r in csv.DictReader(open(A + 'marks.csv')):
    if r['kind'] == 'cluster3' and 17 <= int(r['img']) <= 72 and r['after_col'] != '':
        i = pos.get((r['page'], r['line'], r['after_col']))
        if i is not None and i + 1 < len(C) and C[i + 1]['kind'] != 'rune': flank(i + 1); nmk[1] += 1
PRED = {'word length': np.minimum(LW, 9) - 1, 'place in sentence': place(f('clause_gid')), 'place in line': place(f('line_gid')), 'page third': third, '12-cycle, book': np.where(s16, np.arange(n) % 12, -1),
        '12-cycle, section': np.where(s16, (np.arange(n) - ss) % 12, -1), 'beside comma/quote': near, 'section': sec, 'previous class': None}
wid = np.repeat(np.arange(n), LW); ST = np.r_[0, np.cumsum(LW)[:-1]]; X5 = np.full((n, 5), -1)
i5 = np.where(wid[:-5] == wid[5:])[0]; HA = img <= 44
def outcomes(c):
    ev = np.bincount(wid, c).astype(int) % 2 == 0; X = X5.copy()
    for j in range(5): m = LW > j; X[m, j] = c[ST[m] + j]
    h5 = np.bincount(wid[i5], c[i5] == c[i5 + 5], n) * ev; t5 = np.bincount(wid[i5], minlength=n) * ev; hn = np.zeros(n); tn = np.zeros(n)
    for d in range(1, 6):
        g = (X[d:] >= 0) & (X[:-d] >= 0) & (ev[d:] & ev[:-d])[:, None]; tn[d:] += g.sum(1); hn[d:] += (g & (X[d:] == X[:-d])).sum(1)
    return ev, [(ev.astype(float), np.ones(n)), (h5, t5), (hn, tn)]
def table(p, h, t, m=None):
    k = p >= 0
    if m is not None: k = k & m
    return np.bincount(p[k], h[k]), np.bincount(p[k], t[k])
def chi(p, h, t, m=None):
    a, b = table(p, h, t, m); g = b > 0; a, b = a[g], b[g]; q = a.sum() / b.sum(); return float(((a - b * q) ** 2 / (b * q * (1 - q))).sum()) if 0 < q < 1 else 0.0
def allchi(c):
    ev, O = outcomes(c); pc = np.r_[-1, ev[:-1].astype(int)]
    return [chi(pc if p is None else p, h, t, m) for p in PRED.values() for h, t in O for m in (None, HA, ~HA)]
def job(s): R = np.random.default_rng([427, s]); return allchi(np.concatenate(T.build(FULL, R, text=[R.integers(0, 29, k).tolist() for k in LW])))
def enc(mode, R):
    st = R.integers(len(T.P)); ws = T.order([T.P[(st + i) % len(T.P)] for i in range(T.NW)], FULL, R); U = R.random; K = lambda: int(U() * 29); out = []; ev = []; prev = -1; o = FULL
    for p in ws:
        chk = U() < o['first']; rec = {h[0] for h, e in zip(out[-5:], ev[-5:]) if not e and len(h) == len(p)} if chk else (); src = [w for w, e in zip(out[-5:], ev[-5:]) if e][:-1]
        for _ in range(500):
            c = []; last = prev
            for j, v in enumerate(p):
                y = (24 - 2 * c[j - 6]) % 29 if j >= 6 and U() < o['aff'] else (v + K()) % 29
                if y == last and U() < o['q']:
                    while y == last: y = K()
                c.append(y); last = y
            if mode == 'KEEP' or sum(c) % 2 == 0:
                d = []; last = prev; blk = 0
                for j, y in enumerate(c):
                    if src and j < 5 and U() < o['nx']:
                        s = src[int(U() * len(src))]; y = s[j] if j < len(s) else y
                    if j >= 5:
                        if blk: y = d[j - 5]; blk = 0
                        elif U() < 0.022: y = d[j - 5]; blk = 1
                    if y == last and (y != c[j] or d != c[:j]) and U() < o['q']:
                        while y == last: y = K()
                    d.append(y); last = y
                if mode == 'AFTER' or sum(d) % 2 == 0: c = d
            e = sum(c) % 2 == 0
            if chk and not e and c[0] in rec: continue
            break
        out.append(c); ev.append(e); prev = c[-1]
    return out
def jo(a):
    mode, s = a; R = np.random.default_rng([4270, s]); ws = T.build(FULL, R) if mode == 'FLAG' else enc(mode, R); return T.measure(ws) + [sum(sum(w) % 2 == 0 for w in ws)]
if __name__ == '__main__':
    c = np.concatenate(T.LP2); ev, O = outcomes(c); real = np.array(allchi(c)); ON = ['class', 'echo', 'near-even']; print('words', n, 'even', ev.sum(), '| beside comma/quote', near.sum(), 'words, marks used', nmk, '| words per section', np.bincount(sec))
    R = np.random.default_rng(4271)
    with Pool(4) as pool:
        X = np.array(pool.map(job, range(2000), chunksize=25)); out = {}; i = 0
        for nm, p in PRED.items():
            pc = np.r_[-1, ev[:-1].astype(int)] if p is None else p; print('==', nm)
            for k, (h, t) in enumerate(O):
                r = [(X[:, i + z] >= real[i + z]).sum() for z in range(3)]; th = np.sort(X[:, i])[-4]; a, b = table(pc, h, t); q = a.sum() / b.sum(); hit = 0; base = 1 / 29 if k else 0
                tb = b.astype(int); base = [0, .0300, 1145 / 33264][k]
                for _ in range(400):
                    hi = R.permutation(len(a)) < len(a) / 2; rate = np.where(hi, .6, .4) if k == 0 else np.where(hi, base + 2 * (q - base), base); x = R.binomial(tb, rate); g = tb > 0; z = x.sum() / tb.sum()
                    hit += (((x - tb * z) ** 2)[g] / (tb * z * (1 - z))[g]).sum() > th
                H = [' '.join('%d/%d' % xy for xy in zip(*table(pc, h, t, m))) for m in (None, HA, ~HA)]
                print('  %-9s chi %.1f reached %4d/2000 (A %4d, B %4d) | plants found %3d/400 | %s' % (ON[k], real[i], *r, hit, H[0]) + ('\n      A %s\n      B %s' % (H[1], H[2]) if r[0] <= 50 or len(a) <= 3 else '')); out[nm + '/' + ON[k]] = [int(v) for v in r] + [hit, H]; i += 3
        print('== order of the rule'); RL = np.r_[T.REAL, ev.sum()]
        for mode in ('FLAG', 'AFTER', 'KEEP'):
            Y = np.array(pool.map(jo, [(mode, s) for s in range(300)], chunksize=5)); lo, hi = np.percentile(Y, [2.5, 97.5], axis=0); bad = [T.CELLS[j] for j in range(T.nC) if not lo[j] <= RL[j] <= hi[j]]
            Z = Y[:, :12]; ic = np.linalg.pinv(np.cov(Z.T)); d = lambda z: (z - Z.mean(0)) @ ic @ (z - Z.mean(0)); dr = d(RL[:12]); odd = sum(d(z) >= dr for z in Z)
            print('  %-5s cells out %d %s | odder books %d/300 | echo even %.3f..%.3f odd %.3f..%.3f, near-even %.1f..%.1f | even words %d..%d median %d (LP2 1446, as low %d)' % (mode, len(bad), ' '.join(bad), odd, lo[1], hi[1], lo[2], hi[2], lo[4], hi[4], lo[-1], hi[-1], np.median(Y[:, -1]), (Y[:, -1] <= 1446).sum())); out[mode] = [bad, int(odd), float(np.median(Y[:, -1])), int((Y[:, -1] <= 1446).sum())]
