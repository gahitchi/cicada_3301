# T417 step A2 (R4 + soft C1) and step B (key sharing between nearby even words). See prereg.md.
import sys, math, numpy as np, csv, collections
sys.path.insert(0, '/mnt/project-files/lab-architecture')
from bench.pipeline import lp1_plain
rng = np.random.default_rng(417)
P, _ = lp1_plain(); NW = 2896; Q = 0.8

def enc_word(p, base, prev):
    out = []
    for j, x in enumerate(p):
        k = base[j % 5] if base is not None else rng.integers(29)
        c = (x + k) % 29
        if c == prev and rng.random() < Q:
            while c == prev: c = (x + rng.integers(29)) % 29
        out.append(int(c)); prev = c
    return out

def build(s=1.0, share=0.0):
    st = rng.integers(len(P)); ws = [P[(st + i) % len(P)] for i in range(NW)]
    ws = [ws[i] for i in rng.permutation(NW)]
    out = []; prev = -1; lastbase = None
    for p in ws:
        m = rng.random() < 0.5; want = 0 if m else 1
        check = rng.random() < s
        for _ in range(500):
            if m:
                base = lastbase if (lastbase is not None and rng.random() < share) else rng.integers(0, 29, 5)
            else: base = None
            c = enc_word(p, base, prev)
            if sum(c) % 2 != want: continue
            if want == 1 and check and any(len(h) == len(c) and h[0] == c[0] and sum(h) % 2 for h in out[-5:]): continue
            break
        if m: lastbase = base
        out.append(c); prev = c[-1]
    return out

def M(ws):
    a = [0, 0, 0, 0]
    for w in ws:
        k = sum(w) % 2
        for i in range(len(w) - 5): a[2*k+1] += 1; a[2*k] += w[i] == w[i+5]
    pp = (a[0]+a[2])/(a[1]+a[3]); z = (a[0]/a[1]-a[2]/a[3])/math.sqrt(pp*(1-pp)*(1/a[1]+1/a[3]))
    par = [sum(w) % 2 for w in ws]; h = t = 0
    for i in range(len(ws)):
        if par[i] != 1: continue
        for j in range(i+1, min(len(ws), i+6)):
            if par[j] == 1 and len(ws[j]) == len(ws[i]): t += 1; h += ws[i][0] == ws[j][0]
    flat = [x for w in ws for x in w]; d = sum(flat[i] == flat[i+1] for i in range(len(flat)-1))
    return z, h, d

def B(ws, near=(1, 5), far=(6, 20)):
    """aligned in-word equality c1[j]==c2[j], j<5, even-even and odd-odd pairs, near vs far."""
    par = [sum(w) % 2 for w in ws]; r = {}
    for cls in (0, 1):
        idx = [i for i in range(len(ws)) if par[i] == cls]
        for nm, (lo, hi) in (('near', near), ('far', far)):
            h = t = 0
            for a in range(len(idx)):
                for b in range(a+1, len(idx)):
                    dd = idx[b] - idx[a]
                    if dd > hi: break
                    if dd < lo: continue
                    w1, w2 = ws[idx[a]], ws[idx[b]]
                    for j in range(min(5, len(w1), len(w2))): t += 1; h += w1[j] == w2[j]
            r[(cls, nm)] = (h, t)
    return r

def bstat(r):  # even near-minus-far rate, in per-mille
    (h1, t1), (h2, t2) = r[(0, 'near')], r[(0, 'far')]
    return 1000*(h1/t1 - h2/t2)

def band(x): return [round(float(np.percentile(x, 2.5)), 2), round(float(np.median(x)), 2), round(float(np.percentile(x, 97.5)), 2)]

if sys.argv[1] == 'A':
    N = int(sys.argv[2]); H = NW//2
    for s in (0.9, 0.95, 1.0):
        rows = [build(s) for _ in range(N)]
        for nm, sl in (('all', slice(None)), ('halfA', slice(0, H)), ('halfB', slice(H, None))):
            m = [M(w[sl]) for w in rows]
            print('s', s, nm, 'z', band([x[0] for x in m]), 'odd shares', band([x[1] for x in m]), 'doublets', band([x[2] for x in m]), flush=True)
else:
    # LP2
    R = [r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['solved'] == 'False' and r['kind'] == 'rune']
    byw = collections.OrderedDict()
    for r in R: byw.setdefault(int(r['word_gid']), []).append(int(r['value']))
    ws = list(byw.values()); H = len(ws)//2
    for nm, part in (('all', ws), ('halfA', ws[:H]), ('halfB', ws[H:])):
        r = B(part); print('LP2', nm, {'%s-%s' % ('even' if k[0] == 0 else 'odd', k[1]): '%d/%d' % v for k, v in r.items()}, 'even near-far permille %.2f' % bstat(r))
    # by in-word position (even and odd, near vs far)
    for cls in (0, 1):
        idx = [i for i in range(len(ws)) if sum(ws[i]) % 2 == cls]
        for nm, (lo, hi) in (('near', (1, 5)), ('far', (6, 20))):
            cnt = [[0, 0] for _ in range(5)]
            for a in range(len(idx)):
                for b in range(a+1, len(idx)):
                    dd = idx[b]-idx[a]
                    if dd > hi: break
                    if dd < lo: continue
                    w1, w2 = ws[idx[a]], ws[idx[b]]
                    for j in range(min(5, len(w1), len(w2))): cnt[j][1] += 1; cnt[j][0] += w1[j] == w2[j]
            print('LP2 by position', 'even' if cls == 0 else 'odd', nm, ['%d/%d' % tuple(c) for c in cnt])
    # null: shuffle word order within parity class
    obs = bstat(B(ws)); par = [sum(w) % 2 for w in ws]; cnt = 0; NS = int(sys.argv[2]); vals = []
    for _ in range(NS):
        w2 = list(ws)
        for cls in (0, 1):
            idx = [i for i in range(len(ws)) if par[i] == cls]; perm = rng.permutation(idx)
            for i, j in zip(idx, perm): w2[i] = ws[j]
        v = bstat(B(w2)); vals.append(v); cnt += v >= obs
    print('null within-class shuffle band', band(vals), 'reach obs', cnt, '/', NS)
    # power: plant key sharing between consecutive repeat-key words
    for share in (0.0, 0.3, 0.6):
        det = 0; vs = []
        for _ in range(int(sys.argv[3])):
            v = bstat(B(build(1.0, share))); vs.append(v); det += v >= np.percentile(vals, 97.5)
        print('planted share', share, 'band', band(vs), 'detected', det, '/', sys.argv[3])
