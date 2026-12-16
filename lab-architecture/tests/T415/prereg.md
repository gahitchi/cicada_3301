# T415: pipeline null for step 12 and the in-word echo profile (written 16 Dec 2026 08:35 local, before the run)

Question: which build variants (plaintext stand-in -> word reorder -> additive stream mod 29 + doublet-skip coin -> LP2 frames) reproduce LP2's step-12 word-length peak in s1-s6, its absence in s7-s9, and the in-word lag 4/5/6/7 echo profile?
Stand-in (ASSUMPTION): LP1 solved plaintext (739 words), started at a random word and tiled cyclically to LP2 segment size. Key: uniform random mod 29 (the "random-looking shift" of T91), coin independent q = 0.8.
Variants (12): none; book-wide shuffle; fixed order inside blocks of 2, 3, 4, 6, 12; new order per block of 2, 3, 4, 6, 12.
Run length: about 5-10 minutes on this container; hard cap 30 minutes.

## Required lines
1. Measures (6): M1 lag-12 word-length autocorrelation (z-scored lengths, mean product) over s1-s6 (img 17-49, 1,783 words); M2 the same over s7-s9 (img 50-72, 1,113 words); M3-M6 in-word cipher-rune equality at lag 4, 5, 6, 7 over all LP2 words (img 17-72), as excess = count minus the exact in-word-shuffle expectation (sum over words of (L-k) * sum c(c-1) / (L(L-1))).
2. Family size: 6 measures x 12 variants. A variant "reproduces" a measure when LP2's value lies inside the variant's central 95% band (2.5th-97.5th of 1,000 draws for M1/M2, 500 for M3-M6). No other measures, lags or variants will be added before the verdict; anything added after is labelled post hoc.
3. Null: the pipeline itself, each variant, draws as above; M3-M6 also against the plain in-word shuffle expectation (the old reference).
4. Power: M1/M2: for each pair of variants, the share of draws of one that fall outside the other's 95% band (separation); a variant is "excluded" only where that separation is >= 0.8 against the variants that reproduce. M3-M6: planted in-word lag-k copies (number = LP2's observed excess at that lag, placed in random words of the pipeline output), detected when the excess passes the pipeline's 97.5th; a NULL needs detection >= 0.8, else UNDERPOWERED.
5. Halves: img 17-44 / 45-72. M1 on half A's s1-s6 words (img 17-44) and M2 = half B's s7-s9 part (img 50-72) are already disjoint; M3-M6 are repeated per half with the pipeline band at half size. Verdict on an echo lag needs both halves outside the band in the same direction; otherwise "one half only".
