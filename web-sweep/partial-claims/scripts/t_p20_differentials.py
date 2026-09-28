"""C-014 (emmanuel6474 'P20'): DESTROY at u162 and TRUTH at u152 are claimed from plaintext *differentials* (consecutive rune differences), with the absolute
rotation then chosen by a lexicon. How often does a random differential vector match SOME English word of that rune length? (letter-level spelling, 29 runes)
If often, a differential match is not evidence. Lexicon: words_alpha (370k) and a common-word list from the KJV corpus."""
import pclib, re, collections, random
S = '/tmp/claude-0/-home-claude/9c17c78d-9500-5e36-99de-470020681794/scratchpad'
big = set(w.strip().lower() for w in open(S + '/code/gl__TonyChG_liber_primus/data/words_alpha.txt'))
kjv = collections.Counter(w.lower() for w in re.findall(r'[A-Za-z]+', open(S + '/kjv.txt', errors='ignore').read()))
common = set(w for w, c in kjv.items() if c >= 5)
def diffs(vals): return tuple((b - a) % 29 for a, b in zip(vals, vals[1:]))
for name, lex in (('KJV words used >=5 times', common), ('words_alpha 370k', big)):
    by = collections.defaultdict(set)
    for w in lex:
        r = pclib.tr(w)
        if 3 <= len(r) <= 8: by[len(r)].add(diffs(r))
    for L in (4, 6, 7):
        n = len(by[L]); p = n / 29 ** (L - 1)
        print(f'{name}: {L}-rune words, {n} distinct differential patterns -> P(random {L-1}-differential matches a word) = {p:.4g}')
print('DESTROY runes', pclib.tr('DESTROY'), 'diffs', diffs(pclib.tr('DESTROY')), '(claim [24,26,1,17,28,23])')
print('TRUTH   runes', pclib.tr('TRUTH'), 'diffs', diffs(pclib.tr('TRUTH')), '(claim [17,26,1])')
