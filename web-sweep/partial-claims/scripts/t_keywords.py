"""Keywords named in community claims, as Vigenere keys on every LP2 page start (and on the red heading where the claim names one).
Modes: p = c - k and p = k - c; key advances on every rune, or LP1-style (a cipher F is a literal F and does not consume key).
Scored with the letter trigram model; null = 2,000 random keywords of the same length through the same scan. Pass: real best above every null (P < 0.0005)."""
import pclib, random, sys, json
SC = (lambda v: pclib.score_multi(v)[0]) if 'multi' in sys.argv else pclib.score
TAG = '_multi' if 'multi' in sys.argv else ''
P = pclib.lp2_pages()
pages = [p for p in P if len(P[p]) >= 60]
def dec(c, k, mode, fskip):
    out, j = [], 0
    for x in c:
        if fskip and x == 0: out.append(0); continue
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
claims = {'ESSENCE': 'K-031 Noctural23', 'ECNESSE': 'K-031 reversed', 'CASSIOPEIA': 'K-033 / R-004 7he5haman', 'INTUS': 'K-003 Birdie (p0 red)',
          'GENOME': 'R-006 mayfly anagram', 'LIBERPRIMUS': 'F-007 solver3301 key phrase', 'DEADTREE': 'R-011', 'FIVEDOTS': 'R-011', 'MAYFLY': 'R-011'}
rng = random.Random(11); res = {}
items = [(w, src, pclib.tr(w)) for w, src in claims.items()] + [(w + '(digraph)', src, pclib.tr_digraph(w)) for w, src in claims.items() if pclib.tr_digraph(w) != pclib.tr(w)]
for w, src, k in items:
    real = scan(k)
    nulls = sorted(scan([rng.randrange(29) for _ in k])[0] for _ in range(int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 300))
    rank = int(sum(x >= real[0] for x in nulls))
    res[w] = dict(source=src, key=k, real=round(float(real[0]), 3), where=real[1], null_max=round(float(nulls[-1]), 3), null_median=round(float(nulls[len(nulls)//2]), 3), n_null=len(nulls), rank=rank)
    print(w, res[w]); sys.stdout.flush()
json.dump(res, open('../results/t_keywords' + TAG + '.json', 'w'), indent=1)
