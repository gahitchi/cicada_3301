# T423: which leftover hints does the T422 machine make by itself? (30 Dec 2026)
Prereg: prereg.md (before the run). Script t423.py (1 min), output T423_output.txt. 2,000 fake books per machine, cut to LP2's own words and clauses, random text, so counts compare directly. Family 7. One bug fix before the first results (prime table too short for one long clause). t422.py got an optional text= argument; its default path is unchanged.
BARE = random key + doublet redraw. FULL = T422 rules. "Reached" = fake books at least as extreme as LP2.

| Hint | LP2 (img 17-44, 45-72) | Machine median | Reached, BARE / FULL, of 2,000 | Halves, FULL | Verdict by the frozen rule |
|---|---|---|---|---|---|
| G1 first = last rune, 9+ rune words | 1 of 187 (1 of 99, 0 of 88) | 6 | 13 / 24 | 252, 103 | STILL A HINT |
| G2 a clause summing to 1033 | 1 of 168 (img 30) | 0 | 81 / 61 | one clause only | MACHINE MAKES IT |
| G3 clauses with prime sum | 31 of 168 (14 of 85, 17 of 83) | 22 | 55 / 56 | 440, 70 | MACHINE MAKES IT, just over the line |
| G4 odd words sharing first rune | 2 of 529 (1, 1) | 18 without its rule | 0 / 0 (FULL minus first-rune rule) | 2, 2 | STAYS REAL, needs its own rule |
| G5 step 12, s1-s6 (LP1 stand-in) | +0.103 | -0.002 shuffled | 0 (shuffle) | img 17-44: 0; img 45-49: 103 | STAYS REAL, needs a word-order rule |
| G6 lag-6 equal runes, low | 32 of 1,290 (14, 18) | 44 / 43 | 68 / 86 | 56, 664 | MACHINE MAKES IT |
| G7 long doublet gaps next to long gaps | +0.380 (+0.518, +0.236) | -0.02 | 1 / 0 | 1, 87 | STAYS REAL, and no rule in FULL makes it |

## Inference
- G2, G3 and G6 no longer need an explanation. G6 closes the "lag-6 shortfall unexplained" item for this machine.
- G4 and G5 were known inputs of FULL; what is new is only that the machine without their rule cannot make them. Fixed 12-block order alone overshoots step 12 (2,000 of 2,000 higher), so the order is partly disturbed under the LP1 stand-in.
- G7 is the only leftover the full machine misses. It says the doublet redraw is not equally strict everywhere: dry stretches sit next to dry stretches. CAUTION: about 5 gaps in img 21-35 carry most of it (T390), half B alone is weak, and it was picked by others from many doublet counts, a choice these 2,000 books do not account for. It is a pointer to look at, not a finding about the method.
- The step that would test G7: let the redraw strength drift slowly along the book and see whether one drift setting gives both the gap order and the known flat doublet rates (T232, T412).
