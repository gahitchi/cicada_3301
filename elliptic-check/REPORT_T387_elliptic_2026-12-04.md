# T387 LP printed numbers as elliptic-curve parameters (4 Dec 2026)
Structure only, no key search, no decryption. Run time about 12 min of the 30-min cap. Tool: PARI/GP (cypari2). LMFDB was not reachable and the Cremona tables are not installed, so conductors were computed directly instead of looked up.

## Numbers tested (28)
3301, 1033, 29; img 32 grid |3301 - p(F(n)+1)| for F = 0..987 (16 values: 708, 1206, 1820, 2472, 2838, 3038, 3152, 3222, 3258, 3278, 3288, 3294, 3296, 3298, 3299, 4516); section rune counts 729, 1145, 1729, 1903, 1021, 1433, 1680, 3008, 308.
NOT covered: the 256 base-60 values and the 988 hex lines (no value transcription in the project folder).
Control: each LP number against its nearest neighbours of the same kind (prime vs prime, composite vs composite, LP numbers excluded).

## Own measurements
A. Small curves over Q (17,638: all a-invariants in -2..2, and y^2 = x^3+ax+b with |a|,|b| <= 60).
- Conductor equal to an LP number: 0 curves. 20 neighbour sets: 6 to 49. No LP number is a small curve's conductor.
- |4a^3+27b^2| or |discriminant| equal to an LP number: 20 (708 x4, 729 x2, 1680 x2, 3222 x8, 3299 x4). 20 neighbour sets: 8 to 50. Middle of the range.

B. Group orders #E(F_p), y^2 = x^3+ax+b, |a|,|b| <= 10.
- p = 29: 12 curves with #E = 29 (anomalous). 20 neighbour primes: 2 to 40. Middle.
- p = 1033: 4 anomalous curves. 20 neighbour primes: 0 to 4 (two neighbours also 4). Ties the top, not above it.
- p = 3301: 0 anomalous (neighbours 0 to 6); orders landing on LP numbers: 6 (3258 x4, 3298 x2), neighbours 13 to 48 (lower than all).

C. Reverse: for each LP number N, small curves (|a|,|b| <= 5) over any prime in N's Hasse window with exactly N points, vs 10 neighbours.
- Above all 10 neighbours: 2 of 28 (1680: 40 vs max 23; 708: 33 vs max 25). Both have many small factors (1680 = 2^4.3.5.7, 708 = 2^2.3.59), which makes a number a common group order. 1033 ties its top neighbour (14). 3301: 2 (neighbours 2-12, lowest).
- About 2 to 3 of 28 would sit above all 10 neighbours by luck alone, so 2 is what chance gives.

D. 1729 and 3301/1033 together: 3301 and 1033 are not sums of two cubes (searched |x|,|y| < 20); both are 1 mod 12. No shared curve, conductor or order linking 1729 with 3301 or 1033 turned up in A to C.

## Other people's facts (not measured here)
- 1729 = 1^3+12^3 = 9^3+10^3 (Ramanujan taxicab); 1728 appears in the textbook j-invariant formula; Ono and Trebat-Leder (2015) tied Ramanujan's 1729 notes to elliptic curves / K3 surfaces. Widely known; 1729 being a section count is LP2's own number (s3 run).
- Anomalous curves (#E = p) are a known weak class in EC cryptography (Smart attack). Not evidence for LP.
- I did not check whether the Cicada community has discussed elliptic curves for LP.

## Inference
Nothing in A to D separates LP's printed numbers from their neighbours: no LP conductor, discriminant hits and group-order hits within the neighbour ranges, and the two high counts in C are explained by small factors. Verdict: NULL at this depth. Closed lane: LP printed numbers as small elliptic-curve parameters (conductor, discriminant, group order, anomalous count). Base-60 values and hex lines remain unchecked.
