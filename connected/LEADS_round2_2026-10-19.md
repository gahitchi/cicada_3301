# Leads from above, round 2 (2026-10-19)

Sources: lab-architecture/OPERATIONS_catalogue_2026-10-15.md, tests/T290/REPORT.md (T319-T322), sacred-geometry/REPORT_SG2_2026-10-17.md, cicada-official/ISO_PATTERNS_2026-10-19.md. Old leads checked: connected/LEADS_from_above_2026-10-15.md, research map (H1 and T173 already closed word/book-order reversals). Data: atomic/chars.csv (digits, latin, word prime sums). All checks ran in seconds. Raw counts only.

Input from the disc (ISO pass): 560.13 and 560.17 sizes are palindromic primes; prime_echo pauses only at 1033 and 3301 (1033 = 3301 reversed). Question: does reversal appear among LP's own printed numbers?

## 1. LP1's two number pages are reversal-symmetric and carry 3301 and 1033 (HELD, LP1 only)
- img 5 (p3): the numbers and rune words interleave over five lines. Replacing each word by its sum of rune primes gives 25 values:
  272 138 341 131 151 366 199 130 320 18 226 245 **91** 245 226 18 320 130 199 366 151 131 341 138 272.
  It reads the same backwards (centre 91 = FORM). Words: SHADOWS/CABAL 341, AETHEREAL x2 366, BUFFERS/MOURNFUL 199, VOID x2 130, CARNAL/ANALOG 320, OBSCURA 245, MOBIUS 226. Sum **5165 = 5 x 1033**. (5165 is not in our research map.)
- img 16 (p14): 5 x 5 square 434 1311 312 278 966 / 204 812 934 280 1071 / 626 620 809 620 626 / 1071 280 934 812 204 / 966 278 312 1311 434. Read backwards it is itself (180 deg turn = row order and number order reversed). Every row, column and both diagonals sum to 3301; total **16505 = 5 x 3301**.
- **Correction (coordinator, 19 Oct):** img 5 and img 16 are LP1's two well-known magic squares (rows 1033 and 3301), known to solvers since 2014. New from us: only the tie to the disc's two pauses and the reversal/180 deg symmetry framing.
- So LP1 prints one reversal-symmetric number figure for 1033 and one for 3301, each five-fold: the same pair the disc pauses on.
- Halves: LP1 only. LP2 has no counterpart (section 3).

## 2. Reversal in LP2 is a figure operation, not a number operation (HELD as a pattern)
- Five dots: img 40 -> img 73 is a 180 deg turn about the page centre (catalogue op 3), the same symmetry as img 16's square.
- Every ornament column word reads the same backwards: LP1 c a c, LP2 b a b, 10-dot c b c, end page b a a a b (SG2).
- Alphabet reflection x -> 28 - x (Atbash) is LP1 letters only (img 1, Koan).
- Halves: the 180 deg turn is half A -> end page; ornaments both halves.

## 3. LP2's printed numbers carry no reversal (DROPPED)
- img 32 block (half A, 16 numbers, sum 51356; mod 3301 = 1841, mod 1033 = 739): not 180 deg symmetric; no entry's digit reversal is in the block. Raw side note: the subtracted primes are 2 3 5 7 13 23 43 79 149 263 463 829; reversed, 13 -> 31, 79 -> 97, 149 -> 941 are primes. One instance, not followed.
- Base-60 block (half B, img 66-68): 32 rows x 8 = 256 values, all 0-255, 161 distinct (not a permutation; four values occur 4 times). Sum 33035 (mod 3301 = 25, mod 1033 = 1012). No row is another row reversed, no row is a palindrome, whole block not 180 deg symmetric. Longest run that reappears reversed: 2 values (positions 82/127); its own 20 shuffles give 2-3.
- AN END hex (img 73, 128 characters): longest stretch that reappears reversed is the palindrome 367763 at characters 3-8; its own 20 shuffles give 3-7.
- Red numbers: 3299 (reversed 9923) and list numerals 1-5. Nothing links.
- Halves: none on A (img 32), none on B (base-60).

## 4. Shape of the number figures (observation, open)
- LP1: both number pages hold 25 values in five lines (5 x 5).
- LP2: half A block 16 values (4 x 4); half B block 256 values (16 x 16 if rows are paired; 32 rows of 8 over pages of 10, 13, 9 rows). Half B also has the five-item list.
- Raw only. No cheap next observation that is not counting for its own sake, so not followed.

## 5. Follow-up: the 256 block against the img 32 block (DROPPED)
Half B's count (256) is half A's count (16) squared. Checks, seconds, raw:
- img 32 values in the 256: none (the 256 are all 0-255; img 32 values are 820-7081). So the 3301-minus-prime step cannot appear as values. The subtracted primes 5, 13, 79 occur as values at positions 39, 124, 73 (0-based); 161 of 256 possible values occur at all, so not followed.
- Split into sixteen 4 x 4 tiles (16 x 16 grid) or into sixteen consecutive runs of 16: tile sums 1531-2617, no tile magic, no tile 180 deg symmetric, no tile ordered along img 32's spiral (img 32 falls 12 steps in a row along its clockwise spiral, 13 falls of 15; tiles give 6-9 falls of 15, no long run).
- Magic: img 32 is not magic (10 different line sums, 9168-16827). The 256 as 16 x 16 is not magic (33 different line sums). Neither block is 180 deg symmetric, reversal-symmetric or transpose-symmetric.
- Halves: neither half's block has LP1's square properties; nothing of A's block repeats in B's.

## Summary
Held: 1 (LP1 number pages = reversal-symmetric 3301 and 1033), 2 (reversal lives in LP2 figures and ornaments). Dropped: 3 (no reversal in any LP2 or AN END printed number), 5 (256 block repeats nothing of img 32). 4 stays a raw count.
Scripts: inline python on atomic/chars.csv (seconds); no new files besides this one.
