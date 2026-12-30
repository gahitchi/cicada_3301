# T428: fewest rules; can FLAG and KEEP be told apart? See prereg.md.
import sys, csv, collections, numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/lab-architecture'); from bench import machine; T = machine.t422; FULL = machine.RULES
LW = [len(w) for w in T.LP2]; H1 = T.KEYS.index('H1')
KEEP = dict(redraw=0.8, echo=0.022, near=0.02, piece=(2, 1), check=1, first=0.9, aff=0.03, order=1, look=0.0, drafts=0)
V = {'KEEP (base)': {}, '- doublet redraw': dict(redraw=0.0), '- 5-back copy': dict(echo=0.0), '- even-sum check': dict(check=0), '- near reuse': dict(near=0.0), '- first-rune check': dict(first=0.0), '- 24-2c': dict(aff=0.0), '- word order rule': dict(order=0),
     'LOOK': dict(look=0.8), 'ONE-COPY-1': dict(echo=0.03, near=0.03, piece=(1, 1)), 'ONE-COPY-2': dict(echo=0.02, near=0.02, piece=(2, 2)), 'DRAFTS': dict(drafts=1, echo=0.0, aff=0.0, check=0), 'LOOK + ONE-COPY-1': dict(look=0.8, echo=0.03, near=0.03, piece=(1, 1))}
def write(o, R, text=None):
    o = {**KEEP, **o}; U = R.random; K = lambda: int(U() * 29); q = 0.0 if o['look'] else o['redraw']
    if text is None: st = R.integers(len(T.P)); text = T.order([T.P[(st + i) % len(T.P)] for i in range(T.NW)], FULL if o['order'] else T.BASE, R)
    out = []; ev = []; prev = -1
    for p in text:
        chk = o['look'] or U() < o['first']; src = [w for w, e in zip(out[-5:], ev[-5:]) if e][:-1]
        rec = {h[0] for h, e in zip(out[-5:], ev[-5:]) if not e and len(h) == len(p)} if chk else ()
        def plain():
            c = []; last = prev
            for j, v in enumerate(p):
                y = (24 - 2 * c[j - 6]) % 29 if j >= 6 and U() < o['aff'] else (v + K()) % 29
                if y == last and U() < q:
                    while y == last: y = K()
                c.append(y); last = y
            return c
        def copy(c):
            d = []; last = prev; blk = 0; nb = None; hit = False
            for j, y in enumerate(c):
                z = None
                if j < 5:
                    if nb is not None: z = nb[j] if j < len(nb) else None; nb = None
                    elif src and U() < o['near']:
                        s = src[int(U() * len(src))]
                        if j < len(s): z = s[j]; nb = s if o['piece'][1] == 2 else None
                elif blk: z = d[j - 5]; blk = 0
                elif U() < o['echo']: z = d[j - 5]; blk = o['piece'][0] == 2
                if z is not None: hit = True; y = z
                if y == last and (z is not None or d != c[:j]) and U() < q:
                    while y == last: y = K()
                d.append(y); last = y
            return d, hit
        for _ in range(500):
            c = plain()
            if o['drafts']:
                b = plain(); sc = lambda w: (sum(w) % 2 == 0) * sum(w[i] == w[i + 5] for i in range(len(w) - 5)) + sum(w[i + 6] == (24 - 2 * w[i]) % 29 for i in range(len(w) - 6))
                if sc(b) > sc(c): c = b
            d, hit = copy(c); e = sum(d) % 2 == 0
            if o['look']:
                bad = any(a == b for a, b in zip([prev] + d, d)) or (hit and not e) or (not e and d[0] in rec)
                if bad and U() < o['look']: continue
                c = d
            else:
                if e or not o['check']: c = d
                e = sum(c) % 2 == 0
                if chk and not e and c[0] in rec: continue
            break
        out.append(c); ev.append(e); prev = c[-1]
    return out
def j1(a): nm, s = a; return T.measure(write(V[nm], np.random.default_rng([428, list(V).index(nm), s])))
Ln = np.array(LW); B5 = np.maximum(Ln - 5, 0) > 0
def feats(ws):
    e = np.array([sum(w) % 2 == 0 for w in ws]); f0 = np.array([w[0] for w in ws]); f = [e.sum()] + [e[np.minimum(Ln, 9) == k].sum() for k in range(1, 10)]
    pc = sum(np.r_[np.zeros(d, int), e[:-d].astype(int)] for d in range(1, 6)); f += [e[pc == k].mean() if (pc == k).any() else .5 for k in range(6)]
    r5 = np.array([any(w[i] == w[i + 5] for i in range(len(w) - 5)) for w in ws]); a6 = np.array([any(w[i + 6] == (24 - 2 * w[i]) % 29 for i in range(len(w) - 6)) for w in ws]); db = np.array([any(x == y for x, y in zip(w, w[1:])) for w in ws])
    f += [x[m].sum() for x in (r5 & B5, a6, db) for m in (e, ~e)] + [(~r5 & B5 & e).sum(), (~r5 & B5 & ~e).sum()]
    ne = np.zeros(len(ws)); 
    for d in range(1, 6):
        for j in range(3):
            ok = (Ln[d:] > j) & (Ln[:-d] > j) & e[d:] & e[:-d]; x = np.array([w[j] if len(w) > j else -1 for w in ws]); ne[d:] += ok & (x[d:] == x[:-d])
    f += [(e & (ne == 0)).sum(), (e & (ne > 0)).sum()] + [((f0[d:] == f0[:-d]) & (Ln[d:] == Ln[:-d]) & (e[d:] == v) & (e[:-d] == v)).sum() for d in (1, 2) for v in (0, 1)]
    return [float(x) for x in f]
def j2(a):
    m, s = a; R = np.random.default_rng([4280, m, s]); tx = [R.integers(0, 29, k).tolist() for k in LW]; return feats(T.build(FULL, R, text=tx) if m == 0 else write({}, R, text=tx))
if __name__ == '__main__':
    with Pool(4) as pool:
        if sys.argv[1] == '1':
            print('LP2 H1 19/321 = %.3f' % T.REAL[H1])
            for nm in V:
                Y = np.array(pool.map(j1, [(nm, s) for s in range(300)], chunksize=5)); lo, hi = np.percentile(Y, [2.5, 97.5], axis=0); bad = [T.CELLS[j] for j in range(T.nC) if not lo[j] <= T.REAL[j] <= hi[j]]
                Z = Y[:, :12]; ic = np.linalg.pinv(np.cov(Z.T)); d = lambda z: (z - Z.mean(0)) @ ic @ (z - Z.mean(0)); dr = d(T.REAL[:12]); odd = sum(d(z) >= dr for z in Z)
                print('%-20s cells out %2d | odder books %3d/300 | %s | H1 %.3f..%.3f | out: %s' % (nm, len(bad), odd, 'FITS' if len(bad) <= 4 and odd >= 15 else 'no  ', lo[H1], hi[H1], ' '.join('%s(LP2 %.3g, %.3g..%.3g)' % (k, T.REAL[T.KEYS.index(k)], lo[T.KEYS.index(k)], hi[T.KEYS.index(k)]) for k in bad)), flush=True)
        else:
            F = [np.array(pool.map(j2, [(m, s) for s in range(3000)], chunksize=25)) for m in (0, 1)]; tr = [x[:1500] for x in F]; te = [x[1500:] for x in F]
            S = (np.cov(tr[0].T) + np.cov(tr[1].T)) / 2; sd = np.sqrt(np.diag(S)) + 1e-9; dp = (tr[1].mean(0) - tr[0].mean(0)) / sd; print('counts', len(sd), '| even words FLAG %.0f KEEP %.0f sd %.0f' % (tr[0][:, 0].mean(), tr[1][:, 0].mean(), sd[0]))
            print('largest single separations in spreads:', [(int(i), round(dp[i], 2)) for i in np.argsort(-abs(dp))[:6]])
            w = np.linalg.pinv(S / np.outer(sd, sd) + 1e-3 * np.eye(len(sd))) @ dp / sd
            for nm, a, b in (('trained count', te[0] @ w, te[1] @ w), ('even words alone', te[0][:, 0], te[1][:, 0])):
                print('%-17s separation %.2f spreads | KEEP caught %.3f at 1 in 20 FLAG | FLAG caught %.3f at 1 in 20 KEEP' % (nm, (b.mean() - a.mean()) / np.sqrt((a.var() + b.var()) / 2), (b > np.percentile(a, 95)).mean(), (a < np.percentile(b, 5)).mean()))
