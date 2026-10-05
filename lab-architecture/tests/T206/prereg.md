# T206: the whole key from a hexadecimal digit stream, the skip coin being the next hex digit (own assumption)

Written 2026-10-04 ~05:10 local, before any real job. Thread "Architecting the research lab". Follows T205 (decimal digits, NULL).

**Assumption (ours).** LP2 keeps a would-be doubled rune 19.2% of the time (86 of ~447; 95% interval about 0.155-0.23). A hex digit kept when it is one of 3 values gives 3/16 = 18.75%, the closest simple fraction. Computer-made key material (hash output, hex expansions) is naturally hex. So: one hex digit stream made both the key (2 or 3 hex digits mod 29, with or without rejection) and the escape (one hex digit read at a would-be doublet). T130 swept hash streams with byte-sized coins; a half-byte coin shifts every later key read by one nibble, so T130 does not cover it.
**Streams.** Hex expansions of pi, e, phi, sqrt2 (200,000 hex digits). Hash chains (raw digest fed back, as T130), 40,000 hex digits, SHA-512 and SHA-256, seeded with the AN END SHA-512 digest, the 3301 PGP fingerprint, "3301", "LIBER PRIMUS" (8 streams; a small named-seed slice, not a seed sweep).
**Rules.** 2 hex mod 29; 2 hex reject >= 232; 3 hex mod 29; 3 hex reject >= 4089. Any shift, 3 signs, any start digit and LP2 rune.
**Instrument.** T205's swd.c (exact digit consumption, any keep set). Checked on a plant (3 hex reject, beau, keep {3,9,14}): exact end recovered, score 62.9.
**Null / gate.** Synthetic ciphertexts vs pi-hex and one hash stream x 4 rules x 3 reps = 24 maxima; best real over 48 cells vs Gumbel best-of-48, P < 0.01.
**Controls.** 6 plants with the literal program (random keep set of 3, start, b, sign, rule); pass = beat null max, end within 5 runes and 20 digits.
**Cost.** About 1 h on 4 cores. **Odds (before the run):** well under 1%.
