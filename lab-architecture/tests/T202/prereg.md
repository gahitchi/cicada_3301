# T202: math key streams with a multiplier, k = a*term + b (mod 29), from any term at any rune, with the skip rule

Written 2026-10-03 ~17:25 local, before any real job. Thread "Architecting the research lab". User asked "what should we try now?" (17:07); pick #2.

**Question.** Is any stretch of LP2 (~200+ runes) encrypted with a classic number sequence mapped by k = a*term + b mod 29, a = 2..28, from an arbitrary term, with the key slipping by the skip rule? T211 covered a = 1 only (its listed blind spot).

**Cell.** key_class math_sequence; stream_start arbitrary_offset (also covers section starts and page 0); coin independent_coin; alphabet gp_order; plaintext order-free at the rune-pair level (see below).

**Streams.** T211's 18 streams, terms 0..49,999 (base-29 constants 0..39,999), from tests/T211/t211lib.py.

**Instrument (kernel sw4.c, T211's scorer).** Local alignment of LP2 against K = a*term mod 29 with the T211 unigram cell score log(29 f(p)), all 29 shifts b scored at once in one vectorised pass; exact skip-rule move (term j-1 discarded when K[j]-K[j-1] = c_i - c_{i-1}; b cancels) at log 0.8, kept doublet log 0.2. varb is vig with (-a, -b), so a = 1..28 x {vig, beau} = 56 passes cover every a, b and sign. Verified against sw2: identical scores and end cells on 4 plants. Order-free (unigram), so word shuffles and decoy breaks do not matter.
(First design, a b-free difference scorer sw3.c, was dropped before any real job: English adjacent-rune differences carry only ~0.05 nats per rune, and a 300-rune plant was not recovered.)

**Null.** Synthetic ciphertexts (held-out English, fresh uniform key, skip rule q 0.8, full LP2 length) aligned against primes, prime gaps and pi digits with the same 56 variants: 8 x 3 = 24 maxima. Randomness on the ciphertext side, so skewed streams cannot fake a hit.

**Gate.** Overall best real score over 18 streams vs "best of 18" drawn from a Gumbel fit to the 24 null maxima; P < 0.01.

**Controls (same pipeline, must beat the null max and land within 5 terms of the planted offset).** primes a=2 vig 150 runes; phi(n) a=5 beau 150; pi digits a=11 varb 100; Collatz a=17 vig 300; sigma a=23 beau 300; prime gaps a=28 varb 200. Random b each.

**Cost.** ~7 core-minutes per job (measured 8 s for 56 passes on 2,000 x 6,000), 48 jobs, about 1-1.5 h on 4 cores. Starts after T201 frees the cores.

**Odds (stated before the run).** Small: about 0.2% under our priors, 1-2% under the user's (math-pattern belief, a != 1 slice).

**Not covered.** Secret alphabet; terms beyond 50,000; non-affine maps f(term) (G8: untestable key-free).
