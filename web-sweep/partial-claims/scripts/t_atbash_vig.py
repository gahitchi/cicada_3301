"""W-009 / K-029 ('53cr37-layer' fandom page): runes -> Atbash -> Vigenere with DANAD or MIDBV. Atbash a = 28 - c, then p = a - k or a + k.
Same page-start scan and random-key null (5-rune keys) as t_numeric_keys, multi-language scorer."""
import pclib, random, json, sys
P = pclib.lp2_pages(); pages = [p for p in P if len(P[p]) >= 60]
SC = lambda v: pclib.score_multi(v)[0]
def scan(k, n=80):
    best = (-9, None)
    for p in pages:
        c = [28 - v for v, _, _ in P[p]][:n]
        for sg in (1, -1):
            s = SC([(x - sg * k[i % len(k)]) % 29 for i, x in enumerate(c)])
            if s > best[0]: best = (s, (p, sg))
    return best
rng = random.Random(33); res = {}
for w in ('DANAD', 'MIDBV'):
    k = pclib.tr(w); real = scan(k); nulls = sorted(scan([rng.randrange(29) for _ in k])[0] for _ in range(150))
    res[w] = dict(key=k, real=round(float(real[0]), 3), where=real[1], null_max=round(float(nulls[-1]), 3), rank=int(sum(x >= real[0] for x in nulls)), n_null=150)
    print(w, res[w])
json.dump(res, open('../results/t_atbash_vig.json', 'w'), indent=1)
