# PREREG T144: the shared opening of the p55 and p68 quotes

Thread "Where to move next", 2026-10-01 10:30 UTC. Written before any test below was run. This is a **post-hoc lead**: the pattern was noticed while reading T143 output, so the rarity number in §1 is descriptive. Only the tests in §3 carry gates.

## 1. Observation (post hoc)
- The 14-word quotes on page 55 (stream index 9811, word 2201) and page 68 (stream index 12522, word 2802) both open with the letter-level word lengths **5,7,2,3,4** (21 runes). This 5-word shape occurs nowhere else in LP2's 2,896 words.
- How likely is a chance match? Two random 5-word windows of LP2 share a shape with probability q = 6.2e-5 (English: Emerson 7.3e-5, Austen 6.9e-5). LP2 has 5 quotes with at least 5 words, so 10 pairs of openings, giving P ≈ 6e-4. Allowing any pair of quote edges (openings or closings) raises it to about 2.5e-3.
- There is precedent in the book. In LP1's Koan, quoted lines repeat word for word ("WHO ARE YOU WHO WISHES TO STUDY HERE", identical ciphertext on pages 4 to 6 because that section used a fixed substitution), and the master's replies open with the same words ("THAT IS ...").
- Ciphertext of the openings. p55 = 0,23,4,28,6,13,3,12,3,19,28,17,11,27,15,19,0,16,0,25,3. p68 = 28,14,26,12,4,3,13,15,5,25,19,12,9,11,18,0,15,18,0,24,21. Their difference d = c55 − c68 mod 29 is 1,9,7,16,2,10,19,26,27,23,9,5,2,16,26,19,14,27,0,1,11. It is zero at only one position.
- Cicada's own words: the only 5,7,2,3,4 phrase in their signed messages, solved LP and onion texts (about 15k words of prose) is **"THEIR MEANING IS THE ROAD"**, from the signed 2016 message ("Its words are the map, their meaning is the road, and their numbers are the direction"). The base rate is about 1 such phrase per 10k English words, so finding one in a 15k-word corpus is expected.
- Logged, not tested: the 4-word shape 10,3,7,3 occurs only twice in LP2, at 8 and at 12 words before the two quotes. The chance of some shared 4-word shape in the 12 words before two random points is 0.031.

## 2. Hypothesis and what follows without any test
H: both quotes begin with the same 21 plaintext runes (letter-level spelling, T110).
- Under H, a key that restarts at each quote (or depends only on position inside a quote) would give identical ciphertext. The ciphertexts differ at 20 of 21 positions, so H rules such keys out.
- Under H the key difference is fixed by the ciphertext alone, whatever the phrase is: k55 − k68 = d in modes 0 and 2, and −d in mode 1.
- Under a random key (OTP, MT19937, any cryptographic generator) H cannot be seen in the ciphertext at all. The tests below can only find the phrase if the key comes from a model they cover.

## 3. Tests
**A. Crib-free shared-stream search (covers every possible shared phrase).**
- For each candidate key stream S, find offsets o1, o2 such that S[o1+w+j] − S[o2+w+j] ≡ s·d[w+j] (mod 29) for 13 consecutive positions j < 13. Here w runs over 0..8 (windows inside the 21 runes) and s = ±1.
- Matches are found by joining 13-gram codes, so the search is exhaustive over all offset pairs.
- Streams:
  - Text running keys, letter-level and book spelling, forward and reversed. These are the 8 T143 sources with full text, the three fplib corpora, the 18 NLTK Gutenberg texts, the Brown corpus, the solved LP plaintext and Cicada's signed messages.
  - Number streams mod 29: primes, primes − 1, φ(n), σ(n), d(n), n², n³, triangular numbers, Fibonacci, Lucas, prime gaps, and the base-29 digits of π, e, φ and √2.
  - 340,691 OEIS sequences mod 29, concatenated.
  - The LP2 and LP1 rune streams themselves.
- Expected false matches: the sum over streams of |S|² × 18 / 29^13 (printed by the script; well below 1).
- **Gate:** any match is decoded at both quotes and extended 300 runes with the running stream. It is real only if the extension reads as English (T120 decoder score > 0.00), and then it is read.
- **Controls:** 24 planted cases. Each uses a random stream, random offsets and a random corpus 5,7,2,3,4 phrase followed by English text, encrypted with the skip rule (80% discard). Power is the share recovered. A discard at positions 8 to 12 of either quote blinds every window, so the expected power is about 70 to 80%.

**B. Crib tests.**
- The primary crib is THEIR MEANING IS THE ROAD.
- The exploratory cribs are the 320 distinct 5,7,2,3,4 phrases (no sentence break inside) from the T143 sources, fplib corpora, NLTK Gutenberg and Brown, about 4M words in all. They also serve as the null set.
- B1. T142 lattice state recovery at both quotes: Perl int(rand(29)) / drand48 and Java nextDouble, 3 modes, every coin model, 0 to 2 discard events, 1,911 hypotheses per quote, any seed and any stream position.
  - **Gate:** a state that reproduces all 21 crib runes and decodes above 0.00 over 300 runes; then read it.
  - **Controls:** 14 planted cases at the p55 position with phrase cribs (every generator and coin model, with and without forced events).
- B2. Key-fragment lookup: each crib's 21 key values per quote and mode, as exact 13-gram windows, looked up in the OEIS concatenation and every stream from A. This also covers short sequences that restart.
  - **Gate:** any exact 13-gram match is read.
- B3. Is the key English? Score the mean bigram log-likelihood of the 42 key values (both quotes, best of the 3 modes, letter-level or book-spelling model).
  - **Gate:** the primary crib ranks in the top 1% of the 321 phrases (rank ≤ 3). Any exploratory phrase above z = 4 is read.
- The short-word key oracle is not used as a test. With the key structure null (T100-T103), its posterior at a 2- or 3-letter word is just the word-frequency prior, so it cannot tell same-shape phrases apart. What it says at IS and THE is reported as a reading only.

## 4. Decision
- The result is NULL if no gate passes.
- A NULL does not refute H. It means the shared phrase, if it exists, is not keyed by any covered stream, by drand48 or Java with any seed (for the tested cribs), or by an English running key (for the tested cribs).

## 5. Runtime
A takes minutes. B1 takes 321 phrases × 2 quotes × about 1.2 s, about 13 minutes on one core.

## Amendment (2026-10-01 10:55, after the B1 controls, before any real run)
B1 control 2 (drand48, forced discard) recovered the true state, which decodes at 0.601, but read STRETCI for STRETCH at the discard. The decoder resolved an ambiguous discard inside the crib differently from the encryptor. The gate "all 21 crib runes" is therefore relaxed to **at least 19 of 21**; the decode > 0.00 condition stays. A random state matching 6 of the 8 runes beyond the lattice window has probability about 5e-8.

## Results (2026-10-01 11:15 UTC): NULL on every gate

| Test | Controls | Real result |
|---|---|---|
| A. Any shared phrase, key from a known stream (145 streams, 107M runes, every offset pair) | 19/24 planted cases found (the 5 misses had discards inside the windows) | No match. The only hits are the trivial ones where LP2's own ciphertext is used as the key at exactly the two quotes. Expected false matches were 7e-4. |
| B1. Lattice state recovery, Perl/drand48 and Java, any seed and position | 14/14 | THEIR MEANING IS THE ROAD: no consistent state at either quote. Over all 321 phrases × 2 quotes, 25 states fit the 13-rune window (chance level, about 0.06 per run expected), and none reproduces more than 11 of the 21 crib runes. 0 pass. |
| B2. Exact 13-gram lookup of the crib key values (17,334 queries) in all streams incl. 340,691 OEIS sequences | planted running key found | 0 hits |
| B3. Is the key English? | planted running key z 5.72, rank 1 | The primary ranks 272/321 (z −1.03). The top phrase is at z 2.88, which is what the maximum of 321 draws gives by chance. |
| Short-word oracle (reading only) | n/a | Its posteriors at the IS and THE positions are identical at both quotes (e.g. P(I) 0.173, P(S) 0.012), because it is the word-length prior. It cannot tell phrases apart. |

Notes:
- fpylll's double-precision CVP hung on some targets (a "possible infinite loop in Babai" warning) and stopped the first run at phrase 80. It was replaced by Babai in 256-bit mpfr on a cached LLL basis. That solver agrees with the T142 solver on 300/300 test instances, and the controls were re-run (14/14) before the real run.
- **What this rules out:** if the two quotes share their opening, the key is not any covered stream at any two offsets: the texts as running keys, both spellings and directions; the number sequences; base-29 constants; OEIS; LP itself. It is also not a key that restarts at each quote.
- For THEIR MEANING IS THE ROAD in particular (and for the 320 corpus phrases), the key is not Perl/drand48 or Java at any seed or position, and not an English running key.
- **What stays open:** H itself. Under a random-looking key (MT19937, a cryptographic generator, a one-time pad) a shared phrase leaves no trace in the ciphertext. The shape match stays a logged post-hoc lead (P about 6e-4 for a chance match of quote openings, with precedent in the LP1 Koan's repeated lines).
- Files: t144/ (phrases.json, partA_*.json, partB_*.json, logs; streams/streams.npz is the 145-stream cache, 42 MB). Scripts: scripts/t144lib.py, t144_phrases.py, t144_partA_shared_stream.py, t144_partB_cribs.py.
