# T208: hash chains from every book phrase as hex-digit key and coin (completes T206's own assumption)

Written 2026-10-04 ~11:05 local, before any real chunk. Thread "Architecting the research lab"; user: "go on with the research" (10:38).

**Assumption (ours, from T206).** The key and the escape both come from one hex digit stream (3/16 coin fits the 0.19 escape rate), the stream being a hash of a phrase from the book. T206 tried 4 named seeds; T130 tried these phrases with byte-sized coins only.
**Range.** 25,778 seed strings (T120 list: book phrases, headings, numbers) x MD5/SHA-1/SHA-256/SHA-512 x {chain: digest fed back raw; counter: H(seed + "0"), H(seed + "1"), ...} x rules {2 hex mod 29, 2 hex reject >= 232, 3 hex mod 29, 3 hex reject >= 4089} x signs {vig, beau, varb}, key used as is (no extra shift), starting at LP2 rune 0 or at one of the 13 drop caps, hex digit 0. Coin = 1 hex digit at a would-be doublet, any keep set.
**Instrument.** T205's swd kernel on the first 80 runes after the start against the first 320 hex digits (lane b = 0), unigram score. Bar (fixed, keyspace test): 30. Null calibration on 3,000 random hex streams: mean 9.1, sd 1.3, max 18.7; an 80-rune plant scores 37. Anything >= 25 is logged and decoded over 300 runes for reading.
**Controls.** 6 plants written with the literal program from random list seeds (random hash, mode, rule, sign, keep set, start), each found by the same sweep code over a 200-seed window.
**Cost.** ~35M alignments x 0.32 ms: about 1 h on 4 cores. **Odds (before the run):** about 0.1%.
**Not covered.** Seeds outside the list; hex text hashed again (hexdigest chains); other start points; secret alphabet.

**Control note (before the real run).** Two plants used "3 hex, reject >= 4089" and were found with the right seed, hash, mode, sign and start under "3 hex mod 29": over 80 runes no 3-hex value reached 4089, so the two rules give the identical key. Pass rule amended to match the rule's digit width (2 or 3): controls 6/6.
