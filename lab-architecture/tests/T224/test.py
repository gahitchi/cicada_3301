"""T224 (own assumption, closes T223's undecided variant with one global parameter): every drop-cap stage restarts one shared key,
shifted by a stage-determined amount: o_s = delta * s (stage index s = 0..12, any delta), or o_s = +/- value of the stage's red drop-cap
rune (+ any constant), or o_s = +/- its gematria prime mod 29. Same statistic as T223 with the predicted shift per pair."""
import sys, json, itertools, numpy as np; sys.path.insert(0, '/mnt/project-files/lab-architecture'); sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T223')
from bench import data, lm, gp
L2 = data.lp2(); C = L2.c.astype(int); n = len(C); rng = np.random.default_rng(224)
DC = [i for i in range(n) if L2.dropcap[i]]
f = np.bincount(lm.heldout_text(200000, np.random.default_rng(1)), minlength=29) / 200000
LPD = np.log(29 * np.array([sum(f[a] * f[(a - d) % 29] for a in range(29)) for d in range(29)]))
RULES = {}
for dl in range(29): RULES[f'index*{dl}'] = lambda s, st, dl=dl: dl * s
for sgn in (1, -1):
    RULES[f'dropcap_value*{sgn}'] = lambda s, st, sgn=sgn: sgn * int(C[st])
    RULES[f'dropcap_prime*{sgn}'] = lambda s, st, sgn=sgn: sgn * gp.PRIME[int(C[st])]
def S(c, starts, W, rule):
    o = [RULES[rule](s, st) for s, st in enumerate(starts)]; tot = 0.0
    for (sa, a), (sb, b) in itertools.combinations(enumerate(starts), 2):
        # c_a - c_b = p_a - p_b + (o_a - o_b)
        tot += float(LPD[(c[a:a + W] - c[b:b + W] - (o[sa] - o[sb])) % 29].sum())
    return tot
def best(c, starts, W): return max((S(c, starts, W, r), r) for r in RULES)
def plant(rule):
    c = C.copy(); key = rng.integers(0, 29, 800)
    for s, st in enumerate(DC):
        o = RULES[rule](s, st) if not rule.startswith('dropcap') else RULES[rule](s, st)
        p = lm.heldout_text(150, rng); last = int(c[st - 1]); j = 0
        for t, x in enumerate(p):
            while True:
                y = (x + key[j] + o) % 29; j += 1
                if y != last or rng.random() > 0.8: break
            if t == 0 and rule.startswith('dropcap'): pass
            c[st + t] = y; last = y
    return c
res = {}
for W in (30, 60, 120):
    real = best(C, DC, W)
    null = np.array([best(C, sorted(rng.choice(n - W, len(DC), replace=False).tolist()), W)[0] for _ in range(150)])
    pls = []
    for rule in ('index*7', 'index*20'):
        pls.append(best(plant(rule), DC, W))
    res[W] = dict(real=real, z=(real[0] - null.mean()) / null.std(), P=float(np.mean(null >= real[0])),
                  plants=[(round((p[0] - null.mean()) / null.std(), 1), p[1]) for p in pls])
    print(W, json.dumps(res[W]), flush=True)
json.dump(res, open('/mnt/project-files/lab-architecture/tests/T224/result.json', 'w'), indent=1)
