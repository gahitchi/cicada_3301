# T259 pre-registration (5 Oct 2026 13:25 local): were LP2's real words reordered by a columnar transposition?
Structure, no key. T255/T257: no word order anywhere; T256/T258: punctuation and word breaks are real. So real words were
reordered under a fixed punctuation frame. T172 closed constant-lag reorders (decimation, fixed shifts). Here: columnar
transposition of the whole word list (W = 2..60 columns, any column order, columns read all down or all up).
Score: symmetric English word-length PMI (letters, cap 12, from the T255 prose corpora). For each W, blocks of R = N//W words
(start uncertainty from N mod W long columns, maximised); pair score S(k,k') = best aligned window PMI sum; total = maximum
assignment (Hungarian) of successors. Statistic: z_W against 60 shuffled-LP2 nulls at the same W; overall max_W z.
Null: 100 global shuffles of LP2's lengths, whole search rerun (max_W z). Decision: P < 0.01.
Controls: 10 English chunks of 2,896 words, columnar transposed with random W in 5..60 and random column order: must be found
(max z above the null 99th percentile) in >= 8/10, at the right W.
