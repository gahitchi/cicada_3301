# T209: each word keyed by the hash of the previous plaintext word (own assumption, key source named)

Written 2026-10-04 ~11:40 local, before the LP2 run. Thread "Architecting the research lab". Parallel lane while T208 runs.

**Assumption (ours).** T207 showed LP2 alone cannot say more about the key, so the assumption must name a source. Ours: a plaintext-feedback hash key. Each word's key digits are the hex digest of the previous plaintext word (MD5/SHA-1/SHA-256/SHA-512; word written in Latin letters or as runes), read 2 or 3 hex digits per key value (mod 29, with or without rejection), LP2's skip rule with the coin as the next hex digit (any keep set). Such a key looks random, needs no shared pad, leaves no key printed anywhere, and makes the doublet rule natural. It assumes LP2's word breaks are real.
**Test.** From each of 60 starts (rune 0, drop caps, page starts), guess the plaintext of that word (every word of the right length from a 30,000-word English vocabulary, letter spelling). The rest of the chain is then forced: decrypt the next word with H(guess), keep it only if it is a dictionary word, continue up to 10 words. Evidence = sum over forced words of -ln(dictionary words of that length / 29^length).
**Bar.** 25 nats. Null: random ciphertext with LP2's word lengths, all starts and variants: max 13.2 and 13.6 (2 runs). Controls: 4 plants of 10 words (one per hash, both word forms, 4 rules, 3 signs): evidence 126, 87, 50, 54, all over the bar.
**Cost.** About 3 minutes. **Odds (before the run):** about 0.1-0.3% (feedback keys sit in a small prior class, but this exact form was never tested).
**Not covered.** Book spelling (TH/EA runes), feedback from ciphertext words or from more than one previous word, decoy word breaks.
