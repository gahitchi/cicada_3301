# Page numerology: dots, cicada numbers, Fibonacci, totients (2026-09-28)

Thread "Page dots, cicadas and number patterns". Pre-registration: `PREREG_T40-T44.md` (written before any run).
Code: `scripts/numerology.py`. Raw results: `results/t40_t42.json`. Per-page table: `catalogue_pages.csv`
(runes, words, lines, image-verified clause marks and their rune offsets, ornaments and their dot counts, word dots, sums, LP2 stream offset).
Scope: the 55 unsolved LP2 text pages (transcription pages 15-70, page 65 is image-only). Gate P < 0.01 after Bonferroni.

## Answer in one paragraph

The dots are real, deliberate typography, but no count, position or sum on the unsolved pages lines up with cicada numbers
(13, 17, 221), Fibonacci numbers, primes or totients more often than chance. Every pre-registered cell is null, and every
positive control fired. One sub-threshold lead remains (page counts matching phi(page) mod 29, P 0.016 on the correct null).
The one strong Fibonacci/prime object in the book, the page-15 grid (3301 - p at Fibonacci+1 indices), was handed to the
crib oracle in the "Mathematical analysis" thread as a key candidate.

## 1. What the dots are (checked in the images)

| Mark | Dots | Shape | Where |
|---|---|---|---|
| Word dot | 1 | square | between words (3,526) |
| Clause mark | 4 | diamond | clause ends (198, image-verified; the transcription's `.` also counts ornaments) |
| LP1 ornament | 11 | 1-3-3-3-1 cross | LP1 titles, paragraph and segment ends (24) |
| LP2 ornament | 13 | three staggered columns 4-5-4 | the same jobs in LP2 (31; the 5 "variants" in marks.csv look like the same glyph read with a shifted row bin, checked by eye on one) |
| List ornament | 10 | three staggered columns 3-4-3 | only lists and data blocks (13) |
| Final ornament | 23 | oval | once, at the end of the PARABLE (page 72, the last page) |
| Small cross | 5 | 4 around a gap + 1 | once, LP1 page 10 |

The 13-dot LP2 ornament is the 10-dot list ornament made one row taller (3-4-3 becomes 4-5-4), so 13 has a plain typographic
reason. It is still a fact that LP1 uses 11 and LP2 uses 13, two consecutive primes, and that no 17-dot ornament exists anywhere.
Not testable (4 glyph types, no null); logged as a lead only.

## 2. Results

| Test | What | Real | Null | P | Verdict |
|---|---|---|---|---|---|
| T40 PRIME | 10 page counts x 55 pages are prime | 124 | 127 +- 10 | 0.64 | null |
| T40 FIB | ... are Fibonacci numbers | 77 | 88 +- 7 | 0.95 | null |
| T40 DIV13 | ... divisible by 13 | 40 | 35 +- 6 | 0.21 | null |
| T40 DIV17 | ... divisible by 17 | 18 | 19 +- 4 | 0.63 | null |
| T40 CICADA | ... equal 13, 17, 221, 29, 761, 1033 or 3301 | 14 | 11 +- 3 | 0.18 | null |
| T40 TOT | count mod 29 = phi(page) mod 29 | 49 | 33 +- 5 (jitter) / 36.7 (page shuffle) | 0.003 / **0.016** | lead, see below |
| T41 | clause-mark offsets, clause lengths in runes and words: prime, Fibonacci, 13, 17, golden section (13 cells) | all within 1 sd | | min 0.15 | null |
| T42 | ciphertext clause gematria sums prime | 33 | 27.6 +- 4.8 | 0.15 | null |
| T42 | ciphertext word gematria sums prime | 619 | 615 +- 19 | 0.42 | null |

Controls: planting primes into 30% of page counts gave P < 0.0001; planting prime clause offsets on 40% of pages gave
P < 0.0001; the same T42 code on the solved LP1 plaintext reproduced the known prime clause sums (40 vs 13.5, P 0.0002).
So the tests can see this kind of design when it is there.

**The totient cell.** The pre-registered jitter null is wrong for a mod-29 property on small numbers (a +-3 jitter of a
line count only visits 7 residues), so it overstates the hit. Re-run with the right null (shuffle each count across pages,
which asks exactly "does this page's count match this page's phi?"): pooled 49 vs 36.7, P 0.016. The largest single
contributor is the page's start offset in the LP2 stream matching phi(LP2 page) 6 times (P 0.046). Below the gate; logged.

**Solved pages for comparison** (not gated): LP1 counts are not special either, but the LP1 *ciphertext* clause sums are
prime more often than shuffles (23 vs 13.7, P 0.006). That follows from E1: the LP1 ciphers are Atbash/shift/Vigenere
on engineered plaintext and partly preserve prime clause sums. The LP2 ciphertext does not (P 0.15), as expected if the
LP2 cipher is a non-periodic stream.

## 3. Cicada biology

Only the brood cycles 13 and 17 (and 221 = 13 x 17, the year both broods emerge together) are distinctive enough to test,
and they are null everywhere above. Smaller biological numbers (5 eyes = 2 compound + 3 ocelli, 4 wings, 6 legs, 5 nymph
stages, 2 tymbals) were not tested on purpose: numbers under 10 match almost any count, so no test can separate design from
chance. The five-dot artwork groups and the 5-eye count are a nice match in words but cannot be scored.

## 4. Handed on

- R14 (page-15 grid = 3301 - p at indices F(n)+1): five stream variants sent to the "Mathematical analysis" thread for its
  per-page crib oracle (cyclic p mod 29, grid values, p - 1 as on AN END, the indices, sparse and cumulative prime keys).
- Leads for the residue ledger: totient page-count match (P 0.016); LP1 11-dot vs LP2 13-dot ornaments (untestable).
