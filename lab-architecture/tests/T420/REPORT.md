# T420: do the leftover patterns fall on the same words? (30 Dec 2026)
Prereg: prereg.md (before the run). Script t420.py (about 4 s). Output T420_output.txt. Family 5 measures (+1 post-hoc, labelled).
Words: 2,896 unsolved LP2 words, img 17-72. Class = parity of the word's rune-number sum (even 1,448-ish / odd).

| Measure | even words | odd words | halves (even minus odd) | shuffles as large (of 2,000) |
|---|---|---|---|---|
| J1 in-word lag-6 affine c'=(24-2c) | 38/658 | 42/632 | A +0.014, B -0.034 | 1,104 |
| J2 in-word doublets | 31/5,017 | 32/5,043 | A -0.001, B +0.001 | 2,000 |
| J5 in-word lag-6 equal (shortfall) | 17/658 | 15/632 | A -0.001, B +0.006 | 1,726 |
| J3 step 12, s1-s6 lag-12 length product | EE +0.116 (422 pairs) | OO +0.136 (431) | A -0.042, B +0.025 | 1,597 |
| J3b POST-HOC same class minus mixed (mixed +0.081, 918) | +0.046 | | | 762 |

J2b word-boundary doublets by (left, right) class: even-even 7/731, even-odd 3/715, odd-even 7/714, odd-odd 6/735.

J4 near-even aligned equality (T417 count) with lag-5-echo words removed: near 419/10,054 vs far 1,029/29,700, +7.0 per 1,000 (all even words +7.2); half A +5.9, half B +8.3; within-class shuffles 0/300 reach it (97.5th +4.5). Echo words alone: too few pairs (1/50). Odd control with echo removed: -1.8.

Power (rough, from the null spread): if the affine excess (77 vs ~44 expected) sat in one class, J1 would differ by about 0.05, about four null spreads; if step 12 lived only in even pairs, J3 would differ by about 0.2, about three spreads. Both would have shown.

## Inference
- The even/odd class carries two things: the lag-5 echo and the near-even equality. The two are separate: removing every echo word leaves the near-even equality as it was.
- The class carries none of the others: lag-6 affine, lag-6 shortfall, doublets (inside words or at word breaks) and step 12 fall evenly on both kinds of word.
- So LP2's residues come from at least three separate places: (1) word-kind seams (lag-5 echo, near-even equality, odd first-rune avoidance); (2) the stream (doublet rule, lag-6 affine/shortfall); (3) word order (step 12). They are not one mechanism.
