# Primes across the whole work (2026-10-19, leads round 3)

> **Correction, 30 Dec 2026:** the statement here that LP2 has no 3301 / 1033 pair covers digits only. The cuneiform on img 50-56 (LP2 pages 33-39) reads 17,13 and 55,1 in base 60, which is 1033 and 3301. See `page-by-page-reading/READING_every_page_2026-12-30.md`.

User 19 Oct: "primes are sacred and are the base of the whole work." This file maps every prime operation we already hold by place, then turns each one missing from LP2 into a lead with one quick observation. No old test was redone. Raw counts and positions only.
Sources: research map (closed lanes; R14, R18, R23, R27, E1, F12, F16, J8, J10, J16), operations catalogue, cicada-official/ISO_PATTERNS_2026-10-19.md, research-map/LP_release_2014.md, connected/LEADS_round2_2026-10-19.md. Checks: inline python on atomic/chars.csv, which took seconds.

## 1. Prime operations by place
Y = seen, - = not seen, ? = cannot be told without a reading.

| # | operation | LP1 | LP2 A (17-44) | LP2 B (45-72) | AN END (73) | disc | Twitter / onions |
|---|---|---|---|---|---|---|---|
| 1 | rune = prime value (GP), summed into a number | Y (img 5: word sums are entries of the 1033 square) | ? | ? | Y (rune values) | - | Y (onion 2 comment: GP sum 761) |
| 2 | clause sums are prime (E1) | Y | ? (plaintext needed; ciphertext sums null, F16) | ? | - | - | - |
| 3 | magic square with a prime line sum | Y (1033 img 5; 3301 img 16) | - (img 32 not magic) | - (base-60 not magic) | - | - | Y (1033 square hidden in 05.jpg) |
| 4 | prime and its digit reversal, 3301 / 1033 | Y (the two squares) | - | - | - | Y (pauses at 1033 and 3301) | Y ("33010" cycle holds both; onion comments 1033 then 3301) |
| 5 | palindromic prime | - | - | - | - | Y (560.13 and 560.17 sizes) | Y (handle 1231507051321) |
| 6 | selection from the prime list | - | Y (img 32: primes at Fibonacci index + 1) | - | Y (every prime in order) | Y (prime_echo, every prime up to 3301) | Y (telnet list with rows 3-20 removed, R18) |
| 7 | 3301 minus a prime | - | Y (img 32) | - | - | - | - |
| 8 | totient of a prime, mod 29 | - | - | - | Y | - | - |
| 9 | prime count of a figure or object | Y (11-dot ornaments) | Y (13-dot; five dots) | Y (13-dot; three-dot row) | Y (five dots) | Y (66,601 sectors; 560.13/560.17 sizes; 8,563 repeats of "33010" in b64.txt) | Y (8,563 "33010" repeats) |
| 10 | file names that are primes / prime indices | Y (img 14-16 served as 107, 167, 229 = 28th, 39th, 50th primes, R27) | - (0.jpg-57.jpg) | - | - | Y (names 13, 17, 761, 3301) | Y (1033.jpg) |
| 11 | the prime shown in red | - | Y (img 32's red first term 3299, see 3.1) | - | - | - | - |

- LP2 half A holds three prime operations (6, 7, 11), all on the one img 32 block. LP2 half B holds none apart from dot counts (9).

## 2. LP2 gaps as leads
| lead | quick observation | result | verdict |
|---|---|---|---|
| G3 magic square with prime sums | line sums of img 32 and base-60 | done in round 2: neither is magic | DROPPED |
| G4 3301 / 1033 reversal pair | reversal in LP2 numbers | done in round 2: none in img 32, base-60, hex or red numbers | DROPPED |
| G5 palindromic prime in LP2 numbers | which values are palindromic primes | img 32: none. base-60: 131 (position 177) and 151 (position 223), the only two-digit-or-longer palindromic primes; both are also entries of LP1's 1033 square (131, 151) | logged, one instance, not followed |
| G6 a selection from the prime list in half B | base-60 values that are primes, in order | 45 of the 256 values are prime (29 different primes); page 66: 14 of 80, 67: 20 of 104, 68: 11 of 72. Never two consecutive primes next to each other; no ascending prime run | DROPPED |
| G3b prime line sums in half B | row and 16 x 16 line sums | 2 of 32 text rows sum to a prime (img 67 row 0 = 971, img 68 row 6 = 1229); no 16 x 16 row or column sum is prime; total 33035 not prime. img 32: one row sum is prime (12713, row 2) | DROPPED (no rule) |
| G8 totient in LP2 numbers | does a printed value equal phi of another | img 32 row 2 reads 3299, 3298: 3298 = phi(3299). Follows from the chain itself (3301-2, 3301-3), so not separate | DROPPED |
| G10 prime file names in LP2 | release names | LP2 came as 0.jpg-57.jpg, plain numbering | DROPPED (already seen) |
| G2 prime clause sums in LP2 | needs plaintext | undecidable without a reading (R10, G9) | HELD for later |

## 3. Held observations
### 3.1 The red number of img 32 is the block's only prime (EXPLAINED, coordinator note 19 Oct)
- Mechanism: each entry is 3301 - p; for every odd prime p the difference is even, so only p = 2 can give a prime. 3299 is simply the chain's first entry (likely why it is red). 3299/3301 being twin primes is a property of 3301 itself and is likely known.
- Of img 32's 16 values only 3299 is prime. It is the one term printed in red, and 3299 = 3301 - 2, so 3299 and 3301 are twin primes.
- Not found in the research map or lab files (searched "twin prime").
- Halves: half A only. Half B's red numbers are the list numerals 1-5 (2, 3 and 5 are prime, by size).

### 3.2 Half A has prime operations, half B has none
- Half A: selection from the prime list, 3301 minus a prime, red prime (img 32). Half B: base-60 block and list, with no prime operation found (G6, G3b).
- This matches the earlier split: half A works with numbers it shows (spiral of 3301 minus a prime), half B converts and counts (base-60, numbered list).

## Summary
Explained: 3.1 (red 3299 = only prime in img 32, forced by 3301 - odd prime = even). Held: 3.2 (prime operations only in half A), G2 (prime clause sums, needs a reading). Dropped: G3, G3b, G4, G6, G8, G10. Logged: G5 (131 and 151 in base-60 also occur in the 1033 square).
