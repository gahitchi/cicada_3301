"""Numeric keys named in community claims, as repeating keys on every LP2 page start (same scan as t_keywords.py), multi-language scorer.
W-016 1,4,3,2 (number words of the solved text); K-019/W-006 2422826321411203 and its mirror; W title 'key 4443223213'; mavicmed triangular law (R-046) is in t_small_claims."""
import pclib, random, sys, json
P = pclib.lp2_pages(); pages = [p for p in P if len(P[p]) >= 60]
SC = lambda v: pclib.score_multi(v)[0]
def dec(c, k, mode, fs):
    out, j = [], 0
    for x in c:
        if fs and x == 0: out.append(0); continue
        kk = k[j % len(k)]; j += 1
        out.append((x - kk) % 29 if mode == 0 else (kk - x) % 29)
    return out
def scan(k, n=80):
    best = (-9, None)
    for p in pages:
        c = [v for v, _, _ in P[p]][:n]
        for mode in (0, 1):
            for fs in (False, True):
                s = SC(dec(c, k, mode, fs))
                if s > best[0]: best = (s, (p, mode, fs))
    return best
keys = {'1432': [1, 4, 3, 2], '2422826321411203': [int(d) for d in '2422826321411203'], 'mirror 3021141236282242': [int(d) for d in '3021141236282242'], '4443223213': [int(d) for d in '4443223213']}
rng = random.Random(21); res = {}
for name, k in keys.items():
    real = scan(k)
    # null keys: same length, digits 0-9 (the claims use decimal digits)
    nulls = sorted(scan([rng.randrange(10) for _ in k])[0] for _ in range(150))
    res[name] = dict(key=k, real=round(float(real[0]), 3), where=real[1], null_max=round(float(nulls[-1]), 3), null_median=round(float(nulls[75]), 3), rank=int(sum(x >= real[0] for x in nulls)), n_null=150)
    print(name, res[name]); sys.stdout.flush()
json.dump(res, open('../results/t_numeric_keys.json', 'w'), indent=1)
