# T211: math key streams starting at any offset, any rune, with the skip rule (local alignment)

Written 2026-10-03 ~14:20 local, before the LP2 run. Thread "Other lanes to close while tests run".

Question: is any stretch of LP2 (a section, a page, or any run of ~100+ runes) encrypted with a stretch of a classic number sequence mod 29, starting at an arbitrary term, not necessarily at a section start, with the key slipping by the skip rule?
Why: under the user's priors math streams hold the most testable belief; earlier sweeps (T92, T112, T150-T153, T190) tied stream starts to section starts / pages / headings or fixed offset ranges (T112: offsets 0-19,999 at 61 starts).
Hypothesis cell: key_class math_sequence; stream_start arbitrary_offset (any stream term 0..49,999 meets any LP2 rune); coin independent_coin; alphabet gp_order; key map k = (term + shift) mod 29 with shift 0..28; signs vig, beau, varb.
Streams (18): primes, primes-1, prime gaps, primes mod 1033, primes mod 3301, prime running sum, pi(n), phi(n), sigma(n), Collatz steps, partitions p(n), Beatty floor(n*phi), floor(n*pi), floor(n*e), base-29 digits of pi, e, phi, sqrt2 (40,000 digits).
Instrument: local alignment (Smith-Waterman) of LP2 against the stream, kernel sw2.c. Cell = rune i decrypted with term j; score log(29 f(p)) with f the English rune frequency (half letter spelling, half rune spelling). Moves: next term; or skip one term when that term would have repeated the previous printed rune (exact skip-rule check, log 0.8); a kept doublet costs log 0.2. Order-free (unigram), so word shuffles, decoy breaks and in-word letter order do not matter.
Statistic: per stream, best local alignment score over 3 signs x 29 shifts.
Null: synthetic ciphertexts (held-out English, fresh uniform key, same skip rule, q 0.8, full LP2 length) aligned against primes, prime gaps and pi digits with the same 87 variants: 8 x 3 = 24 null maxima. Randomness sits on the ciphertext side, so a skewed stream cannot fake a hit (the T190 trap).
Gate: overall best real score over 18 streams vs the null of "best of 18" drawn from a Gumbel fit to the 24 null maxima; P < 0.01. Per-stream values reported.
Planted controls (same pipeline, best over 87 variants, must beat the null max and land within 5 terms of the planted offset): primes offset 30,000 / 300 runes / beau shift 7; prime gaps offset 12,345 / 150 runes / varb; pi base-29 digits offset 25,000 / 100 runes / vig shift 3; phi(n) offset 40,000 / 300 runes / vig.
Power probe before the gate: a 100-rune primes plant scored 50.6 and a 300-rune plant 143, against ~18.6 for real LP2 at one variant.
Cost: 46 jobs x ~9 min on 4 cores, about 2 h, finishing ~16:30 local.
Not covered: a multiplier (k = a*term + b with a != 1), a secret alphabet (T190 did that at section starts), streams beyond term 50,000, plaintext with near-flat letter frequencies.
