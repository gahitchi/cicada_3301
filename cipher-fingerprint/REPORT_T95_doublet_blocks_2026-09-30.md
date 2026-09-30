# T95 Surviving doublets on a block grid? No (2026-09-30)

Pre-registration: PREREG_T95_doublet_blocks.md. Script: scripts/t95.py. Results: results/t95.json.

## Result
The 86 surviving doublets do not sit on any block grid.
- **Residue classes.** Across 8 counting conventions and moduli k 2-12 (88 tests), the most crowded residue class is 28 of 86 against 22.1 expected
  (runes plus separators restarted per page, k = 5, z 2.65). Corrected for all 88 tests, that is P 0.67.
  The plain rune index mod 5 gives 18/21/16/11/20.
- **Gaps between survivors.** They are not multiples of any k. The best is k = 10, with 11.8% of gaps divisible against 9.7% expected (family P 0.90).
- **Power.** The test would have caught a block rule every time. It still did 99-100% of the time with only 35-50% of survivors on the grid,
  the rest random. So a block rule of this kind is excluded, not merely unseen.
- **Lag-5 link.** The 104 in-word lag-5 repeat pairs are also spread evenly over the classes (21/22/23/20/18 under the rune index mod 5), so
  nothing ties the lag-5 excess to a block structure.

## Conventions tested
Rune index global, and restarted per segment, per page and per line. Runes plus word separators and clause punctuation, global, per page and per line.
Every character, global.

## What it means
The ~19% of collisions that escape are not the boundaries of fixed-size blocks under any natural way of counting. The coin-flip reading stands
(T93: identity check; T94: no link to key or plaintext; T95: no position grid). No decoder change.
