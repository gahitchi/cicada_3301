# Pre-registration T40-T44: page numerology (written 2026-09-28 16:15 UTC, before any test was run)

Thread "Page dots, cicadas and number patterns". Data: /mnt/project-files/atomic (image-verified marks).
Scope: unsolved LP2 text pages = transcription pages 15-70 with n_runes > 0 (55 pages; page 65 is image-only).
Solved pages (LP1 0-14, LP2 71-72) are reported beside each test as a comparison, never gated.
Doctrine: gate P < 0.01 after Bonferroni inside each test; P < 0.05 uncorrected = logged lead only.

Number sets (fixed now):
- PRIME; FIB = {1,2,3,5,8,13,21,34,55,89,144,233,377,610,987,1597,2584,4181,6765,10946,17711};
- DIV13, DIV17 (periodical-cicada brood cycles; 221 = 13*17 co-emergence is DIV13 and DIV17);
- CICADA = {13,17,221,29,3301,1033,761}.
- Small biology numbers (5 eyes = 2 compound + 3 ocelli, 4 wings, 6 legs, 5 instars) are NOT tested:
  numbers below 10 hit almost any count, so no null can tell design from chance. Logged as untestable.

T40 page counts. Quantities per page: runes, words, lines, clause marks (4-dot diamonds, image-verified),
  ornaments, ornament dots, word dots, gematria sum (GP primes), rune-value sum, rune offset of page start in the LP2 stream.
  Properties: PRIME, FIB, DIV13, DIV17, CICADA, TOT = (value mod 29 == phi(page) mod 29, both page numberings).
  Stat: hits pooled over quantities per property. Null: jitter every value uniformly in [v-w, v+w], w = max(3, round(0.1 v)),
  20,000 draws. 6 properties -> alpha 0.01/6.
  Positive control: move 30% of values to the nearest prime; the PRIME cell must reach P < 0.001.
T41 clause-mark positions. Per page: rune offset of each clause mark from the page start, clause lengths in runes and in words
  (between consecutive marks, page start/end as bounds). Properties PRIME, FIB, DIV13, DIV17, GOLD (relative position of mark
  within the page within +-0.01 of 0.382 or 0.618). Null: per page, draw the same number of marks uniformly without
  replacement from the page's word ends, 20,000 draws. 13 cells (GOLD only for offsets) -> alpha 0.01/13.
  Positive control: plant marks on prime offsets on 40% of pages; PRIME/offset must reach P < 0.001.
T42 ciphertext clause and word gematria sums prime (E1 on the ciphertext). Null: permute rune values inside each page,
  structure fixed, 5,000 draws. 2 cells. Positive control: the same code on LP1 solved PLAINTEXT clause sums must
  reproduce E1 (P < 0.01).
T43 ornaments: descriptive catalogue only (4 glyph types; too few to test). Gaps between LP2 ornaments in runes tested
  for PRIME/FIB against uniform placement among clause and paragraph ends (exploratory, not gated).
T44 R14 key (3301 - p_{F(n)+1}, Fibonacci-indexed primes from the p15 grid): not tested here. The candidate streams go to
  the "Mathematical analysis" thread's crib oracle, per the project's rule of one oracle.
