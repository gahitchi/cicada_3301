# PREREG T165: key from a generator reseeded at every printed line (2026-10-01, before any run)

Why: lead R29 (REPORT_geometry §3, §6) is a rune-frequency anomaly concentrated in the first two places of each printed line, absent mid-line.
A generator reseeded per line with nearby seeds gives correlated first outputs (Java Random is the classic case), which would produce exactly
a line-start effect. Not covered before: T120/T121 seeded once per book/page/section; B1 line restarts used one shared key for all lines.

Model: for each LP2 line (594 lines, reading order) the key is the generator's output stream from seed s(line); encryption c = p + k / p - k / k - p
(modes 0-2); skip rule handled two ways: coin outside the generator (keys consecutive) and coin drawn after every key (cm 3, keys at every
other call), decoding greedy (redraws ignored; ~3% of runes, drift only to the end of that line).
Generators and key maps (book-seeded-prng engine, bsp.c keycall): py3 (maps 0,1,2), py2 (1), php7 (3,4), php5 (5), ruby/rubyg (6,1), java (7,8),
perl drand48 (9), glibc (10,11), msvc (12,13).
Seeds s(line), 35 formulas (count corrected from 36 before the run): LP2 line index g and g+1; book line index (atomic line_gid) and +1; page*100+line, page*1000+line, lp2_page*100+line,
image*100+line (each also with line+1); line in page and +1; first rune index of the line (LP2 stream and book rune_gid); base + g for base in
13, 17, 29, 761, 1033, 1729, 3301, 1000, 10000, 2012, 2013, 2014, 2016; g*29, g*3301.
Statistic: IoC x 29 of all decoded runes (order-free), and of decoded runes in the first 8 places of each line (before any drift).
Null: 5 shuffled ciphertexts (runes permuted within each line) through the same search; gate: real max above every null max and P < 0.01
by the null's mean/sd of the max (z > 3). Controls: plant English (LP2 word lengths, real layout) with java nextInt(29), seed = book line index,
mode 0, coin external; py3 randrange (map 0), seed = 3301 + g, mode 1, cm 3; glibc rand()%29, seed = page*100+line, mode 2.
Run length: about 20-40 minutes on 4 cores. Odds: low (~1-2%), but this is the one model that predicts R29's shape.
