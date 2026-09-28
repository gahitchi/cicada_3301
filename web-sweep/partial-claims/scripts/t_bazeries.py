"""F-007 (solver3301, 2023): LP2 p0-2 transliterated (Anglo-Saxon futhorc) + Bazeries cipher, key 'liber primus' -> 'congratulations you have found the first key...'.
The author says the plaintext came from ChatGPT. Test that needs no reconstruction of their tool: every Bazeries variant is a monoalphabetic substitution
followed by a transposition, so the sorted letter-frequency profile of ciphertext and plaintext must be identical. Compare the profile of p0-2 (Latin
transliteration) with the claimed plaintext and with English."""
import pclib, collections, random, math
P = pclib.lp2_pages()
txt = ''.join(pclib.LAT[v] for p in (0, 1, 2) for v, _, _ in P[p]).upper()
claim = "congratulationsyouhavefoundthefirstkeythekeytocicadaisliberprimusoneoffivebooksconstructedtoformacompletework".upper()
def ioc(s):
    c = collections.Counter(s); n = len(s); return sum(v*(v-1) for v in c.values()) / (n*(n-1)) * 26
def prof(s, k=10):
    c = collections.Counter(s); n = len(s); return [round(v/n, 3) for _, v in c.most_common(k)]
print('p0-2 transliteration letters', len(txt), 'IoC(x26)', round(ioc(txt), 3), 'top freqs', prof(txt))
print('claimed plaintext letters', len(claim), 'IoC(x26)', round(ioc(claim), 3), 'top freqs', prof(claim))
# null: random windows of the transliteration of the same length as the claim -> how often IoC >= claim's
rng = random.Random(7); hits = 0; N = 10000
for _ in range(N):
    i = rng.randrange(len(txt) - len(claim)); hits += ioc(txt[i:i+len(claim)]) >= ioc(claim)
print('P(window of LP2 p0-2 has IoC >= claim) =', hits / N)

# Stronger: Bazeries transposition only reverses short groups (group sizes = digits of the number key, <= 9),
# so the first n plaintext letters come from the first n +- 9 cipher letters, and a substitution maps counts one-to-one.
# Compare sorted count profiles of the cipher prefix and the claim; a substitution needs the same multiset of counts.
cl = sorted(collections.Counter(claim).values(), reverse=True)
best = None
for n in range(len(claim) - 9, len(claim) + 10):
    for start in (0,):
        cp = sorted(collections.Counter(txt[start:start+n]).values(), reverse=True)
        # L1 distance between count profiles after padding
        m = max(len(cp), len(cl)); a = cp + [0]*(m-len(cp)); b = cl + [0]*(m-len(cl))
        d = sum(abs(x-y) for x, y in zip(a, b))
        if best is None or d < best[0]: best = (d, n, cp)
print('claim count profile   ', cl)
print('closest cipher prefix ', best[2], 'n =', best[1], 'L1 distance', best[0])
print('distinct letters: claim', len(cl), 'cipher prefix', len(best[2]))
print('distinct letters in cipher prefix of 118 letters:', len(set(txt[:118])), sorted(set(txt[:118])))
print('distinct letters in the whole 905-letter transliteration:', len(set(txt)))
print('VERDICT: a substitution cannot turn', len(set(txt[:118])), 'distinct cipher letters into the claim\'s', len(set(claim)), '-> the claimed plaintext cannot come from p0-2 by any Bazeries variant (author: text produced by ChatGPT).')
