# T95 Do the surviving doublets sit on a block grid? (pre-registered 2026-09-30, before any residue was computed)

Idea (coordinator): an encryptor that checked for repeats only inside blocks of k runes lets every collision at a block boundary escape
(1 adjacency in k), which gives ~20% survival at k = 5 with no coin flip, and might leave a lag-5 trace.

## Data
86 surviving doublets in the unsolved LP2 stream; position = the SECOND rune of each pair. Positions come from atomic/runes.csv and chars.csv.

## Counting conventions (index of that second rune)
- C1 global rune index in the unsolved stream (0 = first unsolved rune)
- C2 rune index restarted at each segment; C3 restarted at each page; C4 restarted at each line (runes only)
- C5 global character index counting runes + word separators + clause punctuation (chars.csv kinds rune, word_sep, clause_sep)
- C6 as C5 restarted per page; C7 as C5 restarted per line
- C8 global character index counting every character in chars.csv (including line/page/paragraph/segment ends, digits, latin)
k = 2..12. That is 8 conventions x 11 moduli = 88 tests.

## Statistics and null
- S1: for each (C, k), the largest residue-class count among the 86. Family statistic = max over (C, k) of its z against its own null.
- S2: gaps between consecutive survivors (global rune index) vs the null: gcd structure. Statistic: the largest share of gaps divisible by k, for k 2..12.
- Null: 20,000 draws of 86 positions sampled uniformly from all adjacent-pair positions of the unsolved stream (survivors = a random subset of
  collisions, and collisions are spread like all positions). All conventions are recomputed on the same draw, so the family max is corrected.
- Bar: family P < 0.01. Power: a block rule puts all 86 (or, block rule plus coin, a large majority) in one class; also a planted 50% version is reported.
- Secondary (only if S1 passes, or reported descriptively): the 104 in-word lag-5 repeat pairs, residue of their first rune under the winning (C, k).
- If a class dominates: rebuild the decoder with blocks and read the short-word key posteriors by position in block. If not: log it; the coin flip stands.
