# T282 pre-registered sacred list (built from Cicada's own material, fixed 13 Oct 2026 before any T281/T282 LP2 number was read)
RUNES = ['F','U','TH','O','R','C','G','W','H','N','I','J','EO','P','X','S','T','B','E','M','L','NG','OE','D','A','AE','Y','IA','EA']
GP = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109]
def runes(word):
    w = word.upper().replace('V', 'U').replace('K', 'C').replace('Q', 'CW').replace('Z', 'S'); out = []; k = 0
    while k < len(w):
        if not w[k].isalpha(): k += 1; continue
        for L in (3, 2, 1):
            t = w[k:k + L]; t = 'NG' if t == 'ING' else t
            if t in RUNES and (L > 1 or True): out.append(RUNES.index(t)); k += L if w[k:k+L] != 'ING' else 3; break
        else: raise ValueError(w[k:])
    return out
def gpsum(word): return sum(GP[i] for i in runes(word))
KEYWORDS = ['DIVINITY', 'CIRCUMFERENCE']                      # solved LP1 keys
HEADINGS = ['A WARNING', 'WELCOME', 'SOME WISDOM', 'KOAN', 'AN INSTRUCTION', 'THE LOSS OF DIVINITY', 'AN END', 'PARABLE', 'INTUS']  # LP1 red headings
SACRED = {}
for p in GP: SACRED[f'gp{p}'] = p                              # the 29 rune values (primes 2-109; includes 13, 17, 29)
SACRED.update({'3301': 3301, '1033': 1033, 'phi(3301)': 3300, 'phi(1033)': 1032, 'phi(29)': 28,
               'sig 7A35090F': 0x7A35090F})                     # Cicada numbers, totients, signing key id
for w in KEYWORDS + HEADINGS: SACRED[f'gp({w})'] = gpsum(w)
for w in KEYWORDS: SACRED[f'len({w})'] = len(runes(w))
POSTHOC = {f'run{x}': x for x in (729, 1145, 1729, 1903, 1021, 1433, 1680, 3008, 308)}   # flagged, separate pass, not gate-eligible
NATURE = ['golden', 'pi', 'e']                                  # frac(i*a) orders (user: nature's constants)
KEYS = KEYWORDS + HEADINGS                                      # keyed columnar keys
if __name__ == '__main__':
    for k, v in SACRED.items(): print(k, v)
