# T203: the solved book as the key, from any point (LP1 ciphertext, LP1 key stream, LP1 plaintext), k = a*x + b, skip rule

Written 2026-10-04 ~02:50 local, before any real job. Thread "Architecting the research lab". User asked "so, what now?" (02:38).

**Question.** Is any stretch of LP2 (~100+ runes) keyed by a stretch of the solved part of the book itself, read as numbers: the LP1 ciphertext as printed, the key values LP1 actually used (cipher - plain), or the LP1 plaintext, forward or reversed, wrapping around, from any rune, mapped by k = a*x + b mod 29 (a = 1..28, every b), any sign, with the skip rule?
Why: "key inside the book" is the user's main belief. T60 used printed words as keys at section starts only; T190 used solved plain/cipher streams under a secret alphabet with locked offsets or 0-15 offsets at starts; T144 used "LP itself" only for the p55/p68 quote crib. No test aligned LP2 against the solved book's ciphertext or key stream at every offset with the skip rule and a multiplier. The IoC argument (B5) excludes English running keys but not the LP1 ciphertext or key stream, which look random.
**Streams (from atomic/runes.csv, LP1 = 2,797 runes, pages 0-14):** cipher value; key value (cipher - plain mod 29); plain value; cipher value mapped to its gematria prime mod 29. Each forward and reversed, doubled so the key may wrap: 8 streams of 5,594 terms.
**Instrument.** T202's sw4 kernel (T211 unigram score, all 29 shifts per pass, 28 multipliers x {vig, beau}; varb included as vig with -a, -b; exact skip move; coin-agnostic in practice since each doublet may be kept or skipped at fixed costs).
**Null.** Synthetic ciphertexts (held-out English, uniform key, skip rule, full LP2 length) against the cipher-forward and key-forward streams: 12 x 2 = 24 maxima. **Gate:** best real over 8 streams vs Gumbel best-of-8, P < 0.01.
**Controls:** 4 plants (cipher fwd a=1 vig 150 runes; key fwd a=7 beau 120; plain rev a=13 varb 150; prime-mapped fwd a=3 vig 100), must beat the null max and land within 5 terms of the planted offset.
**Cost.** About 15 min on 4 cores. **Odds (before the run):** about 0.1% under our priors, about 0.5% under the user's.
**Not covered.** Secret alphabet; LP1 read in other orders (by page image, by line); the LP2 solved 180 runes (too short).
