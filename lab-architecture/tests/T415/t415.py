# T415 pipeline null for step 12 + in-word echo profile (see prereg.md). Run from lab-architecture/.
import sys, csv, collections, time, json, numpy as np
sys.path.insert(0, '.')
from bench import pipeline as P, cipher
t0 = time.time(); rng = np.random.default_rng(415)
A = '/mnt/project-files/atomic/'
W = collections.OrderedDict()
for r in csv.DictReader(open(A + 'runes.csv')):
    if r['kind'] == 'rune' and 17 <= int(r['img']) <= 72:
        W.setdefault(r['word_gid'], [int(r['img']), []])[1].append(int(r['value']))
img = np.array([v[0] for v in W.values()]); LPw = [v[1] for v in W.values()]
Lw = np.array([len(w) for w in LPw], float)
S16 = img <= 49; S79 = img >= 50; HA = img <= 44; HB = img >= 45
n16, n79, nA16 = S16.sum(), S79.sum(), (HA & S16).sum()

def lag(x, k):
    z = (x - x.mean()) / x.std(); return float(np.mean(z[:-k] * z[k:]))

def echo(words, k):
    obs = 0; exp = 0.0
    for w in words:
        L = len(w)
        if L <= k: continue
        a = np.asarray(w); obs += int((a[:-k] == a[k:]).sum())
        c = np.bincount(a, minlength=29); exp += (L - k) * (c * (c - 1)).sum() / (L * (L - 1))
    return obs, obs - exp

LAGS = (4, 5, 6, 7)
LI = Lw.astype(int); NWD = len(LI); wid = np.repeat(np.arange(NWD), LI); st = np.concatenate([[0], np.cumsum(LI)[:-1]])
def echo_fast(c, k, wm):
    """c flat cipher over LP2 frames; wm boolean word mask. Returns (obs, excess)."""
    i = np.arange(len(c) - k); ok = wid[i] == wid[i + k]; ok &= wm[wid[i]]
    obs = int((c[i][ok] == c[i + k][ok]).sum())
    h = np.zeros(NWD * 29); np.add.at(h, wid * 29 + c, 1); h = h.reshape(NWD, 29)
    cc = (h * (h - 1)).sum(1); L = LI.astype(float); g = (L > k) & wm
    exp = ((L[g] - k) * cc[g] / (L[g] * (L[g] - 1))).sum()
    return obs, obs - exp
real = {'M1_s16': lag(Lw[S16], 12), 'M2_s79': lag(Lw[S79], 12), 'M1_halfA_s16': lag(Lw[HA & S16], 12),
        'M1_img45_49': lag(Lw[HB & S16], 12)}
for k in LAGS:
    for nm, m in (('all', np.ones(len(LPw), bool)), ('A', HA), ('B', HB)):
        o, e = echo([w for w, s in zip(LPw, m) if s], k); real[f'echo{k}_{nm}'] = (o, round(e, 1))
cr = np.array([v for w in LPw for v in w])
for k in LAGS: assert abs(echo_fast(cr, k, np.ones(NWD, bool))[1] - real[f'echo{k}_all'][1]) < 0.2
print('LP2 real:', real)

pw, _ = P.lp1_plain(); NW = len(pw)
def stand_in(n):
    s = rng.integers(NW); return [pw[(s + i) % NW] for i in range(n)]
V = [('none', 'none', 12), ('book', 'book', 12)] + [(f'fixed{b}', 'fixed12', b) for b in (2, 3, 4, 6, 12)] + \
    [(f'new{b}', 'perblock', b) for b in (2, 3, 4, 6, 12)]
out = {'real': real, 'variants': {}}
D1 = 1000; D2 = 500
for nm, mode, b in V:
    m1, m2, mA = [], [], []
    for _ in range(D1):
        ws = P.reorder(stand_in(len(LPw)), mode, rng, b); L = np.array([len(w) for w in ws], float)
        m1.append(lag(L[:n16], 12)); m2.append(lag(L[n16:], 12)); mA.append(lag(L[:nA16], 12))
    ech = {k: {'all': [], 'A': [], 'B': []} for k in LAGS}
    for _ in range(D2):
        ws = P.reorder(stand_in(len(LPw)), mode, rng, b)
        flat = np.array([v for w in ws for v in w])[:int(Lw.sum())]
        if len(flat) < Lw.sum():
            flat = np.concatenate([flat, np.array([v for w in stand_in(len(LPw)) for v in w])])[:int(Lw.sum())]
        c, _, _ = cipher.encrypt(flat, cipher.KeySource(keys=rng.integers(0, 29, 3 * len(flat) + 100)), coin='independent', q=0.8, rng=rng)
        for k in LAGS:
            for hn, m in (('all', np.ones(NWD, bool)), ('A', HA), ('B', HB)):
                ech[k][hn].append(echo_fast(c, k, m)[1])
    out['variants'][nm] = {'M1': m1, 'M2': m2, 'M1A': mA, 'echo': ech}
    print(nm, f'M1 med {np.median(m1):+.3f} M2 med {np.median(m2):+.3f}', f'{time.time()-t0:.0f}s', flush=True)
json.dump(out, open('tests/T415/T415_raw.json', 'w'))
print('done', round(time.time() - t0))
