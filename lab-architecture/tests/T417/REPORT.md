# T417: the first-rune avoidance rule, and key sharing between nearby even words (23 Dec 2026)

Prereg: prereg.md (written before any run). Scripts: stepA1.py (LP2 map), t417.py (A = toy rule, B = key sharing). Outputs: stepA1_output.txt, stepA2_output.txt, stepB_output.txt. Total run time about 2 min.
ASSUMPTIONS (toy only): LP1 plaintext stand-in, book-wide shuffle, uniform key, coin q 0.8, T416 R4 parity flag, period-5 key in even words.
Family: 6 + 3 + 2 = 11 cells, as frozen. Nothing added after the run except a per-position breakdown of B (descriptive).

## A1: where the avoidance lives (LP2, pairs <=5 words apart; shares / pairs, expected pairs/29)
| Pairs | All | Half A | Half B |
|---|---|---|---|
| odd-odd, equal length | **2/529 (18.2)** | 1/284 (9.8) | 1/245 (8.4) |
| odd-odd, unequal length | 98/3144 (108.4) | 57/1612 (55.6) | 41/1527 (52.7) |
| odd-even, equal length | 38/1033 (35.6) | 9/469 (16.2) | 29/564 (19.4) |
| even-even, equal length | 24/543 (18.7) | 8/281 (9.7) | 16/260 (9.0) |
| odd-odd equal, word starts 1-24 runes apart | 2/548 (18.9) | 1/302 | 1/246 |
| odd-odd equal, 25-48 runes apart | 23/603 (20.8) | 14/303 | 9/298 |
By word distance (odd-odd equal): 0/110, 2/100, 0/114, 0/93, 0/112 for 1-5, then 4/104, 7/107, 3/119 for 6-8.
So only C1 survives: an odd word avoids the first rune of an odd word of the SAME length among the previous five. Other pairings are ordinary. Words-vs-runes window (C4) cannot be told apart (the two windows nearly coincide).

## A2: C1 in the toy (R4 + C1 applied with probability s; 300 draws)
| s | M1 z band (LP2 4.21) | odd shares (LP2 2) | doublets (LP2 86) |
|---|---|---|---|
| 0.90 | 1.74..5.11 in | 0..5 in (halves 0..3, LP2 1 and 1: in) | 62..99 in |
| 0.95 | 1.56..5.16 in | 0..4 in (halves 0..2: in) | 64..99 in |
| 1.00 | 1.65..4.93 in | 0..0 OUT | 63..98 in |
A slightly leaky C1 (applied to about 9 in 10 odd words) fits all three numbers and both halves; an always-on check gives 0, not 2.

## B: do nearby even words share their key?
Aligned equality c1[j] == c2[j] over the first 5 in-word positions, same-parity word pairs 1-5 words apart (near) vs 6-20 apart (far).
- LP2 even: near 471/11,306 vs far 1,145/33,264, near minus far **+7.2 per mille**; half A +7.0, half B +7.6.
- LP2 odd: near 375/11,286 vs far 1,166/33,438 (near slightly LOWER, the first-rune avoidance).
- Null (word order shuffled within each parity class, 1,000 shuffles): band -3.7..+4.1, **0 of 1,000 reach +7.2**. Half-specific nulls not run; both halves give the same size.
- By position (even, near vs far): j0 163/3656 vs 385/10789, j1 134/3445 vs 347/10164, j2 109/2433 vs 242/7205, j3 45/1248 vs 132/3592, j4 20/524 vs 39/1514: spread over positions, not only the first rune.
- Toy power: no sharing (share 0) gives band -4.2..+3.2 (4/200 above the null's top); a repeat-key word reusing the previous repeat-key word's 5 keys with probability 0.3 gives band +2.2..+11.0, detected 165/200; probability 0.6: +6.9..+18.0, 200/200. LP2's +7.2 sits at the 0.3 level.

## Inference
- The first-rune avoidance is one narrow rule: odd word vs odd word of the same length in the last five, with a few escapes. Like the doublet rule, a check on the encrypter's own output, leaky.
- Nearby even ("repeat-key") words share their key more often than chance, on both halves, at a level the toy matches with roughly one in three repeat-key words reusing the previous one's 5-value key. That is the first key-structure trace in LP2 that does not need a key guess: a 5-value word key that sometimes carries over to the next repeat-key word.
- Caveat: B was not frozen as a key-sharing claim before the community's "first runes 2-5 apart attract" (aadct) and Hemiize's "sharing among nearby even-sum words" were public; we froze our own measure before running it. Stand-in and period-5 model are assumptions.
