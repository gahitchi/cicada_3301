# T237 pre-registration (4 Oct 2026, 20:55 local)

Own assumption, from today's fact that section 1 is exactly 729 = 27 x 27 runes and from LP2's printed line layout:
the key is a function of the rune's POSITION in a grid, k = R[row] + K[col] (mod 29), with an arbitrary row key and an arbitrary
column key (a two-key tabula, the grid analogue of a Vigenere with a per-row shift). Because the key depends on position, not on the
number of draws, the skip-rule drift does not accumulate: only the ~3% redrawn runes are off.

Grids (all fixed now):
- G1 section 1 (runes 1-729) as 27 x 27; G2 section 1 as 9 x 81; G3 section 1 as 81 x 9.
- G4 printed layout: row = printed line (594 lines of LP2), col = rune index within the line (max 26); one shared column key.
- G5 printed layout per page: row = line, col = rune-in-line, separate keys per page (55 pages).
Signs: vig (p = c - k) and beau (p = k - c); varb is vig with negated keys (covered).
Fit: coordinate ascent on the English unigram log-likelihood, 30 random restarts. Statistic: W1 trigram LLR of the fitted decrypt
(the fit never sees trigrams). Null: the same fit on 100 synthetic ciphertexts per grid (held-out English, random key, skip rule).
Bar: real LLR above every null (P < 0.01) on a grid, Bonferroni over 5 grids x 2 signs. Controls: 3 planted position keys per grid
type (G1, G4) must exceed the null maximum.

## Amendment 1 (21:25 local, before any full real run was read)
Smoke runs showed the hard coordinate-ascent fit has no power: G4 plants scored like nulls (acc 5%), G1 plants were recovered
only on some restarts. The fit is replaced by an annealed soft EM (fitem.py: row and column shift posteriors, beta 0.05 -> 4 over
40 steps, then hard polish), 30 restarts on section-1 grids, 4 on line grids. Same unigram objective, same W1 LLR statistic,
same nulls and bar. Power check with the new fit: G1 plants 6/6 recovered (f 0.97-0.99, LLR 600-690 vs nulls 4-13); G4 plants 3/3
(LLR ~12,000 vs null -78). G2/G3 (9 or 81 runes per key value) and G5 (per-page column keys) look underpowered; their
controls are now also run (3 each) and a grid whose controls do not all beat the null maximum is reported as no power.
