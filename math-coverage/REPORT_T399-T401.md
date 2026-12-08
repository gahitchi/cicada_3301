# T399-T401 report (8 Dec 2026). Pre-registration: PREREG_T399-T401.md. Script: scripts/t399_401.py (about 6 min). Output: T399_401_output.txt.
All counts are our own measurements on atomic/runes.csv (12,956 unsolved LP2 runes, 86 doublets, 63 inside words).

## T399 section run sizes (729 1145 1729 1903 1021 1433 1680 3008 308) vs 14 classes, 200,000 random page cuts
- Primes 2 (1021, 1433): 85,094 null cuts reach it. Cubes/squares/prime powers 1 (729): 23,600-40,774. Emirp 1 (1021): 50,868. Triangular, Fibonacci, Lucas, Mersenne, perfect, palindrome: 0. Union without Beatty and Cicada set: 3, 95,340 reach it. NULL.
- Cicada set {729, 761, 1033, 1729, 3301}: 2 (729, 1729), 182 null cuts reach it. NOT a lead: this set was fixed knowing 729 and 1729 are run sizes (T275 already filed them post hoc), so the test is circular.
- Design flaw owned: lower and upper Beatty sequences split all integers between them, so the pre-registered union with both covers every number (9/9 always).

## T400 doublet positions vs primes, triangular, squares, Beatty (phi), multiples of 12; gaps vs primes/Fibonacci/triangular
- 30 variants. Lowest: all doublets, 1-based position triangular 4 (A 2, B 2), 231 of 10,000 rotations reach it; in-word gaps prime 19 (A 9, B 10), 439 of 10,000. Neither passes the 1-in-1,000 bar; 30 variants make two at this level expected. Doublets at prime positions are FEWER than rotations (7 vs mostly more). NULL.

## T401 red-opening page numbers vs prime/Fibonacci/triangular/square (img, user page n-17, LP2 page index), exact count over the 55 other page starts
- Best: LP2 index prime 3 of 8 (3, 23, 53), exact chance of 3 or more 411,608 in 1,000,000. NULL.

Verdict: no prime, Fibonacci/golden, triangular or Beatty structure in run sizes, doublet positions or opening pages. Closed lanes: number classes on run sizes (T399), on doublet positions and gaps (T400), on opening page numbers (T401).
