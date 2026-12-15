# T412-T414: power of three closed NULLs, and the section-table rules and s5 mirror against chance (15 Dec 2026)

Preregs: tests/T412/prereg.md, tests/T413/prereg.md (written before the runs). Scripts: tests/T412/t412.py, tests/T413/t413.py, t413b.py, t414.py. Total run time about 6 minutes.

## Measurement (our data)

### T412 A: "no restarts" (T261, T232)
- LP2 doublets per opening run: 4, 6, 9, 10, 11, 13, 12, 18, 3. Heterogeneity G 5.75; 3,489 of 5,000 same-coin draws are as high (the rates are even).
- Planted coin change in s2, s4, s6, s8: rate x1.5 caught 578/2,000; x2.1 1,689/2,000; x2.6 1,978/2,000; x3.6 2,000/2,000.
- A fresh random key at each opening with the same coin is identical to the null by construction: power 0.

### T412 B: title phase mod 12 (T394)
- Null 95th point M = 4 (M of 5 or more in 441 of 100,000).
- Planted k titles on one phase: k = 3 1,701/20,000; k = 4 6,970/20,000; k = 5 to 9 20,000/20,000.

### T412 C: sentence order kept (T278), LP1 stand-in
- LP1 plaintext, 94 clauses in real order: lag 1-3 rank correlation +0.111; 617 of 20,000 permutations as high (null 95th +0.095). One stand-in sample, no curve.

### T413 section-table rules (ledger 13)
- 21 columns (20 from columns.py + 10-dot ornaments). Zero-exception inclusions: real 35; column-shuffled tables median 32, 95th 41; 1,615 of 5,000 reach 35.
- Partition matches (column equal or opposite to odd / prime-numbered / first five / first six): real 1 (layout exception = odd sections), after removing the two group columns, which are partitions by definition (deviation from prereg, stated). 1,046 of 5,000 shuffled tables have at least 1.
- The four ledger-13 rules checked (prime -> lowered first line, prime -> plain, 10-dot -> digits, unframed -> grey) all hold, each with an antecedent of only 2 sections.

### T414 s5 mirror
- Strict columns (T372): 5 of 945 pairings beat the s5-centred mirror; 180 beat the s5/s6-line pairing.
- Column-shuffled tables (1,000): the s5 mirror does as well in 8; either of the two named pairings we tried does as well in 17.

## Inference
- "No restarts" is too strong. What LP2 shows: no coin-rate change of about 2x or more at the openings (power 0.84 at x2.1), and the rates are unusually even. A restart with a fresh random key cannot be seen without the key (UNTESTABLE). T261 stays NULL for coin changes of 2x or more; T232 the same.
- T394 stays NULL for 5 or more titles sharing a phase (power 1.0). It cannot see 4 sharing (0.35) or fewer.
- T278: the measure does see LP1's own sentence order once, but there is no curve at LP2's size, so by the rule it is UNDERPOWERED, not closed. "Sentence order changed" stays open.
- Section table: the zero-exception rules are what a 9 x 21 table of this density gives by chance (35 vs a median of 32). "Every odd section has a layout exception" is a chance-level match (about 1 in 5 shuffled tables have one). Ledger 13's rules drop to descriptions, not rules.
- s5 mirror: it survives the count of the two pairings we tried (17 of 1,000), on the frozen T372 coding. It is still a weak hint: it rests on the frame-move column, and how the columns were coded after T370 cannot be counted.
