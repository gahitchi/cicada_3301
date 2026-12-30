# T416: toy per-word encrypters vs LP2 word-sum parity label. See prereg.md.
import sys, json, numpy as np, math
sys.path.insert(0, '/mnt/project-files/lab-architecture')
from bench.pipeline import lp1_plain
rng = np.random.default_rng(416)
P, _ = lp1_plain()
NW = 2896; Q = 0.8

def words_draw():
    s = rng.integers(len(P)); ws = [P[(s + i) % len(P)] for i in range(NW)]
    return [ws[i] for i in rng.permutation(NW)]

def enc_word(p, period5, prev):
    """encrypt one word; returns cipher list and last rune. doublet coin on stream."""
    base = rng.integers(0, 29, 5); out = []
    for j, x in enumerate(p):
        k = base[j % 5] if period5 else rng.integers(29)
        c = (x + k) % 29
        if c == prev and rng.random() < Q:
            while c == prev:
                c = (x + rng.integers(29)) % 29
        out.append(int(c)); prev = c
    return out

def build(rule):
    ws = words_draw(); out = []; prev = -1; hist = []
    for p in ws:
        if rule == 'R0': m = False
        elif rule == 'R1': m = sum(p) % 2 == 0
        else: m = rng.random() < 0.5
        if rule == 'R3':
            c = enc_word(p, True, prev) if m else enc_word(p, False, prev)
            if m and sum(c) % 2: c = enc_word(p, False, prev)
        elif rule in ('R4', 'R5'):
            want = 0 if m else 1
            for _ in range(200):
                c = enc_word(p, m, prev)
                if sum(c) % 2 != want: continue
                if rule == 'R5' and want == 1 and any(len(h) == len(c) and h[0] == c[0] and sum(h) % 2 for h in hist[-5:]):
                    continue
                break
        else:
            c = enc_word(p, m, prev)
        out.append(c); hist.append(c); prev = c[-1]
    return out

def measures(ws):
    a = [0, 0, 0, 0]
    for w in ws:
        k = sum(w) % 2
        for i in range(len(w) - 5): a[2*k+1] += 1; a[2*k] += w[i] == w[i+5]
    pp = (a[0]+a[2]) / (a[1]+a[3])
    z = (a[0]/a[1]-a[2]/a[3]) / math.sqrt(pp*(1-pp)*(1/a[1]+1/a[3])) if 0 < pp < 1 else 0
    h = t = 0; par = [sum(w) % 2 for w in ws]
    for i in range(len(ws)):
        if par[i] != 1: continue
        for j in range(i+1, min(len(ws), i+6)):
            if par[j] == 1 and len(ws[j]) == len(ws[i]): t += 1; h += ws[i][0] == ws[j][0]
    return a, z, h, t

def summ(ws):
    H = len(ws)//2
    return [measures(ws), measures(ws[:H]), measures(ws[H:])]

N = int(sys.argv[1]) if len(sys.argv) > 1 else 300
res = {}
for rule in ['R0', 'R1', 'R2', 'R3', 'R4', 'R5']:
    rows = [summ(build(rule)) for _ in range(N)]
    res[rule] = [[(r[0], r[1], r[2], r[3]) for r in row] for row in rows]
    def band(x): return [round(float(np.percentile(x, 2.5)), 2), round(float(np.median(x)), 2), round(float(np.percentile(x, 97.5)), 2)]
    for part, nm in enumerate(['all', 'halfA', 'halfB']):
        z = [row[part][1] for row in rows]; sh = [row[part][2] for row in rows]
        ev = [row[part][0][0]/max(1, row[part][0][1]) for row in rows]; od = [row[part][0][2]/max(1, row[part][0][3]) for row in rows]
        print(rule, nm, 'z', band(z), 'z>=3:', sum(x >= 3 for x in z), '/', N, '| oddshares', band(sh), 'pairs~', int(np.median([row[part][3] for row in rows])),
              '| even rate', band(ev), 'odd rate', band(od), flush=True)
json.dump(res, open('/mnt/project-files/lab-architecture/tests/T416/T416_raw.json', 'w'))
