# Residue ledger retest, T80-T90 (2026-09-30)

Thread "Residue ledger retest". Pre-registration: PREREG_T80-T90.md (written before any statistic, plus Addendum A before T82b).
Scripts in scripts/, raw numbers in results/. Stream = unsolved LP2 from atomic/runes.csv (12,956 runes; first 12,880 where
the original test used them). Surrogate DG = uniform runes with the fitted probability-q redraw (q 0.813, the D-01 generator).
Every original number was reproduced first (instrument check) before the confirmatory statistic was read.

**Bottom line: no residue passes the gate on data or a statistic that was not used to find it.** Ten close; one (R8) stays
sub-threshold at P ~0.03 with its confirmatory extension null.

| Test | Residue | Reproduced original | Confirmatory result | Control | Verdict |
|---|---|---|---|---|---|
| T80 | R3 lag-142 feedback | z 4.09 at lag 142; vs DG, P 0.011 for the max over lags 2-200 | Halves: z 1.71 and 1.62; min-half z P 0.13 against DG streams scanned for their own peak. Residual matrices of the two halves correlate 0.11 (P 0.067) | planted lag-142 feedback: min-half z 51 | **CLOSED (chance)**: the blip does not replicate across halves beyond what picking the peak predicts |
| T81 | R4 per-page under-dispersion | aligned pages z -1.71 (P 0.04) | Page windows vs the same windows shifted 1/4, 1/2, 3/4 page: D z -1.05, P 0.15. Lines z -0.43, segments z -0.08 | per-page balanced stream: P 0.001 | **CLOSED (chance)**: not tied to page boundaries |
| T82 | R8 DJU-BEI (repeat with identical word split) | DJU-BEI is the only 6-gram repeat | As registered: 5 of 6 repeated 5-gram pairs share the word split (null 0.73, P 0.0015), **but two of the five are DJU-BEI's own overlapping 5-grams**. Without DJU-BEI: 3 of 4 (P 0.029 DG, 0.036 position-preserving). T82b on new units, repeated 4-grams not inside longer repeats: 33 of 118 vs 30.1 (P 0.33) and 28.2 (P 0.20) | 6 planted 8-rune key-reuse repeats: power 1.00 | **Sub-threshold, not promoted.** Discovery-free evidence is P ~0.03 and the 4-gram extension is null |
| T83 | R9 skeleton 14/20 | 14/20, P 0.08 (LP1 spelling) | Letter-level respelling of the solved text: 12/20 for TH-split and for all-digraphs-split, P 0.99 each | n/a (as original) | **CLOSED**: the 14/20 came from LP1's printed spelling |
| T84 | R5 3301 windows (T4) | 57 windows | Among 120 other prime targets 2801-3801 in the same text: 3 reach 57, P 0.025 (all targets P 0.012). 1033 as reference: P 0.40 | n/a | **CLOSED (below gate twice)**: two different nulls give 0.011-0.025; no independent data exists without an LP2 key |
| T85 | R11 cumulative keys | single cumulative excluded at 9.1 sigma (control-predicted IoC 1.0063 vs 1.0012) | double: real 1.00043, predicted 1.00142, null 1.00000 +- 0.0006 (1.6 sigma from prediction, 0.7 from null); triple: predicted 1.00064, real 1.00134 | control-predicted values from Pride and Prejudice under redraw | **CLOSED (no power)**: IoC of differences cannot decide double or triple cumulative keys at this length; not a regularity |
| T86 | R20 phi(page) mod 29 | 47 vs 35.0, P 0.015 | Held-out solved pages 0-14, 71, 72 (same 9 counts): 9 vs 7.9, P 0.39. Six fresh counts on unsolved pages (F runes, doublets, one-rune words, red runes, split words, ticks): 15 vs 17.1, P 0.76 | original planted control fired | **CLOSED (chance)** |
| T87 | R21 Fibonacci key periods | n/a | Next Fibonacci periods as lag equality: lag 34 0.966 (P 0.77), 55 0.977 (P 0.68), 89 0.943 (P 0.88) | period-34 key with redraw: 1.45, P 0.0005 | **CLOSED for period 34**; 55 and 89 have weaker power under drift |
| T88 | 39\|40 seam | 1 seam, P 0.067 | Same rule on word, line, F counts and page GP: 0 seams vs 1.66 expected (P 1.0). LP1 rune counts: 0 (rule never fires on LP1, no power) | n/a | **CLOSED (chance)** |
| T89 | p35 "IT'S" 3,2,1 | reproduced | Other apostrophe words (img 21, 38, 58) with 21 contractions in every rune spelling: 0 of 3 give a +-1 key progression (chance 1.3% and 0.1% per word) | n/a | **CLOSED** |
| T90 | lag-1 difference chi2 (41.4/27, P 0.04) | 42.1, P 0.031 vs DG | Halves' residual vectors correlate 0.02; conditioned on the whole chi2, DG gives 0.28 (P 0.98) | n/a | **CLOSED (chance)** |

## Not retested, with the reason
- R1/R2 redraw rule: the Mathematical analysis thread showed the variants give identical ciphertext statistics (not key-free).
- R6 IACS: its pre-registered transfer to the other 3-dot figure already failed (T72, State machine thread).
- R14 p15 grid: closed 2026-09-30 as a key at every page and crib window.
- R24 segment sizes: checked as a fact; every segment start is also a red-run start (T39 note), which is the layout (each section opens with a red heading), so no extra structure.
- R7, R12, R13, R15-R19, R22, R23, R25-R27: single facts or single numbers with no second instance to test; R18's removed primes as a key are a prime subsequence, covered by the prime-offset key tests (T11/T14/T34b).
- R28 in-word lag-5 (Mathematical analysis thread) and the 7:8 three-dot figures (State machine thread) were left to their owners.
- "T35 page-depth test at T=40, P 0.033": no file in the project records this. The closest is T39 (red headings as key restarts), whose control scored P 0.047 at T=40; that test is underpowered with 13 units, not a residue.

## What this means
The ledger's statistical residues were each the best of several looks at one dataset. When the same effect is asked for again
on data or a statistic that did not select it, it goes away (R3, R4, R20, seam, IT'S, lag-1 differences) or proves to come from
spelling (R9). The one that survives weakly, R8, is the idea that a repeated ciphertext stretch with the same word split marks
key reuse over repeated plaintext. Its three discovery-free 5-gram cases are B M R N M (img 39 line 3 / img 65 line 10),
O U N W M (img 45 line 9 / img 50 line 3) and I | M NG Y A (img 60 line 11 / img 71 line 5). If a candidate key family appears,
checking the key difference at these three pairs is the cheapest test of it.

Control plaintext: Pride and Prejudice (GITenberg mirror of Gutenberg #1342), letter-level runes, used only for T85/T87 controls.
