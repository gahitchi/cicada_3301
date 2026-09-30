"""T89: do the other apostrophe words of unsolved LP2 admit a contraction with a +-1 step key progression (the p35 IT'S pattern)?"""
import json, itertools, random, numpy as np
RUNES = "ᚠᚢᚦᚩᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛟᛞᚪᚫᚣᛡᛠ"; IDX = {r: i for i, r in enumerate(RUNES)}
L1 = {'F':0,'U':1,'V':1,'O':3,'R':4,'C':5,'K':5,'G':6,'W':7,'H':8,'N':9,'I':10,'J':11,'P':13,'X':14,'S':15,'Z':15,'T':16,'B':17,'E':18,'M':19,'L':20,'D':23,'A':24,'Y':26}
L2 = {'TH':2,'EO':12,'NG':21,'OE':22,'AE':25,'IA':27,'IO':27,'EA':28}
def spellings(w):
    if not w: return [[]]
    out = [[L1[w[0]]] + r for r in spellings(w[1:])]
    if w[:2] in L2: out += [[L2[w[:2]]] + r for r in spellings(w[2:])]
    return out
CAND = {(2, 1): ["IT'S", "HE'S", "HE'D", "WE'D", "IT'D"],
        (3, 1): ["DON'T", "CAN'T", "WON'T", "ISN'T", "AIN'T", "SHE'S", "SHE'D", "WHO'S", "HOW'S", "YOU'D", "WHO'D", "LET'S", "ONE'S", "THAT'S", "WHAT'S", "HERE'S"]}
def cand_runes(shape):
    out = []
    for w in CAND[shape]:
        a, b = w.split("'")
        for sa in spellings(a):
            for sb in spellings(b):
                if (len(sa), len(sb)) == shape: out.append((w, sa + sb))
    return out
def prog_hits(c, shape):
    hits = []
    for w, p in cand_runes(shape):
        for sg in (1, -1):
            k = [((ci - pi) * sg) % 29 for ci, pi in zip(c, p)]
            d = {(k[j + 1] - k[j]) % 29 for j in range(len(k) - 1)}
            if len(d) == 1 and d <= {1, 28}: hits.append((w, sg, k))
    return hits
WORDS = {'img21 (page 19)': ('ᛗᛉᛁ', 'ᚹ'), 'img38 (page 36)': ('ᚫᚩ', 'ᚣ'), 'img58 (page 56)': ('ᛉᛚᛄ', 'ᚳ'), 'img52 IT\'S (page 50, discovery)': ('ᛈᛖ', 'ᛏ')}
rnd = random.Random(89); out = {}
chance = {}
for shape in CAND:
    n = 20000; chance[shape] = sum(bool(prog_hits([rnd.randrange(29) for _ in range(sum(shape))], shape)) for _ in range(n)) / n
res = []
for name, (a, b) in WORDS.items():
    c = [IDX[x] for x in a + b]; shape = (len(a), len(b)); hh = prog_hits(c, shape)
    out[name] = dict(shape=shape, chance=chance[shape], hits=hh)
    if 'discovery' not in name: res.append((bool(hh), chance[shape]))
k = sum(h for h, _ in res); ps = [p for _, p in res]
# P(at least k hits) for independent Bernoulli(ps)
P = sum(np.prod([ps[i] if s[i] else 1 - ps[i] for i in range(3)]) for s in itertools.product([0, 1], repeat=3) if sum(s) >= k)
out['T89'] = dict(hits=k, of=3, P=float(P)); print(json.dumps(out, indent=1, default=str))
json.dump(out, open('../results/t89_apostrophes.json', 'w'), indent=1, default=str)
