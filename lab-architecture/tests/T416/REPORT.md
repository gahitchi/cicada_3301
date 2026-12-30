# T416: toy per-word encrypters vs the word-sum parity label (23 Dec 2026)

Prereg: prereg.md (written before the run). Script: t416.py (300 draws per rule, about 1 min). Output: T416_output.txt, raw T416_raw.json.
ASSUMPTIONS: LP1 solved plaintext stands in for LP2's (tiled to 2,896 words, book-wide shuffle); key uniform mod 29; doublet-skip coin q 0.8; period-5 in-word key as the echo source.
Family: 5 rules x 2 measures = 10 cells (R5 is a demo, not counted). Nothing added after the run.

LP2: M1 echo split z 4.21 (even 73/1054, odd 31/1051); half A z 2.75 (38/533 vs 18/534), half B z 3.22 (35/521 vs 13/517). M2 odd-pair first-rune shares 2 of 529.

| Rule | M1 band (2.5-97.5) | LP2 4.21 | M2 band | LP2 2 |
|---|---|---|---|---|
| R0 fresh key | -2.30..+1.75 | out | 12..30 | out |
| R1 mode by plaintext parity | -1.73..+1.99 | out | 12..31 | out |
| R2 random mode | -1.81..+1.84 | out | 13..31 | out |
| R3 keep period-5 only if cipher sum even (one retry) | -0.51..+3.37 | out | 5..21 (346 pairs, LP2 529) | out |
| R4 redraw until cipher sum parity = mode (even = period-5) | +1.84..+4.92 | IN | 12..32 | out |
| R5 demo: R4 + odd words avoid a recent same-length odd word's first rune | +2.02..+5.04 | IN | 0..0 | (too strict) |

R4 halves: A +0.76..+4.16 (LP2 2.75 in), B +0.91..+3.85 (LP2 3.22 in). R4 echo rates: even 0.06-0.09, odd 0.02-0.05 (LP2 0.069 / 0.029).
Power: the planted R4 label is seen (z >= 3) in 216/300 draws whole book, 92/300 and 74/300 per half.

## Inference
- Any rule that never looks at the cipher word (R0, R1, R2) gives no parity split at all. So if the split is real, the encrypter computed the integer sum of each finished cipher word and acted on its parity. R3 (one look, one retry) is too weak. R4, an explicit parity flag (keep redrawing until even for "repeat-key" words, odd for "fresh-key" words), reproduces the split, both halves and both echo rates.
- No counted rule gives the first-rune avoidance: it needs its own output check (R5 shows one, but always-on gives 0, LP2 has 2, so a softer version).
- Both seams are the same kind of act as the doublet rule: the encrypter inspects its own output and redraws. Three output checks (no doublet; word parity flag; odd-word first rune) is the simplest reading.
- R4 is one member of the "output-parity" class; other members (a check rune, a word-level redraw) are not separated here. The stand-in and the period-5 echo source are assumptions.
