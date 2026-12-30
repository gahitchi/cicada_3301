# T421: a toy whose rule looks at its own output, for the near-even equality (30 Dec 2026)
Prereg: prereg.md (before the run). Script t421.py; 200 draws per rule, about 1 min. Output T421_output.txt, raw raw_*.npy.
Toy = T417 build (LP1 stand-in, book-wide shuffle, coin 0.8, R4 parity flag, period-5 key in even words, C1 first-rune check at 0.9). ASSUMPTIONS: stand-in, period-5 echo source, R4, C1.
Family: 5 rule settings x 6 measures, as frozen; 2 extra settings (O1 0.02, 0.03) added after seeing the grid, labelled post-hoc.

LP2: M1 4.21 | M2 2 | M3 86 | M4 +7.2 | M5 -0.02 | M6 -6.2 (rank 1 minus mean of ranks 2-4, per 1,000).

| Rule | M1 echo split | M2 odd first-rune | M3 doublets | M4 near-even equality | M5 difference profile | M6 rank shape |
|---|---|---|---|---|---|---|
| O0 none | 1.88..5.00 in | 0..5 in | 65..97 in | -4.0..+3.8 OUT | -0.41..+0.38 in | -8.1..+7.6 in |
| O1 copy x 0.05 | in | in | in | +14.2..+22.6 OUT | in | -1.2..+17.6 OUT |
| O1 copy x 0.10 | in | in | in | +31.7..+43.6 OUT | in | OUT |
| O1 copy x 0.20 | in | in | in | +71..+87 OUT | in | OUT |
| O2 key pool 0.3 (T417 model) | in | in | in | +1.5..+10.7 in | +0.01..+0.63 OUT (5/200 as low as LP2) | +2.8..+20.2 OUT (0/200) |
| post-hoc O1 copy x 0.02 | in | in | in | +3.1..+12.3 in | -0.40..+0.39 in | -4.8..+10.9 OUT (3/200 as low) |
| post-hoc O1 copy x 0.03 | in | in | in | +6.0..+15.2 in | in | OUT (0/200) |

O1 = for each of the first 5 places of an even word, with probability x the cipher rune is copied from the same place of a random even word among the last 5 words (the key is then whatever makes it decrypt).

## Inference
- No frozen setting fits all six. Key reuse (O2) is now ruled out twice: it leaves the plaintext-difference pattern (M5) and puts the excess on the next even word (M6).
- Copying cipher runes from a recent even word at about 2 in 100 places fits five of six measures, including the missing difference pattern. It misses the rank shape: LP2's next even word carries less than the ones after it, which a copy from "any recent even word" does not give (3/200). A copy that skips the immediately previous even word would fit, but that is a fitted guess, not tested.
- M6 is noisy (even O0 reaches LP2's value 16/200), so the rank shape is the weakest of the six.
- Reading: the near-even equality is best explained on the output side (the encrypter choosing cipher runes it had recently written), like the doublet rule and the first-rune check. Status: HINT, one post-hoc parameter.
