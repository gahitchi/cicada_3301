"""T181 (2026-10-02): does the picture on an LP2 heading page key that page's red heading, as LP1 sections were keyed by one word?
Vigenere (p = c -/+ key, every key offset) and Atbash+shift (LP1 'simple' family) on each red heading; score = share of heading runes in dictionary words.
Null: the same search with random dictionary words as keys (same count of keys per page)."""
import sys, json, re, glob, random, collections, numpy as np
sys.path.insert(0, '/mnt/project-files/cicada-puzzles/scripts'); import gp as G
LAT = ["F","U","TH","O","R","C","G","W","H","N","I","J","EO","P","X","S","T","B","E","M","L","NG","OE","D","A","AE","Y","IA","EA"]; L2I = {l: i for i, l in enumerate(LAT)}
RUNES = "ᚠᚢᚦᚩᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛟᛞᚪᚫᚣᛡᛠ"; R2I = {r: i for i, r in enumerate(RUNES)}
def rv(w):
    rs = ['IA' if r == 'IO' else ('NG' if r == 'ING' else r) for r in G.runes(w)]
    return tuple(L2I[r] for r in rs if r in L2I)
txt = ' '.join(open(f, errors='ignore').read() for f in glob.glob('/mnt/project-files/directions/sources/*.txt'))
cnt = collections.Counter(re.findall(r"[A-Z]+", txt.upper()))
DICT = set(); WL = []
for w, c in cnt.items():
    if c >= 3 or len(w) <= 3 and c >= 2:
        v = rv(w)
        if v: DICT.add(v); WL.append(w)
spans = json.load(open('/mnt/project-files/atomic/derived/lp2_red_spans.json'))
H = collections.OrderedDict()
for s in spans: H.setdefault((s['page'], s['line']), []).append(tuple(R2I[r] for r in s['runes']))
MOTIF = {15: 'CROSS CROSSES CRUCIFIX ORTHODOX PATRIARCHAL', 18: 'SPIRAL SPIRALS SCROLL FERN TENDRIL VINE', 21: 'SPIRAL SPIRALS SCROLL FERN TENDRIL VINE',
         23: 'TREE TREES DEADTREE BRANCH ROOTS', 30: 'INFINITY LEMNISCATE EIGHT GRID SQUARE', 38: 'DOTS FIVEDOTS FIVE POINTS STARS', 42: 'WING WINGS CICADA FLIGHT FEATHER',
         48: 'CUNEIFORM BABYLON SUMER WEDGE NUMBERS', 54: 'CUNEIFORM BABYLON SUMER WEDGE THREEDOTS', 55: 'VINE VINES ROOTS TREE SPIRAL', 68: 'CICADA VINE VINES ROOTS WINGS'}
def score(words):
    n = sum(len(w) for w in words); return sum(len(w) for w in words if w in DICT) / n
def best_for(words, key):
    k = rv(key); L = len(k); flat = [x for w in words for x in w]; best = 0
    for sign in (1, -1):
        for off in range(L):
            out = []; i = 0
            for w in words:
                out.append(tuple((c - sign * k[(i + j + off) % L]) % 29 for j, c in enumerate(w))); i += len(w)
            best = max(best, score(out))
    return best
def simple_best(words):
    b = 0
    for atb in (0, 1):
        for sh in range(29):
            out = [tuple(((28 - c) if atb else c) - sh) for w in words for c in [None]] if False else [tuple((((28 - c) if atb else c) - sh) % 29 for c in w) for w in words]
            b = max(b, score(out))
    return b
rng = random.Random(181); res = []; Ptot = []
for (pg, ln), words in H.items():
    if pg not in MOTIF: continue
    keys = MOTIF[pg].split(); real = max(best_for(words, k) for k in keys)
    nullv = [max(best_for(words, rng.choice(WL)) for _ in keys) for _ in range(300)]
    p = (1 + sum(v >= real for v in nullv)) / 301
    res.append(dict(page=pg, img=pg + 2, line=ln, lengths=[len(w) for w in words], real=round(real, 3), null_mean=round(float(np.mean(nullv)), 3), p=round(p, 3),
                    simple=round(simple_best(words), 3)))
    print(res[-1], flush=True); Ptot.append(p)
print('Fisher-like: min p %.3f over %d headings; count p<0.05: %d' % (min(Ptot), len(Ptot), sum(p < 0.05 for p in Ptot)))
# control: plant heading = Vigenere(real English words) with a picture key; must reach high score
ok = 0
for t in range(10):
    ws = [rv(rng.choice(WL)) for _ in range(3)]; key = rng.choice(MOTIF[42].split()); k = rv(key); i = 0; ct = []
    for w in ws: ct.append(tuple((x + k[(i + j) % len(k)]) % 29 for j, x in enumerate(w))); i += len(w)
    ok += best_for(ct, key) == 1.0
print('controls', ok, '/10'); json.dump(res, open('/mnt/project-files/image-key/results/t181.json', 'w'), indent=1)
