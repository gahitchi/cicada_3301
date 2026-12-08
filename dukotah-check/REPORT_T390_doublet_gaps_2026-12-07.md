# T390 Doublet-gap serial correlation (Dukotah T7 / #30 C5b), 7 Dec 2026
Run length: about 6 min. Data: the 86 equal-neighbour pairs in LP2's cipher stream (lab tests/T356/doublets.json, 12,955 slots). Scripts: scripts/t390_gaps.py, t390b.py.

## Their claim
Lag-1 correlation of the 85 gaps between doublets = +0.380; gaps "clustered" at stream 2739-4388. #30 asks whether 86 doublets can tell a cause from chance.

## Our measurement
- Reproduced exactly: +0.380 (rank version +0.267). Lags 2-4: +0.02, -0.14, -0.13.
- Against LP2's own shuffles (86 positions placed anywhere among the 12,955 slots, 20,000 draws): 4 reach +0.380 (median -0.017, max 0.417). Rank version: 86 of 20,000. Coin model (each slot leaks independently): 10 of 20,000. Keeping each section's doublet count and shuffling inside sections: 0 of 20,000. So section rates do not produce it.
- It rests on few gaps: 5 neighbouring gap pairs give 85% of the sum. They are the run 400, 712, 537 (positions 2739 -> 3139 -> 3851 -> 4388, img 28 l3 to img 35 l3, end of s3 into s4) and 553, 390 (1037 -> 1590 -> 1980, img 21-25).
- "Clustered at 2739-4388" is a sparse stretch, not a cluster: 4 doublets in 1,650 slots where an even spread gives 11. By itself that stretch is ordinary: the sparsest 1,650-slot window is that sparse in 312 of 2,000 shuffles, and three consecutive gaps that long occur in 868 of 20,000.
- Halves: half A (img 17-44, 45 doublets) +0.518, 4 of 5,000 shuffles reach it. Half B (img 45-72, 41 doublets) +0.236, 242 of 5,000. Half B does not repeat it.
- Doublets per eighth of the stream: 10 9 7 14 13 12 12 9.

## Inference
- What is unusual is the order of the gaps, not their sizes: in half A, long gaps sit next to long gaps (two dry stretches in s1-s2 and s3-s4). Even placement rarely does that.
- It is carried by about 5 gaps in one half and not repeated in the other, and it is one of many doublet statistics checked by us and by Dukotah, so look-elsewhere applies (registry: T150 gap shape, T232 rates, T357 195 conditions, all null).
- Answer to their C5b on our data: 86 doublets are enough to show the half-A gap order is unusual, but not enough to name a cause. A slowly drifting leak rate inside half A would do it, and so would chance plus picking the statistic. Status: weak half-A lean, logged, not a lead. No key search.
