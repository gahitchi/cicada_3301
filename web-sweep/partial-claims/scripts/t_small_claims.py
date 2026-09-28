"""Quick direct tests of short, fully specified community claims (2026-09-30)."""
import pclib, random, itertools
P = pclib.lp2_pages(); L = pclib.LAT
def vals(p): return [v for v, _, _ in P[p]]
def show(vs): return ' '.join(L[v] for v in vs)
print('=== K-019 BoredNurse key 2422826321411203 (digits as shifts), claims TRUTH IS INSIDE on p33, DIVINITY on p40, HI on p1')
key = [int(d) for d in '2422826321411203']
for p in (33, 40, 1, 20, 56):
    c = vals(p)[:32]
    for sgn, name in ((-1, 'c-k'), (1, 'c+k')):
        for kk, kn in ((key, 'key'), (key[::-1], 'mirror')):
            out = [(x + sgn * kk[i % 16]) % 29 for i, x in enumerate(c)]
            print(f' p{p} {name} {kn}: {show(out[:24])}')
print()
print('=== K-002 Doro: p0 red runes blocks 5/3/5 with shifts -13,+13,-3,+13,-13')
red = [v for v, _, r in P[0] if r][:13]
print(' red runes', show(red))
k = [-13, 13, -3, 13, -13]
b1 = [(x + d) % 29 for x, d in zip(red[:5], k)]; b3 = [(x + d) % 29 for x, d in zip(red[8:13], k)]
print(' block1 ->', show(b1), '| block3 ->', show(b3))
# null: over the 1,024 keys in {+-3,+-13}^5 applied to both blocks, how often do random block pairs reach the claim's joint score?
def sc(v): return pclib.score(v)
real = min(sc(b1), sc(b3)); print(' real joint score (min of two blocks)', round(real, 3))
keys = list(itertools.product((-13, 13, -3, 3), repeat=5))
def best(a, b): return max(min(sc([(x + d) % 29 for x, d in zip(a, kk)]), sc([(x + d) % 29 for x, d in zip(b, kk)])) for kk in keys)
rb = best(red[:5], red[8:13]); print(' best over all 1,024 keys on the real blocks', round(rb, 3))
rng = random.Random(3); N = 200; hits = 0
for _ in range(N):
    a = [rng.randrange(29) for _ in range(5)]; b = [rng.randrange(29) for _ in range(5)]
    hits += best(a, b) >= real
print(f' P(random block pair reaches the claim score with some key of this family) = {hits}/{N}')
print()
print('=== K-013 Tweqx: p35 apostrophe word PE\'T = IT\'S with shifts (3,2,1); extend the progression to neighbouring runes')
rows = [r for r in pclib.load_rows('LP2') if int(r['img']) - 17 == 35]
v35 = vals(35)
# find the word containing the apostrophe: runes P E T consecutive (13, 18, 16)
for i in range(len(v35) - 2):
    if v35[i:i+3] == [13, 18, 16]:
        for sgn in (-1, 1):
            ks = [3, 2, 1]
            out = [(v35[i+j] + sgn * ks[j]) % 29 for j in range(3)]
            ext = [(v35[i+j] + sgn * (3 - j)) % 29 for j in range(-12, 15) if 0 <= i + j < len(v35)]
            print(f' pos {i} sign {sgn}: word -> {show(out)}; progression 15..-11 around it -> {show(ext)}')
cands = ['ITS', 'HES', 'WED', 'HED', 'ITD', 'SHES', 'THATS']
ap = 0; tot = 0
rng = random.Random(5)
for _ in range(20000):
    c = [rng.randrange(29) for _ in range(3)]
    for w in ('ITS', 'HES', 'WED', 'HED', 'ITD'):
        p = pclib.tr(w)
        for sgn in (1, -1):
            k = [((ci - pi) * sgn) % 29 for ci, pi in zip(c, p)]
            tot += 1; ap += (k[1] - k[0]) % 29 == (k[2] - k[1]) % 29 and (k[1] - k[0]) % 29 in (1, 28)
print(f' chance that some candidate (5 contractions x 2 signs) gives a +-1 progression for a random 3-rune word: {ap/20000:.4f}')
print()
print('=== K-002 null with a word criterion: does some key in {+-3,+-13}^5 make a random 5-rune block start with a common English word of >= 3 runes?')
import re, collections
S = '/tmp/claude-0/-home-claude/9c17c78d-9500-5e36-99de-470020681794/scratchpad'
kjv = collections.Counter(w.lower() for w in re.findall(r'[A-Za-z]+', open(S + '/kjv.txt', errors='ignore').read()))
pref = set()
for w, c in kjv.items():
    if c >= 20:
        for sp in (pclib.tr(w), pclib.tr_digraph(w)):
            if 3 <= len(sp) <= 5: pref.add(tuple(sp))
def starts_word(v):
    return any(tuple(v[:n]) in pref for n in (3, 4, 5))
keys = list(itertools.product((-13, 13, -3, 3), repeat=5))
rng = random.Random(9); N = 2000; one = 0
for _ in range(N):
    a = [rng.randrange(29) for _ in range(5)]
    one += any(starts_word([(x + d) % 29 for x, d in zip(a, kk)]) for kk in keys)
p1 = one / N
print(f' P(one random block) = {p1:.3f}; P(both blocks, same key not required) ~ {p1*p1:.3f}; the claim also needs a shared key: see below')
both = 0
for _ in range(500):
    a = [rng.randrange(29) for _ in range(5)]; b = [rng.randrange(29) for _ in range(5)]
    both += any(starts_word([(x + d) % 29 for x, d in zip(a, kk)]) and starts_word([(x + d) % 29 for x, d in zip(b, kk)]) for kk in keys)
print(f' P(random block pair, one shared key, both start with a word) = {both/500:.3f}')
print(' claim outputs start with a word? block1', starts_word(b1), 'block3', starts_word(b3))
realhits = [kk for kk in keys if starts_word([(x + d) % 29 for x, d in zip(red[:5], kk)]) and starts_word([(x + d) % 29 for x, d in zip(red[8:13], kk)])]
print(' keys in the family that make BOTH real blocks start with a word:', len(realhits), realhits[:5])
