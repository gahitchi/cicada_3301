# Decryption schema of the solved Liber Primus sections (2026-09-28)

Published page: https://claude.ai/artifact/27jTZBtLSEqLpo7F1vPj2L (source page/decryption-schema.html, built from page/template.html by scripts/build_page.py)

- scripts/decrypt_solved.py: re-decrypts all 9 solved sections from the iddqd master transcription; finds literal-F positions blind (beam search, rune bigrams from keyless pages); checks vs solved_plaintext_runes.json. All 9 match 100%.
- scripts/squares.py: KNOW THIS squares, p3 = 1033 magic (words as GP prime sums), p14 = 3301 magic.
- results/sections.json, plaintexts.txt, squares.txt.

Methods: p0 Atbash; p1-2 Vig DIVINITY (p=c-k, continuous, 11 literal F: 48,74,84,132,159,160,250,421,443,465,514); p3 plain; p4-7 Atbash+3; p8-11 plain; p12-13 Vig FIRFUMFERENFE (literal F 49,58; wiki's 56 is a typo); p14 plain; p71 phi(prime) stream (literal F at 56, 84 primes to 433); p72 plain.
Rule: every plaintext F is a bare rune that skips the key (11/11, 2/2, 1/1).
