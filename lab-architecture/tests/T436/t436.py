# T436: heading-anchored key copy / mirror (CicadaSolvers bb claim). See prereg.md. Run: python3 t436.py
import sys, csv, json, os, numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/lab-architecture')
from bench import machine
from bench.pipeline import lp1_plain
from bench.gp import PRIME
OUT = os.path.dirname(os.path.abspath(__file__)); WS = (64, 128, 256, 512, 1024, 2048)
c, img, red = [], [], []
for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')):
    if r['kind'] == 'rune' and 17 <= int(r['img']) <= 72:
        c.append(int(r['value'])); img.append(int(r['img'])); red.append(float(r['red'] or 0) > 0.5)
C = np.array(c); IMG = np.array(img); RED = np.array(red); N = len(C)
ANCH = [i + 1 for i in range(N - 1) if RED[i] and not RED[i + 1]]          # first rune after each red run
ANCH = [a for a in ANCH if a + WS[0] <= N]
P, _ = lp1_plain(); f = np.bincount([v for w in P for v in w], minlength=29) / sum(map(len, P))
pr = np.array(PRIME) % 29
def table(diff):
    p = np.zeros(29)
    for a in range(29):
        for b in range(29): p[diff(a, b) % 29] += f[a] * f[b]
    T = np.log(p * 29); return T, T.mean(), T.std()
TAB = {'a': table(lambda a, b: a - b), 'b': table(lambda a, b: pr[a] - pr[b])}
def stream(c, form): return c % 29 if form == 'a' else (c - np.roll(c, 1)) % 29

def anchor_stat(x, a, T, mu, sd):
    """best z over copy and mirror partners for windows starting at a, W in WS; returns {(type,W): (z, partner)}"""
    n = len(x); G = T[(np.arange(29)[:, None] - x[None, :]) % 29]          # G[v][j] = T[v - x_j]
    out = {}
    acc = np.zeros(n); accm = np.zeros(2 * n)                               # copy: score(j) = sum_t G[u_t][j+t]; mirror centre m: sum_t G[u_t][m-a-t]
    for t in range(min(WS[-1], n - a)):
        g = G[x[a + t]]
        acc[:n - t] += g[t:]
        # mirror: partner rune m-(a+t) = q; index by e = m - a = q + t, q in [0,n)
        accm[t:t + n] += g
        W = t + 1
        if W in WS:
            j = np.arange(n); okc = (np.abs(j - a) >= W) & (j + W <= n)
            sc = np.where(okc, acc, -1e9); jb = int(sc.argmax())
            e = np.arange(2 * n); lo = e - (W - 1)                          # partner span [e-W+1, e]
            okm = (lo >= 0) & (e < n) & ((lo >= a + W) | (e <= a - 1))
            sm = np.where(okm, accm, -1e9); eb = int(sm.argmax())
            z = lambda s: (s - W * mu) / (np.sqrt(W) * sd)
            out[('copy', W)] = (float(z(sc[jb])), jb); out[('mirror', W)] = (float(z(sm[eb])), eb - W + 1)
    return out

def book_stats(c, anchors):
    res = []
    for a in anchors:
        best = (-9, None)
        for form in 'ab':
            T, mu, sd = TAB[form]; x = stream(np.asarray(c), form)
            for k, (z, p) in anchor_stat(x, a, T, mu, sd).items():
                if z > best[0]: best = (z, (form,) + k + (p,))
        res.append(best)
    return res

def null_job(args):
    kind, seed = args; rng = np.random.default_rng(seed)
    if kind == 'machine':
        b = np.concatenate(machine.book(rng)); an = [int(a * len(b) / N) for a in ANCH]
        an = [min(a, len(b) - WS[0]) for a in an]
    else:
        b = rng.permutation(C); an = ANCH
    return [z for z, _ in book_stats(b, an)]

def plant(args):
    form, nrun, seed = args; rng = np.random.default_rng(seed)
    pl = np.array([v for w in P for v in w]); st = rng.integers(len(pl)); p = pl[(st + np.arange(N)) % len(pl)]
    k = rng.integers(0, 29, N); a = ANCH[rng.integers(len(ANCH))]
    j = int(rng.integers(0, N - nrun)); 
    while abs(j - a) < nrun + 2048: j = int(rng.integers(0, N - nrun))
    k[a:a + nrun] = k[j:j + nrun]
    if form == 'a': cc = (p + k) % 29
    else: cc = np.cumsum(pr[p] + k) % 29
    return float(book_stats(cc, [a])[0][0]), ANCH.index(a)

if __name__ == '__main__':
    real = book_stats(C, ANCH)
    with Pool(4) as pool:
        starts = list(range(0, N - WS[0], 13))
        allst = pool.starmap(book_stats, [(C, starts[i::4]) for i in range(4)])
        nm = pool.map(null_job, [('machine', s) for s in range(200)])
        ns = pool.map(null_job, [('shuffle', 10_000 + s) for s in range(200)])
        pc = pool.map(plant, [(fm, n, 20_000 + s) for fm in 'ab' for n in (500, 1000, 2000) for s in range(10)])
    allz = np.array([z for part in allst for z, _ in part])
    nm = np.array(nm); ns = np.array(ns)
    rows = []
    for i, a in enumerate(ANCH):
        z, info = real[i]
        rows.append(dict(anchor=a, img=int(IMG[a]), pg=int(IMG[a]) - 2, z=round(z, 2), best=list(map(str, info)),
                         partner_img=int(IMG[min(info[-1], N - 1)]),
                         rank_allstarts=int((allz >= z).sum()), n_allstarts=len(allz),
                         machine_ge=int((nm[:, i] >= z).sum()), shuffle_ge=int((ns[:, i] >= z).sum())))
    mx = max(r['z'] for r in rows)
    summ = dict(n_anchors=len(ANCH), real_max=mx, machine_max_ge=int((nm.max(1) >= mx).sum()),
                shuffle_max_ge=int((ns.max(1) >= mx).sum()),
                allstarts_median=float(np.median(allz)), allstarts_p90=float(np.percentile(allz, 90)),
                machine_anchor_p95=float(np.percentile(nm, 95)), machine_anchor_median=float(np.median(nm)))
    ctrl = {}
    for (z, ai), (fm, n) in zip(pc, [(fm, n) for fm in 'ab' for n in (500, 1000, 2000) for s in range(10)]):
        ctrl.setdefault(f'{fm}{n}', []).append((round(z, 2), int((nm[:, ai] >= z).sum())))
    json.dump(dict(rows=rows, summary=summ, controls=ctrl), open(OUT + '/result.json', 'w'), indent=1)
    for r in rows: print(r)
    print(summ); print(ctrl)
