# PREREG T394 - title positions in the book-wide 12-word cycle (written 8 Dec 2026 before running)
Not blind: s1-s6 phases (0,2,0,4,9,5) were printed in T392. s7-s9 phases not yet computed.
Units: word index (book start = 0) of the first word of the 9 section titles: 0,158,408,796,1233,1457,1783,2161,2830; phase = index mod 12.
Statistics: M = largest number of titles on one phase; D = number of distinct phases used.
Null 1: 9 phases uniform on 0-11, 100,000 draws. Null 2: 9 distinct sentence starts drawn from LP2's 168 sentence starts, 100,000 draws.
Pass rules: CLUSTER (titles sat at fixed places inside the blocks) if M is reached by <= 5,000 of 100,000 in both nulls.
SPREAD (titles avoid sharing phases, e.g. placed after) if D is reached (D or more) by <= 5,000 in both nulls. Otherwise NO PATTERN.
Halves: s1-s6 (A, 6 titles) and s7-s9 (B, 3 titles) reported separately with the same statistics. Note: s7-s9 has no step 12,
so a grid there is an assumption. Run: under 1 minute.
