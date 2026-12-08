# PREREG T404 - where does the half-A in-word lag-6 shortfall sit? (written 8 Dec 2026 before running)
Count: in-word rune pairs 6 apart that are equal (half A 14 vs about 24 expected, T399). Breakdowns: (a) rune value, (b) start
position in the word (0, 1, 2, 3+), (c) page (img 17-44), (d) word length (7, 8, 9, 10, 11+).
Null: T354 boundary shifts: keep the cipher stream, move all word boundaries by d = -40..-1, 1..40 runes (80 shifts), recount.
Expected per cell = median over shifts. Deficit per cell = expected - observed.
Statistic per breakdown: top-cell deficit Dtop, and its share of the total deficit. Same computed for each shift (against the
shift medians).
Rule: CONCENTRATED in a breakdown if real Dtop is above the Dtop of >= 76 of 80 shifts AND the top cell carries >= half of
the total deficit. Otherwise SPREAD. Same reported for half B (where there is little shortfall) as the contrast.
Run: under 2 minutes.
