# T41 drop caps as pointers to decryption-relevant lines (pre-registered 2026-09-30, before any run)
User idea (2026-09-30): the red drop caps point to the lines that matter for decrypting the unsolved pages.

Drop caps in book order (image: rune, index, GP prime): 01 R, 03 U, 04 B, 06 W, 09 W, 10 TH, 13 S, 13 A, 14 A, 16 A, 73 AE, 74 P
(from decoded-pages-inventory; the drawn rune is the cipher rune). Unsolved lines = 594 lines of LP2 pages 15-70 (atomic runes.csv), numbered in book order.

## Line score (fixed before running)
For each line, try a fixed family of decryptions and keep the best mean log-probability per rune:
shifts p=c-s (29); Atbash+shift p=28-c+s (29); Vigenere keys printed in the book (DIVINITY, FIRFUMFERENFE, CIRCUMFERENCE) and the drop-cap key,
every phase, p=c-k and p=c+k; totient stream p=c-(prime_j - 1) starting at j=0..199.
Two detectors: letter-level English trigram LM (TH = 2 runes) and digraph-English trigram LM (TH, EO, NG, OE, AE, IA/IO, EA = 1 rune),
both trained on NLTK Gutenberg minus chesterton-thursday (held out for calibration).

## Readings (each run once)
A. Rune index as line number: on every unsolved page, line (index mod number of lines) for each drop cap's index.
B. GP prime as book-wide line number: unsolved line #p (1-based) for each distinct prime.
C. Matching page: k-th drop cap (k=0..11) -> k-th unsolved page, line = index mod its line count.
D. Drop-cap position: the line each drop cap starts on in its own page -> that line on every unsolved page.
E. Drop-cap sequence as a key: 12 values (and the 12 primes mod 29) as a Vigenere key over each unsolved page from its first rune,
   p=c-k, p=c+k, Beaufort, with and without the LP1 literal-F rule; statistic = best page score. Null: 2,000 random 12-value keys, same search.
F. Spelled message: transliteration only, reported, not tested.

## Statistic and null
A-D: mean over the selected lines of the best line score. Null: 10,000 draws of the same number of random unsolved lines.
Positive control: 12 (and 9) random lines replaced by held-out English enciphered with a random family method; must give P<0.01.
PASS: P < 0.001 (0.01 Bonferroni over 5 readings x 2 detectors). Any pass then goes to reading the decoded text.

---
## RESULTS (run once, 2026-09-30) — ALL NULL

Detectors: letter trigram LM (TH = 2 runes) and digraph/book-spelling LM (TH, EO, NG, OE, AE, IA/IO, EA = 1 rune); NLTK Gutenberg, chesterton-thursday held out. Calibration on 22-rune windows: letter English -2.32 vs random -5.32; digraph -2.42 vs -5.69.

| Reading | lines | P letter | P digraph |
|---|---|---|---|
| A rune index mod line count, every unsolved page | 358 | 0.216 | 0.180 |
| B GP prime as book-wide unsolved line | 9 | 0.870 | 0.455 |
| C k-th drop cap -> k-th unsolved page | 12 | 0.664 | 0.775 |
| D drop-cap start line (0,7,6,2) on every page | 206 | 0.726 | 0.747 |
| E drop-cap sequence as Vigenere key (first 150 runes/page, 2,000 random keys) | – | 0.397 | 0.641 |

Positive control: planted enciphered English lines (n = 9 and 12) detected 100%, median P 0.0005, both detectors. E control: English page keyed with drop caps recovers -2.24 (letter) / -2.80 (digraph), far above the real -4.75 / -5.18.
Top single lines overall are 3-5 rune stubs (p21 l3, p54 l5, p68 l8) that score well by chance.
F (spelled message, report only): drawn runes R U B W W TH S A A A AE P; plaintext first letters A W W A A TH S A A A A P. Spells nothing.
Gate P<0.001 not approached. Builds on T39 (red headings as key restarts, inconclusive) and the p33/p39 lines 7-8 test (null) without repeating them.
Files: scripts/lm.py, scripts/t41.py, scripts/t41e.py, line_scores.json.
