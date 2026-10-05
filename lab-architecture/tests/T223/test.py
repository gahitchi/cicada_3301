"""T223 (own assumption, from the drop-cap / picture-stage alignment): each picture stage is its own message and restarts the SAME
key stream at its red drop cap (optionally shifted by a per-stage constant). Then runes at the same distance from two drop caps share
a key until the skip rule drifts them apart, so c_a+t - c_b+t follows the difference of two English letters (peak at 0).
Statistic: sum over drop-cap pairs and t < W of log(29 P(d)), P = difference of two independent English letters; shift variant:
per pair, best of 29 shifts. Null: same number of random start points (500 draws). Power: plants (shared key restarted at each
drop cap, skip rule, q 0.8) into real LP2."""
import sys, json, itertools, numpy as np; sys.path.insert(0, '/mnt/project-files/lab-architecture')
from bench import data, lm
L2 = data.lp2(); C = L2.c.astype(int); n = len(C); rng = np.random.default_rng(223)
DC = [i for i in range(n) if L2.dropcap[i]]
f = np.bincount(lm.heldout_text(200000, np.random.default_rng(1)), minlength=29) / 200000
PD = np.array([sum(f[a] * f[(a - d) % 29] for a in range(29)) for d in range(29)]); LPD = np.log(29 * PD)
def S(c, starts, W, shift):
    tot = 0.0
    for a, b in itertools.combinations(starts, 2):
        d = (c[a:a + W] - c[b:b + W]) % 29
        tot += max(float(LPD[(d - s) % 29].sum()) for s in range(29)) if shift else float(LPD[d].sum())
    return tot
def plant(shift):
    c = C.copy(); key = rng.integers(0, 29, 600)
    for s in DC:
        o = int(rng.integers(0, 29)) if shift else 0; p = lm.heldout_text(150, rng); last = int(c[s - 1]) if s else -1; j = 0
        for t, x in enumerate(p):
            while True:
                y = (x + key[j] + o) % 29; j += 1
                if y != last or rng.random() > 0.8: break
            if s + t < n: c[s + t] = y
            last = y
    return c
res = {}
for W in (30, 60, 120):
    for shift in (False, True):
        real = S(C, DC, W, shift)
        null = np.array([S(C, sorted(rng.choice(n - W, len(DC), replace=False).tolist()), W, shift) for _ in range(200)])
        pl = [S(plant(shift), DC, W, shift) for _ in range(10)]
        res[f'W{W}_{"shift" if shift else "same"}'] = dict(real=real, z=(real - null.mean()) / null.std(), P=float(np.mean(null >= real)),
                                                          plant_z=(np.mean(pl) - null.mean()) / null.std(), plant_power=float(np.mean(np.array(pl) > np.quantile(null, 0.99))))
        print(W, shift, json.dumps(res[f'W{W}_{"shift" if shift else "same"}']), flush=True)
json.dump(dict(dropcaps=DC, res=res), open('/mnt/project-files/lab-architecture/tests/T223/result.json', 'w'), indent=1)
