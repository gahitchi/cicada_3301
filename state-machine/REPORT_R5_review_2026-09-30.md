# Review of checkpoint R5 (2026-09-30)
Script: scripts/t74_r5_loop.py, results/t74_r5_loop.json. R5 onion page n = atomic lp2_page n (atomic page = n + 15); page 50 is runeless in both.

## Arithmetic and counts, reproduced on atomic/
Correct: p39 240 runes / 55 words / F 4; p40 231 / 55 / F 10 / 11 lines; p56 85, F 5; p39 line 2 GP 1391 → 48 → 132 → 40; p40 line 4 GP 1136 → 101 → 87 → 56;
85 → 64 → M 58 → P 39; 173 → 39; body 118 → φ 58 → 39; RBCLS 211 → 46 = M(55); 471 → 6 and 9 → 6; 231 → 120 and 11857 → 145 → 120; 55 → 40; H(10) = H(11) = 4 → P 40; T(10) = 55, T(21) = 231.
(R5 counts 13 lines on p39; the page has 12 rune lines. Line 2 is the same line either way.)
WRONG: **wrong in R5.** 116 = 4 × 29, so φ(116) = 56, not 58, and P(56) = 44. WRONG does not route to 39. The v6 value 56 was right.

## Controls (same carriers and chains R5 used, on every LP2 page; page labels shuffled 2000×)
Carriers: rune, word, F, line counts, page GP, H(F)-selected line GP. Chains: H, H·P, H·P·H, H·M·P.
| Statistic | Real book | Shuffled mean | P(shuffled ≥ real) |
|---|---|---|---|
| page → page edges | 634 (≈11 per page) | 639 | 0.98 |
| directed 3-cycles | 364 (39→40→56 is one) | 418 | 0.92 |
| reciprocal pairs | 53 | 62 | 0.96 |
| adjacent seams with H(sum) = H(difference) | 1 (39\|40) | 0.07 | 0.066 |
| triangular identities X = T(Y) or T(Y+Z) among F, L, W, R | 3 | 1.9 | 0.29 |

## Verdict
The loop, the 40↔56 pair and the self-addresses are what this menu produces on any page order: every page reaches about 11 page numbers, so the book has hundreds of 3-cycles, and fewer than shuffled books. The 39|40 seam (P 0.066) and p40's 10/11/21 identity (P 0.29 for the family) do not pass the gate. Nothing in R5 changes the T70–T73 verdict.
