# T426: LP2's fingerprints on the solved pages. See prereg.md.
import sys, csv, json, collections, warnings, numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/lab-architecture'); from bench import machine; T = machine.t422; warnings.filterwarnings('ignore')
W = collections.OrderedDict()
for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')):
    if r['kind'] == 'rune' and r['solved'] == 'True' and r['plain_value'] != '':
        w = W.setdefault(r['word_gid'], dict(img=int(r['img']), seg=int(r['segment']), c=[], p=[])); w['c'].append(int(r['value'])); w['p'].append(int(r['plain_value']))
W = list(W.values()); LP1 = [w for w in W if w['img'] <= 16]; NM = ['M%d' % i for i in range(1, 11)]; LOW = {0, 5, 7, 8}
NAME = ['doublets', 'lag-5 echo', 'echo even vs odd words', 'echo pieces', 'near-even equality', 'rank shape', 'affine 24-2c', 'lag-6 equal', 'odd first rune', 'step 12']
def M(ws, even=None, raw=False):
    n = len(ws); L = np.array([len(w) for w in ws]); X = np.full((n, max(L.max(), 8)), -1)
    for i, w in enumerate(ws): X[i, :len(w)] = w
    if even is None: even = np.array([sum(w) % 2 == 0 for w in ws])
    fl = np.concatenate(ws); q = lambda h, t: h / max(t, 1)
    ok5 = X[:, 5:] >= 0; e5 = (X[:, :-5] == X[:, 5:]) & ok5; ok6 = X[:, 6:] >= 0; a, b, c, d = e5[even].sum(), ok5[even].sum(), e5[~even].sum(), ok5[~even].sum()
    k, m = (e5[:, :-1] & e5[:, 1:]).sum(), (e5[:, :-1] & ok5[:, 1:]).sum(); af = ((X[:, 6:] == (24 - 2 * X[:, :-6]) % 29) & ok6).sum(); s6 = ((X[:, :-6] == X[:, 6:]) & ok6).sum()
    E = np.where(even)[0]; Y = X[E, :5]; nr = np.zeros(2); fa = np.zeros(2); rk = np.zeros((5, 2))
    for z in range(1, min(21, len(E))):
        g = (E[z:] - E[:-z])[:, None]; good = (Y[:-z] >= 0) & (Y[z:] >= 0); eq = Y[:-z] == Y[z:]; u = good & (g <= 5); v = good & (g > 5) & (g <= 20)
        nr += [(eq & u).sum(), u.sum()]; fa += [(eq & v).sum(), v.sum()]; rk[min(z, 4)] += [(eq & u).sum(), u.sum()]
    h = t = 0
    for z in range(1, 6):
        s = ~even[z:] & ~even[:-z] & (L[z:] == L[:-z]); t += s.sum(); h += (X[z:, 0] == X[:-z, 0])[s].sum()
    r = 1000 * rk[1:, 0] / np.maximum(rk[1:, 1], 1); dd = (fl[1:] == fl[:-1]).sum(); L = L.astype(float)
    v = [dd / len(fl), q(a + c, b + d), q(a, b) - q(c, d), q(k, m), 1000 * (q(*nr) - q(*fa)), r[0] - r[1:].mean(), q(af, ok6.sum()), q(s6, ok6.sum()), q(h, t), T.lag(L, 12) if n > 24 else 0]
    if raw: return v, ['%d/%d' % (dd, len(fl) - 1), '%d/%d' % (a + c, b + d), 'even %d/%d odd %d/%d' % (a, b, c, d), '%d/%d' % (k, m), 'near %d/%d far %d/%d' % (*nr, *fa), '%.0f %.0f %.0f %.0f per 1,000' % tuple(r), '%d/%d' % (af, ok6.sum()), '%d/%d' % (s6, ok6.sum()), '%d/%d' % (h, t), '%+.3f' % v[9]]
    return v
def null(a):
    ws, s = a; R = np.random.default_rng([426, s]); L = np.array([len(w) for w in ws]); ev = np.array([sum(w) % 2 == 0 for w in ws]); o = [0] * 10
    def perm(key):
        i = np.arange(len(ws))
        for k in np.unique(key): j = np.where(key == k)[0]; i[j] = R.permutation(j)
        return i
    x = M([list(R.permutation(w)) for w in ws]);  o[0], o[1], o[3], o[6], o[7] = x[0], x[1], x[3], x[6], x[7]
    o[2] = M(ws, even=ev[perm(L)])[2]; x = M([ws[i] for i in perm(ev)]); o[4], o[5] = x[4], x[5]
    o[8] = M([ws[i] for i in perm(ev + 2 * L)])[8]; o[9] = T.lag(L[R.permutation(len(L))].astype(float), 12); return o
FR = [len(w['c']) for w in LP1]
def book(a):
    o, s = a; R = np.random.default_rng([4260, s]); return M(T.build(o, R, text=[R.integers(0, 29, n).tolist() for n in FR]))
if __name__ == '__main__':
    P = {'LP1 printed': [w['c'] for w in LP1], 'LP1 plaintext': [w['p'] for w in LP1]}; print('LP1 words', len(LP1), 'runes', sum(FR)); out = {}
    print('LP2', M(T.LP2, raw=True)[1])
    with Pool(4) as pool:
        for nm, ws in P.items():
            v, raw = M(ws, raw=True); X = np.array(pool.map(null, [(ws, i) for i in range(2000)], chunksize=25)); print('==', nm)
            for i in range(10):
                k = int(((X[:, i] <= v[i]) if i in LOW else (X[:, i] >= v[i])).sum()); out[nm + ' ' + NM[i]] = [raw[i], k]
                print('  %-3s %-24s %-42s value %8.4f | shuffle median %8.4f | as %s %4d/2000 | other way %4d' % (NM[i], NAME[i], raw[i], v[i], np.median(X[:, i]), 'low ' if i in LOW else 'high', k, int(((X[:, i] >= v[i]) if i in LOW else (X[:, i] <= v[i])).sum())))
        B = np.array(pool.map(book, [({**T.BASE, 'q': 0.0}, i) for i in range(1000)], chunksize=10)); B1 = np.array(pool.map(book, [(T.BASE, 5000 + i) for i in range(1000)], chunksize=10)); F = np.array(pool.map(book, [(machine.RULES, 9000 + i) for i in range(400)], chunksize=10))
        print('== power: LP2-rate books on LP1 word lengths'); B[:, 1:] = B1[:, 1:]
        for i in range(9):
            for q in (0.25, 2.5):
                t = np.percentile(B[:, i], q if i in LOW else 100 - q); n = int(((F[:, i] < t) if i in LOW else (F[:, i] > t)).sum()); print('  %-3s %-24s %s point %.4f: %d/400' % (NM[i], NAME[i], 'strict' if q < 1 else 'hint  ', t, n)); out['power %s %s' % (NM[i], q)] = n
    print('== extras, raw')
    for nm, im in (('AN END', 73), ('PARABLE', 74)):
        s = [w for w in W if w['img'] == im]; print(' ', nm, 'printed', M([w['c'] for w in s], raw=True)[1][:9]); print(' ', nm, 'plain  ', M([w['p'] for w in s], raw=True)[1][:9])
    print('== by section (printed | plaintext)')
    for sg in range(7):
        s = [w for w in LP1 if w['seg'] == sg]; print('  seg', sg, 'words', len(s)); 
        for k in 'cp': print('    ', k, M([w[k] for w in s], raw=True)[1])
    json.dump(out, open('/mnt/project-files/lab-architecture/tests/T426/T426_raw.json', 'w'), indent=1)
