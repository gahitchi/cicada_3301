# PREREG T192: do LP2's words carry the fingerprint of a real text? (written 2026-10-03 ~11:40 local, before any LP2 run)

Thread "Where to search now" (rethink-2026-10-03/). Key-free. Written before calibration and before LP2 is read through these statistics.

## Why
T170 showed LP2's word-length sequence has no English word order. Two readings were left open: (a) real English words reordered before
encryption, (b) decoy word breaks laid down independently of any text. A third reading follows from the same facts and was never weighed:
(c) LP2 has no plaintext at all (generated runes with English-shaped i.i.d. word lengths). Every key search assumes (a). No test so far could
tell (a) from (b)/(c), because word ORDER is gone under all three (T176 tried clause composition: no power).

What survives a local reordering but not a global one or an i.i.d. draw is **heterogeneity**: real text drifts in style and topic, so stretches
of a few dozen to a few hundred words differ in mean word length and in the share of short and long words more than a random shuffle allows.
A shuffle inside clauses or pages keeps that; a shuffle of the whole text, decoy breaks drawn from a length table, or generated filler do not.

## Data
LP2 words in print order from atomic/words.csv (page_start >= 15, not solved; 2,896 words), length = rune count (= letters, C8), capped at 13.
English: the 10 T170 texts (letter counts, apostrophes removed), cut into 2,896-word chunks (T170 `chunks`, up to 6 per text).

## H (primary)
- Blocks: consecutive, non-overlapping blocks of W words, W in {25, 50, 100, 200, 400} (last partial block dropped).
- Features per block: mean length; share of 1-3 letter words; share of 7+ letter words.
- For each (W, feature): variance across blocks. Null: 2,000 global permutations of the same words. z = (real - null mean) / null sd.
- Primary statistic S = sum of the 15 z values. P = share of permutations whose own S (computed against the same null moments) >= real S.
- Gate: P < 0.01.

## Calibration (run before LP2; power must be >= 0.8 for a null to count as evidence)
1. Positive: English chunks in natural order. Power = share with P < 0.01.
2. Positive, local reorder: the same chunks with words shuffled inside each clause, and separately inside 55-word pseudo-pages. Must stay
   detectable for the test to say anything about model (a).
3. Negative: the same chunks globally shuffled. False-positive rate at P < 0.01 must be about 1%.

## Q (secondary)
T170's trigram length model (trained on all 10 texts) scored on the 7 LP2 quotations only (86 words; clause marks inside quotes kept as
boundaries), zN vs 2,000 within-clause shuffles. Power from 500 random English spans of the same 7 sizes. If power < 0.8, Q is descriptive only.

## Readings fixed in advance
- H passes: LP2's words come from a real text and any reordering is local (inside clauses or pages). Keeps model (a); weakens (b) and (c).
  Next step would be page- or clause-local reorder and bag-of-words cribs, not global ones.
- H null with power >= 0.8 under local reorder: LP2's lengths are as uniform as a global shuffle or an i.i.d. draw. Favours a global reorder,
  decoy breaks or no plaintext. That lowers the value of every word-level crib and should lower the honest odds of the key routes.
- Q passes (only if powered): the quotations keep English word order while the rest does not, so the reordering spared them.

## Amendment 1 (2026-10-03 ~11:50 local, after English calibration, LP2 still not read)
The registered sum-of-variances statistic S has power 11/46 (24%) at P < 0.01 on natural English chunks (clause-shuffled 11/46, page-shuffled 12/46,
global shuffle 2/46). Too weak. A search over 9 alternatives on the same 46 English chunks only (scripts/t192_amend.py, 500 permutations each):
contingency chi-square of length class (1..10+) by consecutive 100-word block was best together with 200-word blocks:
natural 25/46 (54%), clause-shuffled 29/46 (63%), global shuffle 0/46. Order-based statistics (autocorrelation) lose power under clause shuffling.
- **New primary: chi100** (100-word blocks x 10 length classes), 2,000 global permutations, gate P < 0.01. Secondary: chi200, chi50.
- Power stays below 0.8, so a null cannot count as proof. It is reported as a likelihood ratio: P(null | real text) ~0.4-0.5 vs P(null | i.i.d. or
  global shuffle) ~0.99, i.e. a null moves the odds toward (b)/(c) by about 2x. A pass is strong (false-positive rate 0/46 and 1/46).
- LP2's z is also placed within the distribution of the 46 English z values.
- S (original) and Q (power 0.22) are reported descriptively.
