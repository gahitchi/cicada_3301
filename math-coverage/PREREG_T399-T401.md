# Pre-registration T399-T401 (8 Dec 2026, written before any count was run)
Data: atomic/runes.csv, LP2 = 12,956 runes img 17-72 in reading order. Halves A img 17-44 (runes 0-6,760), B img 45-72.
Classes fixed now (C): primes; prime powers p^k k>=2; squares; cubes; triangular; Fibonacci; Lucas; Mersenne 2^k-1; perfect; decimal palindromes; emirps; lower Beatty floor(n*phi); upper Beatty floor(n*phi^2). Cicada family F = {729, 761, 1033, 1729, 3301}.

## T399 section run sizes (9 runs: 729 1145 1729 1903 1021 1433 1680 3008 308)
Score: runs in the union of C plus F; and per class. Null: 200,000 random cuts of the book into 9 runs at page starts (8 of the 55 page starts after img 17). Report how many null cuts reach the LP2 score. Variants: 14 classes + union = 15.

## T400 doublet positions (86 adjacent equal runes; 63 inside a word)
Position = index of the first rune of the pair, 0-based and 1-based. Score: doublets whose position is in a class (primes, triangular, squares, lower/upper Beatty, multiples of 12; Fibonacci listed but too sparse to test). Gaps between consecutive doublets: count in primes / Fibonacci / triangular. Null: 10,000 cyclic rotations of the doublet set (keeps spacing) for positions; 10,000 random sets of 86 from the 12,955 slots for gaps. Both halves. Variants: 6 position classes x 2 offsets x 2 sets + 3 gap classes x 2 sets = 30.

## T401 red-opening page numbers (img 17 20 25 32 40 44 50 57 71; user pages n-17; LP2 page index)
Score: openings (excluding fixed first) whose number is prime / Fibonacci / triangular / square, in 3 numberings. Null: exact hypergeometric over the 55 other page starts. Variants 12.

Bar: a cell counts as a lead only if the null reaches it in fewer than 1 in 1,000 AND both halves point the same way; with 57 variants about 0.06 false leads expected at that bar.
