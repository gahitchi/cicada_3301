"""T418: key-free checks of web claims (see ../PREREG_T418.md). Usage: python3 t418.py A|B|...|I"""
import sys, csv, collections, math, numpy as np
A_ = '/mnt/project-files/atomic/'
rng = np.random.default_rng(418)
R = [r for r in csv.DictReader(open(A_ + 'runes.csv')) if r['kind'] == 'rune' and r['part'] == 'LP2' and r['solved'] == 'False']
R.sort(key=lambda r: int(r['rune_gid']))
c = np.array([int(r['value']) for r in R]); img = np.array([int(r['img']) for r in R]); wg = [r['word_gid'] for r in R]
W = collections.OrderedDict(); WI = collections.OrderedDict()
for r in R: W.setdefault(r['word_gid'], []).append(int(r['value'])); WI.setdefault(r['word_gid'], int(r['img']))
ws = list(W.values()); wimg = np.array(list(WI.values()))
HALF = {'all': lambda i: True, 'A': lambda i: wimg[i] <= 44, 'B': lambda i: wimg[i] >= 45}
PR = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109]
def isprime(n): return n > 1 and all(n % p for p in range(2, int(n**.5) + 1))
T = sys.argv[1]

def lag5(words):
    h = t = 0
    for w in words:
        for i in range(len(w) - 5): t += 1; h += w[i] == w[i+5]
    return h, t

def burst(words):
    """hits at i with i+1 also checkable; how many have i+1 hit too"""
    n = k = 0; multi = adj = 0
    for w in words:
        hits = [w[i] == w[i+5] for i in range(len(w) - 5)]
        for i in range(len(hits) - 1):
            if hits[i]: n += 1; k += hits[i+1]
        if sum(hits) >= 2:
            multi += 1; adj += any(hits[i] and hits[i+1] for i in range(len(hits) - 1))
    return k, n, multi, adj

if T == 'A':
    for nm, f in HALF.items():
        sub = [w for i, w in enumerate(ws) if f(i)]
        k, n, m, a = burst(sub); h, t = lag5(sub)
        print(f'{nm}: burst {k}/{n} (base in-word lag-5 {h}/{t}); words with >=2 hits {m}, of them with adjacent hits {a}')
    obs = burst(ws)[0]; cnt = 0; vals = []
    for _ in range(2000):
        s = [list(rng.permutation(w)) for w in ws]; v = burst(s)[0]; vals.append(v); cnt += v >= obs
    print('within-word shuffle: burst count median', np.median(vals), '97.5%', np.percentile(vals, 97.5), 'reach obs', cnt, '/2000')
    # control: plant 2-rune block copies at distance 5 into shuffled words
    det = 0
    for _ in range(200):
        s = [list(rng.permutation(w)) for w in ws]
        for w in s:
            for i in range(len(w) - 6):
                if rng.random() < 0.004: w[i+5] = w[i]; w[i+6] = w[i+1]
        v = burst(s)[0]; det += v >= np.percentile(vals, 99)
    print('control (2-rune block copies at 0.4% per position): detected', det, '/200')

if T == 'B':
    pos = np.arange(len(c)); 
    for nm, f in HALF.items():
        for lo, hi in ((2, 4), (5, 8), (9, 99)):
            idx = [i for i, w in enumerate(ws) if f(i) and lo <= len(w) <= hi]
            h = sum(ws[i][0] == ws[i][-1] for i in idx)
            # null: same spans at every stream offset in the same half, not word aligned
            mask = (img <= 44) if nm == 'A' else (img >= 45) if nm == 'B' else np.ones(len(c), bool)
            nh = nt = 0
            for i in idx:
                L = len(ws[i]); a = c[:len(c)-L+1][mask[:len(c)-L+1]]; b = c[L-1:][mask[:len(c)-L+1]]
                nh += (a == b).mean(); nt += 1
            print(f'{nm} len {lo}-{hi}: first==last {h}/{len(idx)}, expected from same-span stream windows {nh:.1f}')

def classes(m):
    return [sum(w) % m for w in ws]

if T == 'C':
    for m4 in ((0, 2), (1, 3)):
        cl = classes(4)
        for nm, f in HALF.items():
            out = []
            for k in m4:
                h, t = lag5([w for i, w in enumerate(ws) if f(i) and cl[i] == k]); out.append(f'sum%4={k}: {h}/{t}')
            print(nm, ' | '.join(out))
        # label shuffle among same-length words inside the parity class
        par = m4[0] % 2; idx = [i for i in range(len(ws)) if cl[i] % 2 == par]
        def diff(lab):
            a = lag5([ws[i] for i in idx if lab[i] == m4[0]]); b = lag5([ws[i] for i in idx if lab[i] == m4[1]])
            return a[0]/a[1] - b[0]/b[1]
        obs = diff(cl); bylen = collections.defaultdict(list)
        for i in idx: bylen[len(ws[i])].append(i)
        cnt = 0; vals = []
        for _ in range(2000):
            lab = list(cl)
            for L, ii in bylen.items():
                p = rng.permutation(ii)
                for a, b in zip(ii, p): lab[a] = cl[b]
            v = diff(lab); vals.append(v); cnt += abs(v) >= abs(obs)
        print(f'{m4}: diff {obs*1000:.1f} permille, shuffle |diff| >= obs {cnt}/2000, 99% band {np.percentile(np.abs(vals),99)*1000:.1f}')

if T == 'D':
    import importlib.util
    sys.path.insert(0, '/mnt/project-files/lab-architecture'); from bench.pipeline import lp1_plain
    P, _ = lp1_plain(); flat = [x for w in P for x in w]
    F = 0
    fpos = collections.Counter(); allpos = collections.Counter()
    for w in P:
        for j, x in enumerate(w):
            key = ('start' if j == 0 else 'inside', min(len(w), 6), min(j, 5)); allpos[key] += 1
            if x == F: fpos[key] += 1
    nF = sum(fpos.values()); print(f'LP1 plaintext stand-in: {len(flat)} runes, F {nF} ({nF/len(flat)*1000:.1f} per 1000); F at word start {sum(v for k,v in fpos.items() if k[0]=="start")}/{nF}')
    # LP2 doublets
    st = np.r_[0, np.cumsum([len(w) for w in ws])[:-1]]; pin = np.zeros(len(c), int); wl = np.zeros(len(c), int)
    for s, w in zip(st, ws): pin[s:s+len(w)] = np.arange(len(w)); wl[s:s+len(w)] = len(w)
    dbl = [i for i in range(1, len(c)) if c[i] == c[i-1]]
    lp2pos = collections.Counter(); lp2all = collections.Counter()
    for i in range(1, len(c)):
        key = ('start' if pin[i] == 0 else 'inside', min(wl[i], 6), min(pin[i], 5)); lp2all[key] += 1
    for i in dbl: lp2pos[('start' if pin[i] == 0 else 'inside', min(wl[i], 6), min(pin[i], 5))] += 1
    print(f'LP2 doublets {len(dbl)} (per 1000 {len(dbl)/len(c)*1000:.1f}); at word start {sum(v for k,v in lp2pos.items() if k[0]=="start")}/{len(dbl)}; word starts are {sum(v for k,v in lp2all.items() if k[0]=="start")}/{len(c)-1} of positions')
    for nm, f in (('A', lambda i: img[i] <= 44), ('B', lambda i: img[i] >= 45)):
        d = [i for i in dbl if f(i)]; print(f'  half {nm}: doublets {len(d)}, at word start {sum(pin[i]==0 for i in d)}')
    keys = sorted(set(allpos) | set(lp2all))
    pF = {k: (fpos[k] + 0.5) for k in keys}; zF = sum(pF.values())
    pU = {k: (lp2all[k] + 0.5) for k in keys}; zU = sum(pU.values())
    # F model: P(doublet at cell) proportional to (F rate in that cell of LP1) x (LP2 positions in that cell)
    pFm = {k: lp2all[k] * (fpos[k] + 0.5) / (allpos[k] + 1) for k in keys}; zFm = sum(pFm.values())
    llF = sum(lp2pos[k] * math.log(pFm[k] / zFm) for k in keys if lp2pos[k]); llU = sum(lp2pos[k] * math.log(pU[k] / zU) for k in keys if lp2pos[k])
    print(f'log-likelihood of the 86 doublet cells: F-map {llF:.1f}, uniform-coin map {llU:.1f} (difference {llU-llF:.1f} nats in favour of uniform if positive)')
    for k in sorted(keys, key=lambda k: -lp2pos[k])[:8]:
        print('  cell', k, 'LP2 doublets', lp2pos[k], 'of', lp2all[k], 'positions; LP1 F', fpos[k], 'of', allpos[k])
    # what the chain model predicts for the count
    print(f'chain model predicts doublets = plaintext F: about {nF/len(flat)*len(c):.0f} for LP2 length (observed {len(dbl)})')

if T == 'E':
    # stream with one separator position per word boundary; cross-word pairs grouped by spaced distance
    st = np.r_[0, np.cumsum([len(w) for w in ws])[:-1]]; widx = np.zeros(len(c), int)
    for k, (s, w) in enumerate(zip(st, ws)): widx[s:s+len(w)] = k
    sp = np.arange(len(c)) + widx  # spaced position
    for nm, m in (('all', np.ones(len(c), bool)), ('A', img <= 44), ('B', img >= 45)):
        row = []
        for d in range(2, 9):
            h = t = 0
            for gap in range(1, d):  # rune distance; spaced distance = gap + boundaries crossed
                i = np.arange(len(c) - gap); j = i + gap
                ok = (sp[j] - sp[i] == d) & (widx[j] != widx[i]) & m[i] & m[j]
                h += int((c[i][ok] == c[j][ok]).sum()); t += int(ok.sum())
            row.append(f'd{d} {h}/{t}')
        print(nm, 'cross-word equal at spaced distance:', ', '.join(row), f'(1/29 = {1000/29:.1f} permille)')

if T == 'F':
    L = [r for r in csv.DictReader(open(A_ + 'lines.csv'))]
    by = collections.defaultdict(list)
    for r in L:
        if r['y'] != '' and r['img'] != '': by[int(r['img'])].append(float(r['y']))
    sdv = {}
    for im in range(17, 75):
        y = sorted(by.get(im, []))
        if len(y) >= 3: g = np.diff(y); sdv[im - 17] = float(np.std(g))
    irr = {3,4,5,6,7,10,15,21,22,23,27,33,35,36,37,38,39,40,41,42,43,49,50,51,53,54,56,57}
    pages = sorted(sdv); a = [sdv[p] for p in pages if p in irr]; b = [sdv[p] for p in pages if p not in irr]
    obs = np.median(a) - np.median(b)
    vals = []; arr = np.array([sdv[p] for p in pages]); lab = np.array([p in irr for p in pages])
    for _ in range(5000):
        l = rng.permutation(lab); vals.append(np.median(arr[l]) - np.median(arr[~l]))
    print(f'pages with lines: {len(pages)}; median sd of line gaps: their irregular group {np.median(a):.1f} px (n {len(a)}), regular group {np.median(b):.1f} px (n {len(b)}); shuffles reaching diff {sum(v >= obs for v in vals)}/5000')
    top = sorted(pages, key=lambda p: -sdv[p])[:28]
    print('overlap of their 28 irregular pages with our 28 least regular:', len(set(top) & irr))
    print('sd per LP2 page:', {p: round(sdv[p], 1) for p in pages})

if T == 'G':
    v = np.array([int(x) for x in open('/mnt/project-files/math-coverage/data/base60_values.txt').read().split()], float)
    print('values', len(v))
    def nc(x):
        m = x.reshape(16, 16); a = np.corrcoef(m[:, :-1].ravel(), m[:, 1:].ravel())[0, 1]; b = np.corrcoef(m[:-1].ravel(), m[1:].ravel())[0, 1]; return a, b
    oa, ob = nc(v); s = [nc(rng.permutation(v)) for _ in range(5000)]
    sa = np.array([x[0] for x in s]); sb = np.array([x[1] for x in s])
    print(f'16x16: horizontal r {oa:.3f} (shuffles |r|>= {np.mean(np.abs(sa)>=abs(oa))*5000:.0f}/5000), vertical r {ob:.3f} ({np.mean(np.abs(sb)>=abs(ob))*5000:.0f}/5000)')
    # 8x8 RGBA: correlation between neighbouring pixels per channel
    m = v.reshape(8, 8, 4); r = np.corrcoef(m[:, :-1, :].ravel(), m[:, 1:, :].ravel())[0, 1]
    print(f'8x8x4: horizontal pixel r {r:.3f}; channel means {m.mean((0,1)).round(1)}')

if T == 'H':
    C = [r for r in csv.DictReader(open(A_ + 'clauses.csv')) if r['solved'] == 'False']
    cid = [r['clause_gid'] for r in R]; gp = np.array([PR[x] for x in c])
    order = list(collections.OrderedDict.fromkeys(cid)); lens = [cid.count(k) for k in order]
    def count(g):
        s = np.add.reduceat(g, np.r_[0, np.cumsum(lens)[:-1]]); return int(sum(isprime(int(x)) for x in s)), s
    obs, s = count(gp)
    print(f'LP2 clauses {len(lens)}; prime GP sums {obs}; any = 1033: {int((s==1033).sum())}, = 3301: {int((s==3301).sum())}')
    hA = sum(isprime(int(x)) for x, k in zip(s, order) if img[cid.index(k)] <= 44); print(' half A prime', hA, 'of', sum(img[cid.index(k)] <= 44 for k in order))
    k = order[list(s).index(1033)] if 1033 in list(s) else None
    if k is not None:
        ii = [i for i, x in enumerate(cid) if x == k]; print(' clause = 1033: clause_gid', k, 'img', img[ii[0]], 'runes', len(ii), 'words', len(set(wg[i] for i in ii)), 'stream', ii[0], '-', ii[-1])
    eq = 0; vals = []
    for _ in range(2000):
        o, s2 = count(rng.permutation(gp)); vals.append(o); eq += bool(((s2 == 1033) | (s2 == 3301)).any())
    print(f' null: any clause = 1033 or 3301 in {eq}/2000 shuffles')
    print(f'null (runes shuffled, clause lengths kept): median {np.median(vals)}, 99% {np.percentile(vals,99)}, reach obs {sum(v>=obs for v in vals)}/2000')

if T == 'I':
    d = [i for i in range(1, len(c)) if c[i] == c[i-1]]
    s = sum(PR[c[i]] for i in d); print(f'doublets {len(d)}; GP sum of the doubled rune {s} (prime: {isprime(s)}); GP sum over both runes {2*s}')
    print('doubled runes:', collections.Counter(int(c[i]) for i in d).most_common(6))
