# T393 Does the 12-word cycle restart at each section? (8 Dec 2026)
Prereg: PREREG_T393_step12_section_grid_2026-12-08.md (written first). Script scripts/t393.py. Run: about 1 min.
Method note (in prereg): under one fixed order inside 12-word blocks, counting phase from section starts cannot change lag 12
inside a section; only pairs crossing a section start can tell a book-wide grid from a per-section grid.

## Measured (s1-s6, word-length z, mean z(i)z(i+12))
- V1 all pairs: CROSS (60 pairs over the 5 section starts) +0.491; INSIDE (1,711) +0.089. Inside resample: 99,751 of 100,000 sets
  of 60 inside pairs sit at or below CROSS. Shuffles: 3 of 10,000 reach CROSS (95th pct 0.213). Rule verdict: BOOK-WIDE.
- V2 title words dropped: CROSS (38) +0.611; INSIDE +0.084; 8 of 10,000 shuffles reach. Rule verdict: BOOK-WIDE.
- Per boundary (V1, starts of s2..s6): +1.784, +0.602, +0.132, +0.053, -0.117. V2: +1.701, +1.196, +0.063, +0.027, +0.141.
- Repeat over boundary groups: s2+s3 starts +1.193 (24 pairs); s4+s5+s6 starts +0.023 (36 pairs), at the level of
  inside pairs or below. The repeat FAILS: the result is carried by the s1/s2 and s2/s3 boundaries (the long-word chains of T342).
- Halves: all five boundaries lie in half A; s7-s9 have no step 12, so no half-B repeat is possible.

## Reading
- A grid that restarts at every section is ruled out at the s2 and s3 starts: step 12 runs straight across them, even with
  the title words removed. At the s4, s5, s6 starts it is neither kept strongly nor clearly broken (36 pairs, too few).
- So per the frozen rule: BOOK-WIDE at s2/s3, undecided at s4-s6. Combined with T392 (titles keep short-long order) and title
  starts at phases 0, 2, 0, 4, 9, 5: if one fixed 12-block order ran across s1-s3 as one stream, it must have left the title
  pairs at those phases in order, which is hard to square with null lag 1 (0.005). Simplest consistent picture (inference):
  step 12 is a plaintext trait that crosses sections (as in LP1), and whatever reordered the words did not cut at sections.
- Status: PARTIAL. Not a decision on the 12-block model.
