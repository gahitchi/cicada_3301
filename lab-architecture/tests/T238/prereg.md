# T238 pre-registration (4 Oct 2026, 21:40 local)

Own assumption, from LP2's features: the key is machine-made on every page (W2), the book breaks into units at pages and at red
drop caps (8 of 13 picture changes fall on drop caps), and the first unit is exactly 729 runes. A natural way to build such a book
is to run the SAME generator with the SAME seed for every unit (page, or section between drop caps), possibly with a different
constant added per unit. Then all units share one key stream K, shifted by R[u], and drawn under the skip rule, so each unit
drifts against K by its own number of redraws.

This is the open part of T223/T224/T204-A5: those used key-free pair statistics on the first <=120 runes and could not decide
the arbitrary-shift variant. Here it is a decryption attack: an HMM over the drift d (number of redraws so far, +1 with
probability 0.028 per rune) with emission sum_k qK[t+d,k] P_unigram(c_t - R[u] - k), fitted by annealed EM over the shared key
posterior qK and hard per-unit shifts R (4 restarts, beta 0.05 -> 4 over 30 steps, 3 hard-ish steps at the end).
Decrypt: per rune, p = c - R[u] - argmax K at the posterior-best drift. Statistic: W1 trigram LLR of the decrypt (the fit
never sees trigrams).

Units (fixed now): U1 pages (55 units from runes.csv page), U2 sections at the 13 red drop caps (incl. rune 0).
Signs: vig, beau (beau = vig on -c). Null: 100 synthetic ciphertexts on the same unit lengths (held-out English, independent
random key per unit, skip rule). Controls: 3 plants per unit type (shared key + random per-unit shift + skip rule with drift).
Bar: real LLR above every null of its unit type (P < 0.01), Bonferroni over 2 unit types x 2 signs. Controls must beat the null
maximum, else the unit type is reported as no power.

## Amendment 1 (22:10 local, before any real or null result was read)
Page controls failed with random starts (f 0.07, LLR 22-52): 55 random per-unit shifts do not settle. Added one more start per
fit: a no-drift fit of the first 30 runes of every unit (rows = unit, columns = position; T237's soft EM, 10 restarts) gives R and
K[0:30]; the HMM-EM then extends from there (beta 1 -> 16). The best of the 5 starts by HMM likelihood is kept. Same statistic,
nulls and bar.
Amendment 1b (22:35, still before any real or null result was read): the no-drift head fit above also failed (R right on ~15/55
pages). Replaced by annealed Gibbs sampling of K[0:30] on the likelihood with each unit's shift summed out (hmmfit.head_gibbs,
4 chains, beta 0.05 -> 1.5 over 150 sweeps, greedy polish), then R per unit. Page plants: R right on 32-42/55, then HMM-EM gives
f 0.28-0.64, LLR 2,200-7,100; one null LLR -7.8.

## Amendment 2 (23:05 local)
Read so far: the 6 controls, the 4 real fits, and one diagnostic drop-cap null. The drop-cap fit scores the same on real text
(LLR 1,068), plants (1,070-1,167) and the null (1,096): key positions reached by only one or two units (the 3,008-rune section runs
1,100 runes past the next longest) are free parameters, so the fit writes plaintext-like text there. Fix: the statistic is the
W1 LLR on runes whose position in their unit is below the 4th-longest unit length (key depth >= 4); the all-rune LLR is kept as
llr_all. Everything else unchanged; the full run restarts.

## Addendum 3 (23:25 local, written before any U3/U4 fit was run)
Same test on two more unit types, run after U1/U2 with UNITS_SEL=U3_clauses,U4_lines: U3 = the 168 clauses (LP2's clause marks;
median 56 runes), U4 = the 594 printed lines (with drift, extending T237 G4). Head init on units of >= 30 runes (U3) or >= 15
(U4). Same 100 nulls, 3 controls, statistic (depth >= 4 mask) and bar; Bonferroni now over 4 unit types x 2 signs.
The earlier key-free T10 (research map B1) tested restarts at these boundaries without per-unit shifts or drift.
