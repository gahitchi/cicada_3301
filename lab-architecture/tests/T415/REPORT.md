# T415: pipeline null for step 12 and the in-word echo profile (16 Dec 2026)

Prereg: tests/T415/prereg.md (written before the run). Scripts: t415.py (draws), analyse.py (bands, separation, planted power). Output: T415_output.txt, T415_analysis.txt, T415_power.txt. Run time about 3.5 min + 4 min.
ASSUMPTIONS: LP1 solved plaintext (739 words, tiled from a random start) stands in for LP2's plaintext; key uniform random mod 29; coin independent, q 0.8.
Family: 6 frozen measures x 12 build variants (none, book-wide, fixed order in blocks of 2/3/4/6/12, new order per block of 2/3/4/6/12). Nothing added after the run.

## Measurement (LP2)
- M1 lag-12 word-length autocorrelation, s1-s6 (img 17-49, 1,783 words): +0.103; half A part (img 17-44): +0.099; img 45-49: +0.097.
- M2 same, s7-s9 (img 50-72, 1,113 words): +0.011.
- In-word equal runes (count; excess over the plain in-word-shuffle reference), all / half A / half B:
  lag 4: 131 (+38) / 62 (+12) / 69 (+26); lag 5: 104 (+42) / 60 (+27) / 44 (+16); lag 6: 32 (-6) / 14 (-6) / 18 (0); lag 7: 30 (+8) / 18 (+6) / 12 (+2).

## Pipeline results
Step 12 (1,000 draws per variant):
- Order kept (none, fixed 2/3/4/6/12): s1-s6 band +0.13..+0.18, all 1,000 draws above LP2's +0.103; s7-s9 band +0.12..+0.19, 0 draws as low as +0.011.
- Book-wide shuffle: s1-s6 band -0.05..+0.05, 0 draws reach +0.103; s7-s9 IN (659/1000 as low).
- New order per block: 2 -> s1-s6 8/1000 reach it, s7-s9 out (25/1000); 3/4/6/12 -> s1-s6 0-1/1000, s7-s9 IN.
- So no single variant applied to the whole book gives both LP2 numbers. s7-s9 fits any scramble (book or new order per block of 3+). s1-s6 sits between "order kept" and "scrambled".
- Separation (power): kept vs scrambled 1.00 both ways. Among the kept-order variants (none, fixed 2-12) 0.04-0.08: a fixed block order is invisible to lag 12 because it keeps every lag-12 pair. "Fixed 12-block order vs no reorder" is UNTESTABLE with this measure.

In-word echo (500 draws per variant, pooled 6,000; variant medians differ by about one pair, so the reorder step does not touch the echo):
- The build itself (random key + skip coin) already gives a positive excess over the in-word-shuffle reference: median lag 4 +23, lag 5 +13.5, lag 6 +7.7, lag 7 +3.8. The old reference was biased by the skip rule.
- Lag 5: LP2 +42.5 vs pipeline band -1.5..+29.5, 1 of 6,000 draws as high. Half A +26.8, 7/6000 (outside band); half B +15.7, 253/6000 (inside band). Planted power: all 176/200, half A 169/200, half B 58/200.
- Lag 6: LP2 -5.9 vs band -4.2..+19.9, 70/6000 as low. Half A 60/6000 (outside), half B 1,226/6000 (inside). Power: all 113/200, A 116/200, B 36/200.
- Lag 4: all inside band (384/6000 as high); half B outside (70/6000), half A at the median. Power 30/200 (all), B 85/200.
- Lag 7: inside band, both halves. Power 21/200.

## Inference
- Step 12: under the LP1 stand-in, the s1-s6 / s7-s9 contrast is not one book-wide rule. s7-s9 looks scrambled; s1-s6 keeps word order at the 12 scale (fixed block order or none, which this measure cannot tell apart) with a weaker step than LP1, or a partly mixed order. How much weaker depends on the stand-in (ASSUMPTION), so "kept order but weaker plaintext step" and "partial scramble" are not separable here.
- T374's "fixed 12-block order" is therefore not singled out by word lengths: no reorder at all fits equally well (UNTESTABLE). It stays open, with an observation other than word lengths needed.
- Lag 5: the surplus is NOT made by the build (random key + coin) whatever the reorder: whole book 1/6000, half A 7/6000; half B is inside the band but the half-B test has power 0.29 (UNDERPOWERED there). By the frozen halves rule: "one half only", not refuted by half B. It is a cipher-side trace (key or rule), not a word-order trace.
- Lag 6 shortfall: deeper against the pipeline (32 seen vs about 46 expected) than against the in-word shuffle (T410's 32 vs 38). Half A only; power 0.57: UNDERPOWERED.
- Lag 4 and lag 7: NULL at this size but underpowered (0.15, 0.11).
