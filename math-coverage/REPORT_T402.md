# T402 report: base-60 block and AN END hex vs number objects (8 Dec 2026)
Pre-registration PREREG_T402.md; transcription check VERIFY.md; data data/; script scripts/t402.py (16 s); full output T402_output.txt.

Our measurements:
- The base-60 block is 256 values, all in 0-255 (max 4F = 255): 256 bytes. 161 distinct, about what random bytes give (162). Community transcription had 5 case errors (I/l/L, s/S, i/I); corrected against the images.
- A membership (13 classes): nothing above chance. Highest: zeta-zero floors 118 vs 106 expected (7,285 of 100,000 random sets reach it); squares 20 vs 16 (18,212). Below chance: palindromes 25 vs 35 (3,738 sets are as low), primes 46 vs 54 (12,336), cubes 3 vs 7.
- B Benford: as far from Benford as random bytes (chi2 61.0, null median 60.6).
- C sequence relations (13): Fibonacci recurrence mod 256 once, mod 60 8 times (633/10,000 shuffles reach), Collatz 0, totient chain 1, constant ratio mod p (powers of a primitive root) at most 6 in a row-pair count (1,225/10,000 at p = 257). NULL.
- D elliptic curves (18): at most 7 of 128 points on one curve (p 257 and 271; 19 and 11 of 200 shuffles reach). NULL.
- E 3301/1033/761/1729/729 as 16-bit words: 0. F prime row sums: 4 of 32 (13,787/20,000).
- Hex control (64 bytes): also null; its lowest result (zeta floors 15 vs 26.5, 216/100,000 as low) shows a 1-in-500 outcome comes from a hash too.
Verdict: with 47 variants, nothing passes the 1-in-1,000 bar on the block. The base-60 block behaves like random bytes for every object in the grid. Closed lane: number objects on the base-60 block and the AN END hex.
Inference (not measured): 256 random-looking bytes printed in base 60 fit a ciphertext, a key or a hash better than a number-theoretic object.
