# T412: power of three closed structural NULLs (written 15 Dec 2026 21:10 local, before running)

Chosen because each one backs a line in "What we know" or "Closed lanes" and can be given a planted-control curve cheaply and key-free.
Rule for all three: power >= 0.8 at LP2's real size keeps the NULL; below that the record becomes UNDERPOWERED (or UNTESTABLE when power is 0 by construction).

## A. "No restarts" / doublet rate per section (T261, T232)
1. Measure: doublet heterogeneity G across the 9 red-opening runs (T261's doublet_G), run lengths 729..308.
2. Family: 1 measure x 4 planted strengths.
3. Null: same coin everywhere, q = 0.807 (gives LP2's 86 per 12,956), doublets per run binomial with p = (1-q)/(29-q); 5,000 draws. Flag = above the null 95th point.
4. Planted: (i) fresh random key at each opening, same coin: identical to the null by construction -> UNTESTABLE key-free (stated, not simulated). (ii) coin changes in 4 of 9 sections (s2, s4, s6, s8) to q2 = 0.70, 0.60, 0.50, 0.30; 2,000 draws each. Report the power curve and LP2's own G against this null.
5. Halves: not used (sections are the units).

## B. Title phase mod 12 (T394)
1. Measure: M = largest number of the 9 section titles sharing one word phase mod 12 (T394's M).
2. Family: 1 measure x planted k = 3..9.
3. Null: 9 independent uniform phases, 100,000 draws; flag at the null 95th point of M.
4. Planted: k titles on one shared phase, the rest uniform; 20,000 draws per k. Power curve over k.

## C. Sentence order kept (T278)
1. Measure: T278's mean rank correlation of consecutive sentence sizes, lags 1-3.
2. Family: 1.
3. Null: 20,000 permutations of the stand-in's sentence sizes.
4. Planted: LP1 solved plaintext clause sizes in their real order (pipeline stand-in, named assumption; 94 clauses vs LP2's 168). Report the rank of the ordered LP1 value in its own permutations. If LP1 itself sits inside its permutations, the measure cannot see LP's own sentence order and T278 is UNDERPOWERED on our own terms.
Cost: under 1 minute.
