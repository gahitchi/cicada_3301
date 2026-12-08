# PREREG T399 - one construction switch for all front-leaning signals? (written 8 Dec 2026 before running)
Coordinate: LP2 rune stream position 0-12,955 (s1-s9). Each signal is a list of local contributions placed at a stream position.
Signals and contributions:
 S1 step 12: for each word i (to 2,883), z(i)*z(i+12), word lengths z-scored over s1-s9; placed at word i's first rune.
 S2 lag-6 shortfall: for each in-word pair of runes 6 apart, [equal] - q6, q6 = equal rate at lag 6 over the whole stream; sign
    flipped (shortfall counts as signal); placed at the first rune.
 S3 affine lag-6: same slots, [c2 == (24 - 2*c1) mod 29] - 1/29; placed at the first rune.
 S4 doublet-gap correlation: for gaps g_k between the 86 doublets, (g_k - mean)(g_k+1 - mean)/var; placed at the shared doublet.
Per cut t: D_s(t) = (front mean - back mean) / standard error (Welch), so front-stronger is positive for every signal.
Joint score J(t) = D_1 + D_2 + D_3 + D_4. Also reported: min_s D_s(t) (all four must agree).
Cuts: the 8 section starts s2..s9, the half line (first rune of img 45), and a free scan every 25 runes keeping >= 1,000 runes
on each side.
Null: 2,000 draws; in each, every signal's contribution list is rotated by its own random offset along its own index (positions
fixed, strength and local runs kept, alignment between signals and with the book broken). Statistic: max over the free scan
of J and of min D.
Pass rules: SHARED SWITCH if max J is reached by <= 100 of 2,000 draws AND max min-D by <= 100 of 2,000; the place = argmax J,
named by section/half. Also report each signal's own best cut; agreement = spread (max - min) of the four best cuts, compared
with the same spread in the null (pass if <= 100 of 2,000 reach as tight a spread). Otherwise NO SHARED SWITCH.
Run: under 10 minutes.
