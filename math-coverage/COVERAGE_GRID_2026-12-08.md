# Primes, sacred numbers and nature functions vs LP2 features: coverage grid (8 Dec 2026)
Built from the lab registry (records grepped for prime/sacred/nature terms: about 90 records), MEMORY closed lanes, nature-math NM1-NM4, sacred-numbers T150-T153, connected/PRIMES_map, riemann-check, elliptic-check T387, T282, T398, plus T399-T401 run today (REPORT_T399-T401.md).
Legend: test id = tested (all NULL/CHANCE unless noted). **GAP** = untested and testable. ~ = meaningless (too few values or forced by English/layout). (k) = tested only as a KEY stream, not as structure.

Columns: W word lengths/order | RD rune and doublet positions | SZ section/run sizes | LN lines per page | PG page/img numbers | RED red-rune positions | ORN ornament dots | DRW drawings | NB number blocks (img 32, base-60, hex) | SK 541/19 skips | S12 step 12

| object | W | RD | SZ | LN | PG | RED | ORN | DRW | NB | SK | S12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| primes, prime index | T175, T177, NM4 | T150, T41, T400; (k) T92 T112 T152 | T40, T275, T399 | T40, T297 | T40, T401 | T401 openings; single red runes **GAP** (small n) | T43, T300 (11/13/23 prime: fact) | ~ | PRIMES_map G5/G6, img 32 = p(F(n)+1) known | SKIP census (19, 541 prime: fact, no shared property) | ~ (12 not prime); T398 lags 13/17 |
| totient | NM4 | T236; (k) T92 T112 | T40, T86 | T40 | T86 (phi(page) mod 29: chance) | ~ | ~ | ~ | T402 | ~ | ~ |
| Fibonacci, golden ratio/angle | NM2 (all golden-angle and stride orders), T175 | T41, T164, T400 Beatty; (k) T87 | T40, T399 | T40 | T401 | ~ | T43 | SG1 (golden rectangle/spiral) | img 32 F-index known; T402 | SKIP census | NM2, T388 |
| Lucas | ~ | ~ (too sparse) | T399 | ~ | ~ | ~ | ~ | ~ | T402 | ~ | ~ |
| primitive roots, g^k mod p | NM4 (p 2897-3400) | (k) T112; Lehmer p > 6,500 HELD (user) | ~ | ~ | ~ | ~ | ~ | ~ | T402 | ~ | ~ |
| emirps, palindromic primes | ~ | (k) T152 | T399 | ~ | ~ | ~ | ~ | ~ | PRIMES_map G4 (no reversal pair), G5 (131, 151) | ~ | ~ |
| 3301/1033/1729/729/761 family | T282, T175 | T153 strides | T275 (729, 1729 post hoc), T399 (circular, see report) | T40 | T40 | ~ | ~ | ~ | LR2 G4 | ~ | T282 |
| Riemann objects (pi(x), Mertens, zeta zeros) | ~ | ~ | T-RH (listed, no test) | ~ | ~ | ~ | ~ | ~ | T-RH on printed numbers; T402 | T-RH (M(3301)=19: chance) | ~ |
| elliptic curves | ~ | ~ | T387 | ~ | ~ | ~ | ~ | ~ | T387; T402 | ~ | ~ |
| Mersenne, perfect | ~ | ~ | T275 (powers of 2), T399 | ~ | ~ | ~ | ~ | ~ | ~ | ~ | ~ |
| triangular, square, cube | ~ | T400 | T275, T399 | T40 | T401 | ~ | ~ | ~ | LR2 (no magic square) | ~ | ~ |
| Collatz, logistic map | excluded: seeded chaotic orders = generator class (key search rule) | (k) T34b/T211 sequences | ~ | ~ | ~ | ~ | ~ | ~ | ~ | ~ | ~ |
| phyllotaxis spiral | NM2 | T163, T164 (spiral paths, golden points) | ~ | ~ | ~ | ~ | ~ | SG1 | img 32 spiral is a fact (R40) | ~ | ~ |
| base-60 / hex readings | T177 | T206 (k) | ~ | ~ | ~ | ~ | ~ | ~ | M-J18, LR2-2, T289 | ~ | ~ |
| digits of pi, e, phi | T177 | (k) T25, T205 | ~ | ~ | ~ | ~ | ~ | ~ | ~ | ~ | ~ |
| Benford / Zipf (laws of natural numbers) | ~ (English) | ~ | ~ (9 values) | ~ | ~ | ~ | ~ | ~ | T402 | ~ | ~ |
| ornament dot positions/gaps vs primes/Fib | ~ | ~ | ~ | ~ | ~ | ~ | T43 descriptive only: gap statistic **GAP** (n small) | ~ | ~ | ~ | ~ |

## Real gaps left
0. CLOSED same day by T402 (REPORT_T402.md): base-60 block + AN END hex vs all rows, NULL.
1. (closed, kept for history) Base-60 block (img 66-68, 256 values) and AN END hex against totient, Riemann, elliptic, primitive-root, Lucas and Benford: the one column with several open cells. Blocked: no machine-readable transcription in the shared folder (riemann-check says so). Cheapest next step: transcribe once, then run all rows in one script.
2. Single red runes (not openings) vs primes/Fibonacci: small n, low power.
3. Ornament dot positions/gaps vs primes/Fibonacci: small n, low power.
Everything else in the grid is tested or meaningless. Lehmer g^k mod p with p > 6,500 stays held for the user.
