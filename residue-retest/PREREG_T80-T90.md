# Residue retest T80-T90: pre-registration (written 2026-09-30 05:55 UTC, before any of these statistics was computed)

Thread "Residue ledger retest". Each residue gets a confirmatory test on data or a statistic that was NOT used to find it.
Gate: P < 0.01 per residue (Bonferroni inside a residue where it has several cells; stated per test). Every null is a
simulation; every test that can have one gets a positive control that must fire first.

Stream: unsolved LP2 ciphertext, atomic/runes.csv, pages 15-70, solved == False, atomic order (first 12,880 = lp2_pages 0-54,
used where the original test used 12,880). Surrogate generator "DG": i.i.d. uniform runes with a probability-q redraw when a
rune equals the previous one, q fitted to the real doublet rate (the D-01 generator); word breaks kept where a test needs them.

| Test | Residue | Original finding | Confirmatory test (new data or new statistic) | Pass |
|---|---|---|---|---|
| T80 | R3 lag-142 feedback (T16 z 4.09) | max over lags 2-200 on the whole stream | Split-half replication: T16 pooled z at the whole-stream argmax lag, computed separately on halves 1 and 2; statistic = min(z1, z2). Null: 1000 DG streams, each scanned for ITS OWN argmax lag, then min-half z at that lag (selection-conditioned). Secondary: correlation of the two halves' 29x29 residual matrices, same conditioning. Control: planted k_i = g(c_{i-142}) on 15% of positions. | P < 0.01 on min-half z |
| T81 | R4 per-page under-dispersion (D-01 z -1.8) | mean per-page chi2/rune, lower tail | Page specificity: D = mean chi2/rune over real page windows minus the mean over the same window lengths with all boundaries shifted by 1/4, 1/2 and 3/4 of the median page length. A page-level cause predicts D < 0. Null: 2000 DG streams, same partition. Secondary (fresh granularity): mean chi2/rune over lines (atomic lines) and over the 9 segments. | P(lower) < 0.01 for D (secondaries 0.005 each) |
| T82 | R8 DJU-BEI repeat with identical word split | one example | All repeated n-grams (n >= 5) in the unsolved stream; count those whose two occurrences have the identical word-split pattern. Key reuse over repeated plaintext predicts an excess. Null: 2000 DG streams with the real word breaks. Control: plant 6 repeated 8-rune plaintext+key pairs. | P < 0.01 |
| T83 | R9 skeleton 14/20 vs solved text (LP1 spelling) | old match used LP1 printed spelling | Re-spell the solved plaintext letter by letter (V2: TH split; V1: every digraph rune split) and redo best 20-word window match of unsolved word lengths; null 1000 shuffles of the unsolved word-length order. | P < 0.005 (2 spellings) |
| T84 | R5 T4 3301 windows (57 vs 38.8, p 0.011) | shuffle null | Target-neighbourhood null on the same solved text: rank of count(3301) among within-page window counts for every prime target 2801-3801 (a prime target removes the prime-clause effect). Same for 1033 among primes 833-1233 as a reference. | rank P < 0.01 |
| T85 | R11 double cumulative key (2.3 sigma) | IoC of 2nd differences | IoC*29 of 2nd and 3rd differences (non-zero bins) vs DG null; prediction from a control (letter English + double/triple cumulative English key + redraw). Reports which family the data sits nearer. | family excluded if > 4 sigma from its prediction |
| T86 | R20 phi(page) mod 29 (P 0.016) | 10 counts x unsolved pages | (a) Held-out pages: the same count types on the solved pages 0-14, 71, 72 vs phi(page) mod 29 (and phi(lp2 page) for 71-72). (b) Fresh count types on unsolved pages never used: F runes, surviving doublets, one-rune words, red runes, words split across lines, apostrophe/quote ticks. Null: shuffle each count across pages. | P < 0.005 each |
| T87 | R21 Fibonacci key periods 8, 13 (and shift 3) | three coincidences | Prediction: the next Fibonacci periods 34 and 55 (89 reported) show a lag-L equality excess (a periodic key under redraw drift keeps partial alignment). Null DG. Control: letter English, period-34 key, 81% redraw. | P < 0.005 at 34 or 55 |
| T88 | 39\|40 seam (P 0.066) | rune counts, adjacent pages | Same rule h(a+b) = h(|a-b|) on the carriers not used: word, line, F counts, page GP sum (LP2), and rune counts on LP1 pages 0-14 (held out). Null: page-order shuffles. | pooled P < 0.01 |
| T89 | p35 "IT'S" 3,2,1 progression (P 0.023) | one apostrophe word | The other 3 apostrophe words of unsolved LP2 (img 21, 38, 58): does some standard contraction give a +-1 step key progression? Chance per word by simulation with the same candidate list. | binomial P < 0.01 |
| T90 | lag-1 difference chi2 41.4/27 (P 0.04, redraw-rule note) | whole stream | Split-half: correlation of the two halves' 27-bin residual vectors; null DG conditioned on whole chi2 >= real. | P < 0.01 |

Residues not retested here (reason in the report): R1/R2 (math thread: rule not identifiable key-free), R6 (T72 transfer already
failed), R14 (closed 2026-09-30), R7, R12, R13, R15-R19, R22, R23, R25-R27 (facts or single numbers with no second instance to
test), R24 (checked as a fact), R28 in-word lag-5 (Mathematical analysis thread), the 7:8 three-dot figures (State machine thread).

## Addendum A (2026-09-30 06:20 UTC, after T82 and before T82b was computed)
T82 as registered: 5 of 6 repeated 5-gram pairs share the word split (null 0.73, P 0.0015). But two of the 5 are the two
overlapping 5-grams of DJU-BEI itself, the example that defined R8, so T82 is not independent of the discovery.
Confirmatory T82b, on data not used by R8 or T82:
- Units: repeated 4-grams (both occurrences non-overlapping) that are NOT contained in any repeated 5-gram or longer.
- Statistic: number of pairs whose internal word split is identical (same as T82).
- Null 1 (DG): 2000 DG streams with the real word breaks. Null 2 (position-preserving): 2000 shuffles of the real runes among
  positions with the same (position in word, word length capped at 8), which keeps any word-position dependence of the ciphertext.
- Pass: P < 0.01 under BOTH nulls. Also reported: T82 with DJU-BEI removed and overlapping repeats merged.
