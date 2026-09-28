"""Null test for hill-climbed periodic-key claims (Wulfic MASTER_TRACKER: LP2 p0 key length 113 (also 59, 83, 92), p2 key length 43; community 'Caesar shift per page').
Same climber on the real page and on the page's own runes shuffled (keeps frequencies, destroys order). If the real page does not beat the shuffles, the 'fragments' are what the key freedom buys. Gate: real > max of 20 shuffles (P < 0.05 each; combined with the P<0.01 doctrine we need real above all 100 for a pass)."""
import pclib, random, math, sys, json
import numpy as np
MODEL = sys.argv[2] if len(sys.argv) > 2 else 'letters'
if MODEL == 'letters':
    c3, c2, _ = pclib.model()
    T = np.zeros((29, 29, 29))
    for a in range(29):
        for b in range(29):
            d = c2.get((a, b), 0) + 0.5 * 29
            for c in range(29): T[a, b, c] = math.log((c3.get((a, b, c), 0) + 0.5) / d)
else:  # 'english_digraph' or 'oldenglish_digraph': rebuild the trigram table the same way pclib.multi() does
    kjv = open(pclib.CORPUS, encoding='utf-8', errors='ignore').read(); kjv = kjv[kjv.find('Genesis'):]
    if MODEL == 'english_digraph': seq = pclib.runes_of(kjv, True)
    else:
        txt, on = '', False
        for l in open(pclib.ROOT + '/t37-t40/langs.txt'):
            if l.startswith('#'): on = l.strip() == '#oldenglish'; continue
            if on: txt += ' ' + l
        seq = pclib.runes_of(txt, True)
    T = pclib._tri(seq)

def sc(p): return T[p[:-2], p[1:-1], p[2:]].mean()

def climb(c, L, rng, iters=6):
    c = np.array(c); n = len(c); best = None
    for restart in range(3):
        k = np.array([rng.randrange(29) for _ in range(L)])
        idx = np.arange(n) % L
        p = (c - k[idx]) % 29; s = sc(p)
        for it in range(iters):
            improved = False
            for j in range(L):
                pos = np.where(idx == j)[0]; cur = k[j]; bs, bk = s, cur
                for v in range(29):
                    if v == cur: continue
                    p[pos] = (c[pos] - v) % 29; t = sc(p)
                    if t > bs: bs, bk = t, v
                k[j] = bk; p[pos] = (c[pos] - bk) % 29; 
                if bk != cur: improved = True
                s = bs
            if not improved: break
        if best is None or s > best[0]: best = (s, k.copy(), p.copy())
    return best

P = pclib.lp2_pages()
cases = [(0, 113), (0, 59), (0, 83), (0, 92), (2, 43), (0, 1), (31, 1), (44, 1)]
NS = int(sys.argv[1]) if len(sys.argv) > 1 else 20
res = []
for page, L in cases:
    c = [v for v, _, _ in P[page]]
    rng = random.Random(page * 1000 + L)
    real = climb(c, L, rng)
    nulls = [climb(pclib.shuffled(c, rng), L, rng)[0] for _ in range(NS)]
    r = dict(page=page, L=L, n=len(c), real=round(float(real[0]), 4), null_max=round(float(max(nulls)), 4), null_mean=round(float(np.mean(nulls)), 4),
             rank=int(sum(x >= real[0] for x in nulls)), sample=pclib.lat(real[2][:60]))
    print(json.dumps(r, ensure_ascii=False)); sys.stdout.flush(); res.append(r)
json.dump(res, open('../results/t_periodic_hillclimb_' + MODEL + '.json', 'w'), ensure_ascii=False, indent=1)
