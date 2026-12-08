# PREREG T393 - does the 12-word cycle restart at each section? (written 8 Dec 2026 before running)
Point of method: under one fixed order inside 12-word blocks, every pair 12 words apart stays 12 apart wherever the grid
starts, so counting the phase from section starts instead of the book start cannot change the lag-12 statistic inside a
section. The only place the two grids differ is at section edges: with a book-wide grid, pairs that cross a section start
keep step 12; with a grid that restarts at each section (lengths 158, 255, 383, 437, 224, 326 words are not multiples of 12),
pairs crossing a section start are broken and should look random.
Data: LP2 word lengths s1-s6 (1,783 words), z-scored over s1-s6. Statistic: mean z(i)z(i+12).
Units: CROSS = the 60 pairs (i, i+12) that straddle one of the 5 section starts s2..s6; INSIDE = all other s1-s6 pairs.
Variant V2: drop pairs with either end on a red title word.
Nulls: (a) INSIDE resample: 100,000 random sets of 60 inside pairs; (b) SHUFFLE: 10,000 shuffles of s1-s6 word lengths, CROSS mean.
Pass rules:
- BOOK-WIDE grid supported if CROSS >= 25th percentile of (a) AND CROSS > 95th percentile of (b).
- SECTION grid supported if CROSS <= 95th percentile of (b) AND CROSS < 5th percentile of (a).
- Otherwise UNDECIDED.
Halves: s1-s6 lie in half A except img 45-49 of s6; s7-s9 carry no step 12, so no half-B repeat exists. Repeat instead
over boundary groups: s2+s3 starts vs s4+s5+s6 starts.
Run length: under 2 minutes.
