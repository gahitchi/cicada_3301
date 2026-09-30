# PREREG T145: reversed encryption direction for the layered-keyword (T131) and prime/totient (T92, T112) searches

Thread "Where to move next", 2026-10-01 13:50 UTC (15:50 UTC+2). This is route C of DIRECTIONS_where_to_move_2026-09-30.md, picked after the user asked to keep the research going. It was written before any test below was run.

## Why
- T120 and T130 were run in the reversed direction on 2026-09-30 (T140 B, both null). T131, T92 and T112 were only ever run front to back.
- "Reversed" means encryption starts at the last rune and moves left. The collision rule then compares each output with the rune to its right, and the key drift accumulates from the end. Reading the ciphertext backwards turns this into an ordinary forward cipher, and the decoded plaintext comes out reversed.
- The doublet fingerprint is symmetric, so it cannot tell the two directions apart.
- Not covered elsewhere: the sacred-numbers thread (T150-T153) varies the direction of the prime index, not the encryption direction.

## Setup (shared by all three runs)
- Ciphertext REV = LP2 unsolved stream reversed (12,956 runes).
- Starts: rune 0 of REV plus every unit end (page, segment and red-heading starts s > 0 map to N − s), as in T140. Each engine keeps its own minimum window: 60 runes for T92, 150 for T112, 300 for T131.
- The short-word oracle is reversed row-wise (as T140).
- The plaintext detectors are direction-aware. T92 uses trigram models trained on reversed English (book and letter spelling). T112 keeps all four detectors (IoC, unigram, reversed trigram, forward trigram), and with the ciphertext reversed its "rev" detector is the one that catches ordinary English. T131/T130's unigram + oracle + IoC are order-free.

## Runs
1. **T92-rev:** the T92 key space unchanged: primes mod 29, offsets 0-19,999, both index directions, 29 shifts, 3 signs, adv/adv2, plus DIVINITY/FIRFUMFERENFE sums at offsets 0-999. Rule-aware beam (rab.c), English stage 1 over 60 runes with the reversed trigram model.
   - **PASS:** a stage-2 book score (reversed model, 300 runes) > −3.0 and above the forward null best (−4.55).
2. **T131-rev:** all 90 layer configurations: 15 keywords as an inner layer (2 signs × 2 phase modes, the phase counted in REV coordinates), or as an outer keyword-mixed alphabet (2 directions). Each is crossed with the 261 book stream keys plus key-free primes/totients, the 11 T130 crypto streams, CPython 3 random, every map and coin model, and 3 signs.
   - **PASS:** score > 0.00 or IoC ≥ 1.40 (the T131 bars).
3. **T112-rev:** language-free stage 1 (IoC over 150 runes, abandon at 75 below 1.10), stream primes mod 29, offsets 0-19,999, both index directions, all shifts, signs and rules. Keep the top 2,000, then decode 300 runes and apply the four detectors.
   - Word-key sums and the p mod 1033/3301 streams are not re-run. They would add about 50% to the run time; the word sums are covered by T92-rev's English stage, and Cicada-number moduli belong to the sacred-numbers thread (T153).
   - **PASS** (T112 Amendment 4 bars): IoC z ≥ 12 and above the forward null best z (10.05); or, with n ≥ 250, uni ≥ 0.10, rev ≥ −3.0 or fwd ≥ −3.0, each above the forward null best of that detector (−0.37, −4.18, −4.21).
- Nulls: an i.i.d.-key ciphertext reversed is statistically identical to one read forwards, so the forward null runs price the same search size and are reused.

## Controls (must pass before any real run is read)
- **T92-rev**, 3 plants: Holmes English, solved LP text, and one with a DIVINITY sum. Each is written in REV coordinates with reversed plaintext, a random key from the space, and q 0.8. PASS: the planted key is the top candidate with book > −3.0 (as T92).
- **T112-rev**, 4 plants: English, in-word anagram, substitution and Latin, each reversed. PASS: the planted key is top on IoC (up to shift and negation) and clears a bar (as T112).
- **T131-rev**, 4 plants: inner + plain, inner + substitution, outer + anagram, outer + plain. PASS: the exact stream, program and start are recovered (as T131).

## Run length and odds
- About 10 minutes (T92-rev), 35 minutes (T131-rev) and 1.5 hours (T112-rev) on 4 cores, plus about 20 minutes of controls.
- Odds of a hit (judgement): about 0.5%.
- A null closes the reversed direction for these key families. With T140 B, every engine in this project would then have been run in both directions.

## Results (2026-10-01 15:37 UTC, 17:37 UTC+2): NULL on all three runs

| Run | Controls | Real best | Bars | Forward run (for comparison) |
|---|---|---|---|---|
| T92-rev (English beam, reversed trigram model) | 3/3 (book −2.29 to −2.53) | stage-2 book −4.57, letter −4.40 | > −3.0 and above null −4.55 | −4.65 |
| T131-rev (90 layer configs × 261 keys + primes/totients × T130 streams/py3) | 4/4 (0.41-0.52, or IoC 1.61) | score −0.249 (GEMATRIAPRIMUS inner, key SELF-RELIANCE); IoC 1.336 (CIRCUMFERENCE outer); 0 candidates over the bars | score > 0.00 or IoC ≥ 1.40 | −0.269, IoC 1.337 |
| T112-rev (primes mod 29, language-free stage 1, 62 starts, 496 jobs) | 4/4 (z 28.6-53.4; substitution matched up to the shift, as registered) | IoC z 11.0 (n 300, IoC 1.275); uni −0.39, rev −4.41, fwd −4.47 | z ≥ 12, uni ≥ 0.10, rev/fwd ≥ −3.0 | z 10.4 |

Notes:
- The T112-rev best z of 11.0 is above the forward quarter-size null (10.05) but below the fixed bar of 12, so it does not pass. Its decode reads as noise (BA(EO)(TH)WSYNN(TH)DGCNMMMBOS..., unigram −0.70). A search 4 times the null's size is expected to reach a little above that null's best.
- T112-rev control JSON was rebuilt from the log after a serialisation error (numpy bool). All 4 passed as logged.
- **Closed:** the reversed encryption direction for the prime/totient streams (English and language-free detectors, with and without the solved word keys) and for the layered book-keyword ciphers. With T140 B (T120, T130), every key-search engine in this project has now been run in both directions.
- Files: t145/ (logs, *_controls.json, t92rev_real.json, t112rev_real.json, t131rev_cfg_*.json); script scripts/t145_reversed.py.
