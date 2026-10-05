"""Batch 1 of the statements lane. (a) 'journey deep within and you will arrive outside', 'going within ... emerge':
centre-out and outside-in word reorders, read by adjacent word-length MI against LP2's own random reorders;
(b) the same statements as a layout mirror about the book's centre; (c) what sits at LP2's middles;
(d) 'the primes are sacred': which LP2 section counts are prime. Raw counts only."""
import sys, math, random, json, collections
sys.path.insert(0, '/mnt/project-files/solved-template/statements/scripts')
from lib import load, SECS
W = load(); rng = random.Random(3301)
def mi(units):
    pairs = collections.Counter(); a = collections.Counter(); b = collections.Counter(); n = 0
    for u in units:
        L = [min(x, 10) for x in u]
        for x, y in zip(L, L[1:]): pairs[(x, y)] += 1; a[x] += 1; b[y] += 1; n += 1
    return sum(c/n*math.log(c*n/(a[x]*b[y])) for (x, y), c in pairs.items())
def centre_out(n, first=+1):
    c = n//2; out = [c]
    for k in range(1, n):
        for s in (first, -first):
            j = c + s*k
            if 0 <= j < n and len(out) < n and j not in out[-2:]: out.append(j)
    seen = set(); o = []
    for j in out:
        if j not in seen: seen.add(j); o.append(j)
    return o
def outside_in(n): return [ (k//2 if k % 2 == 0 else n-1-k//2) for k in range(n)]
def inverse(p):
    q = [0]*len(p)
    for i, j in enumerate(p): q[j] = i
    return q
ORDERS = {'centre-out +': lambda n: centre_out(n, 1), 'centre-out -': lambda n: centre_out(n, -1),
          'outside-in': outside_in}
def units(words, level):
    key = {'book': lambda w: 0, 'section': lambda w: w['sec'], 'page': lambda w: w['img'], 'sentence': lambda w: w['sent']}[level]
    d = collections.OrderedDict()
    for w in words: d.setdefault(key(w), []).append(w['length'])
    return list(d.values())
res = {}
print("(a) adjacent word-length MI (nats). LP2 as printed, each reorder (and its inverse), 200 random reorders at the same level")
for part, ws in (('A', [w for w in W if w['half'] == 'A']), ('B', [w for w in W if w['half'] == 'B'])):
    for level in ('book', 'section', 'page', 'sentence'):
        U = units(ws, level); base = mi(U)
        rnd = []
        for _ in range(200):
            rnd.append(mi([rng.sample(u, len(u)) for u in U]))
        row = {'printed': round(base, 4), 'random_min': round(min(rnd), 4), 'random_max': round(max(rnd), 4)}
        for name, f in ORDERS.items():
            for inv in (False, True):
                v = mi([[u[j] for j in (inverse(f(len(u))) if inv else f(len(u)))] for u in U])
                row[name + (' inv' if inv else '')] = round(v, 4)
        res[f'{part}/{level}'] = row
        print(f"  half {part} {level:8s}", row)
# (b) layout mirror about a centre c (img numbers 17-72)
EV = {'opening': [17,20,25,32,40,44,50,57,71], 'last page': [19,24,31,39,43,49,56,70,72],
      'comma': [22,28,37,55,63], 'number block': [27,32,53,54,55,66,67,68], 'mid-page red heading': [20,23,50,56],
      'red page end': [24,70], 'dot figure': [24,40,50,56], 'bare page': [33,34,35,36,37,38,45,46,47,48],
      'tick or digit line': [21,24,27,38,39,52,53,54,55,57,58,59,60,70]}
print("\n(b) mirror pairs (e, 2c-e) of the same kind; c = 44.5 is the book centre (img 17-72)")
mir = {}
for c2 in range(60, 121):          # 2c from 60 to 120 -> c 30.0 .. 60.0
    tot = 0; per = {}
    for k, ev in EV.items():
        s = set(ev); m = sorted({tuple(sorted((e, c2-e))) for e in ev if (c2-e) in s and c2-e != e})
        per[k] = m; tot += len(m)
    mir[c2/2] = (tot, per)
for c in (44.5,):
    print("  c 44.5 pairs:", mir[c][0], {k: v for k, v in mir[c][1].items() if v})
ranked = sorted(mir.items(), key=lambda kv: -kv[1][0])
print("  most pairs at:", [(c, t) for c, (t, _) in ranked[:6]])
print("  c 44.5 rank among 61 centres:", 1+[c for c, _ in ranked].index(44.5))
# (c) middles
print("\n(c) middles")
R = [(w['img'], w['line'], w['sec'], w['gid'], w['sent']) for w in W for _ in range(w['length'])]
n = len(R)
print("  middle runes", n//2, n//2+1, "->", R[n//2-1], R[n//2])
print("  middle word", len(W)//2, "->", (W[len(W)//2-1]['img'], W[len(W)//2-1]['line']), (W[len(W)//2]['img'], W[len(W)//2]['line']))
sents = sorted({w['sent'] for w in W}); ms = sents[len(sents)//2]
print("  middle sentence", len(sents)//2, "starts on img", min(w['img'] for w in W if w['sent'] == ms))
for s, a, b, k in SECS:
    rs = [r for r in R if r[2] == s]
    print(f"  s{s} ({k}) middle rune -> img {rs[len(rs)//2][0]} line {rs[len(rs)//2][1]}")
# (d) prime counts per section
def isp(x): return x > 1 and all(x % d for d in range(2, int(x**0.5)+1))
print("\n(d) section counts, prime marked *")
lines = collections.defaultdict(set)
for w in W: lines[w['sec']].add((w['img'], w['line']))
for s, a, b, k in SECS:
    ws = [w for w in W if w['sec'] == s]
    cnt = {'runes': sum(w['length'] for w in ws), 'words': len(ws), 'sentences': len({w['sent'] for w in ws}),
           'lines': len(lines[s]), 'pages': b-a+1}
    print(f"  s{s} {k} img {a}-{b}:", '  '.join(f"{kk} {v}{'*' if isp(v) else ''}" for kk, v in cnt.items()))
json.dump({'a': res, 'b': {str(c): [t, per] for c, (t, per) in mir.items()}}, open('/mnt/project-files/solved-template/statements/batch1.json', 'w'))
