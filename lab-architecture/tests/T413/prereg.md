# T413/T414: section-table rules and the s5 mirror against chance, counting the family (written 15 Dec 2026 21:20 local, before running)

## T413 section-table rules (ledger 13)
Data: the 20 binary s1-s9 columns of solved-template/sections/columns.py, plus one added column for 10-dot ornaments (s7, s8) because ledger 13 uses it. Columns are taken as written; how they were chosen cannot be counted (named limit).
1. Measures (the family the ledger drew its rules from): (a) zero-exception inclusions "X true -> Y true" over all ordered column pairs, X true in 2-7 sections, Y not all-true, X != Y; (b) columns exactly equal (or opposite) to a named partition: odd sections, prime-numbered sections (2,3,5,7), first five (G1), first six (s1-s6).
2. Family size: 21 x 20 ordered pairs for (a); 21 x 4 for (b).
3. Null: 5,000 tables with each column's values dealt at random over the 9 sections (count kept).
4. Verdict: the real counts must beat the null 95th point to count as more rule-like than chance. Each ledger rule is also given its own rank: how many null tables contain a rule at least as strong of the same form (any inclusion with antecedent of the same size; any partition match).
5. Halves: not applicable (9 units).

## T414 s5 mirror (T370/T372)
T372's prereg ranks the pairing 1-9, 2-8, 3-7, 4-6 at 6th-27th of 945 pairings on strict columns. The family here is the set of all 945 perfect pairings of 8 sections around one centre plus the choice of centre. Measure: rank of the best mirror over all 9 possible centres' pairings and all 945 pairings, i.e. what rank would the best pairing of a column-shuffled table reach. Null: 2,000 column-shuffled tables; verdict: the real s5-mirror score must beat the null 95th point of the best-pairing score.
Script reuses T372's score if it can be imported; otherwise matches per pair over the same 21 columns (stated in the report).
Cost: under 5 minutes.
