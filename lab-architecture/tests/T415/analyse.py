# T415 analysis (bands, separation, planted echo power). Run from lab-architecture/.
import json, numpy as np, sys
sys.argv = ['x']; exec(open('tests/T415/t415.py').read().split("pw, _ = P.lp1_plain()")[0])
R = json.load(open('tests/T415/T415_raw.json')); V = R['variants']; real = R['real']
band = lambda a: (np.quantile(a, .025), np.quantile(a, .975))
print('== M1 s1-s6 lag12 real %+.3f | M2 s7-s9 %+.3f | M1 halfA s1-s6 %+.3f' % (real['M1_s16'], real['M2_s79'], real['M1_halfA_s16']))
rep = {}
for nm, v in V.items():
    b1, b2, bA = band(v['M1']), band(v['M2']), band(v['M1A'])
    r1 = b1[0] <= real['M1_s16'] <= b1[1]; r2 = b2[0] <= real['M2_s79'] <= b2[1]; rA = bA[0] <= real['M1_halfA_s16'] <= bA[1]
    rep[nm] = (r1, r2)
    print(f"{nm:8s} M1 band {b1[0]:+.3f}..{b1[1]:+.3f} {'IN ' if r1 else 'out'} (draws >= real {sum(np.array(v['M1'])>=real['M1_s16'])}/1000) | halfA {'IN ' if rA else 'out'} | M2 band {b2[0]:+.3f}..{b2[1]:+.3f} {'IN ' if r2 else 'out'} (draws <= real {sum(np.array(v['M2'])<=real['M2_s79'])}/1000)")
print('== separation (share of draws of row outside column band), M1 size')
names = list(V)
for a in names:
    print(f"{a:8s}", ' '.join(f"{np.mean([not (band(V[b]['M1'])[0] <= x <= band(V[b]['M1'])[1]) for x in V[a]['M1']]):.2f}" for b in names))
print('cols:', names)
print('== echo excess vs pipeline (book variant band; all variants listed by median)')
for k in LAGS:
    for h in ('all', 'A', 'B'):
        o, e = real[f'echo{k}_{h}']; meds = [np.median(V[n]['echo'][str(k)][h]) for n in names]
        allv = np.concatenate([V[n]['echo'][str(k)][h] for n in names]); lo, hi = band(allv)
        ge = (allv >= e).sum(); le = (allv <= e).sum()
        print(f"lag {k} {h:3s}: LP2 count {o}, excess {e:+.1f}; pipeline excess median {np.median(allv):+.1f} band {lo:+.1f}..{hi:+.1f}; variant medians {min(meds):+.1f}..{max(meds):+.1f}; pipeline draws >= LP2 {ge}/{len(allv)}, <= LP2 {le}/{len(allv)}")
# planted power: copies at lag k into pipeline-like output (iid key + coin) at LP2 frames
rng2 = np.random.default_rng(4150); pw_, _ = P.lp1_plain(); NW = len(pw_)
def sim():
    s = rng2.integers(NW); flat = np.array([v for i in range(4000) for v in pw_[(s + i) % NW]])[:int(Lw.sum())]
    c, _, _ = cipher.encrypt(flat, cipher.KeySource(keys=rng2.integers(0, 29, 3 * len(flat) + 100)), rng=rng2); return c
print('== planted power (detection = excess outside the pooled pipeline 95% band, in the planted direction)')
for k in LAGS:
    for h, m in (('all', np.ones(NWD, bool)), ('A', HA), ('B', HB)):
        allv = np.concatenate([V[n]['echo'][str(k)][h] for n in names]); lo, hi = band(allv)
        o, e = real[f'echo{k}_{h}']; nplant = int(round(abs(e - np.median(allv)))); sign = 1 if e > np.median(allv) else -1
        hit = 0
        for _ in range(200):
            c = sim().copy(); cand = np.where(m[wid] & (np.arange(len(c)) + k < len(c)))[0]
            cand = cand[wid[cand] == wid[np.minimum(cand + k, len(c) - 1)]]
            if sign > 0:
                for i in rng2.choice(cand, nplant, replace=False): c[i + k] = c[i]
            else:
                eq = cand[c[cand] == c[cand + k]]
                for i in rng2.choice(eq, min(nplant, len(eq)), replace=False): c[i + k] = (c[i + k] + 1 + rng2.integers(27)) % 29
            x = echo_fast(c, k, m)[1]; hit += (x > hi) if sign > 0 else (x < lo)
        print(f"lag {k} {h:3s}: planted {sign*nplant:+d} pairs -> detected {hit}/200")
