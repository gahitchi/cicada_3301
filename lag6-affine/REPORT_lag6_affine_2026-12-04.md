# Lag-6 affine rule inside words: c[i+6] = (24 - 2*c[i]) mod 29 (= 27x+24)

4 Dec 2026, user go. Source of the rule: user's archive (their numbers 77/1,267). Our data: atomic/runes.csv, LP2 unsolved img 17-72, words cut at page ends (2,928 words, 1,267 in-word lag-6 pairs: half A img 17-44 678, half B img 45-72 589).
Null: 2,000 shuffles of runes inside each word (word lengths and each word's runes kept). All 812 rules (a 1-28, b 0-28) scored on every shuffle. Run time under 1 min. Scripts here: aff.py (arg = shuffle count), pos.py.

## Results (raw counts)
| | real | shuffle mean (sd) | shuffles reaching real | rank of 27x+24 among 812 |
|---|---|---|---|---|
| whole | 77 | 44.7 (6.5) | 0 of 2,000 | 1st |
| half A | 42 | 25.0 (4.9) | 0 of 2,000 | 1st |
| half B | 35 | 19.7 (4.2) | 0 of 2,000 | 1st |

- Judged among all 812 rules: in 2 of 2,000 shuffles some rule stands out as far as 27x+24 does in LP2.
- Within one half alone, some rule stands out as far in 783 (A) and 593 (B) of 2,000 shuffles, so a single half can't pick the rule by itself. But the same rule comes 1st in both halves independently.
- Runner-ups differ between halves (A: 12x+13; B: 18x+18). Only 27x+24 repeats.
- Not one rune: the hits are spread over the starting runes (no starting rune gives more than 6).
- Not only at word start: the excess shows at every start position (i=0: 32 vs 20.0; i=1: 18 vs 11.9; i=2: 12 vs 6.3; i=4: 7 vs 1.9).

## Lag-6 shortfall
- Lag-6 equality: real 31 vs shuffle mean 37.4. The gap sits in half A (14 vs 20.0); half B shows none (17 vs 17.4).
- The rule can't produce it. 27x+24 maps a rune to itself only at x=8 (3x = 24), so it says nothing about equal pairs. The shortfall stays unexplained.

## Tie to lag-5 echo
- 18 words hold both a lag-5 equal pair and a rule hit (shuffle mean 5.3, 0 of 2,000 reach 18).
- 8 rule hits share a start or end position with a lag-5 equal pair (shuffle mean 2.7, 12 of 2,000 reach 8).
- Caveat: both signals already sit above shuffle level, so some co-occurrence is expected. This null does not separate it. The tie remains open.

## Reading (inference)
In ciphertext terms: c[i+6] + 2*c[i] = 24 (mod 29) more often than chance inside words, in both halves, for one fixed (a, b). An in-word key pattern that repeats with period 5-6 could leave such a trace, but that is a guess. This is structure only; no key search was run.
