# PREREG T75 — what the two 7:8 three-dot figures select (written 2026-09-30 before any run)
Figures: img 50 (page 48, LP2 p33) and img 56 (page 54, LP2 p39); gap ratio 0.873 on both.
Units (fixed): S33 = body after the red span ᛝᚦᛇ·ᛁᚠᚳᛟᛇ (words 2502–2825, 1,460 runes, ends where IACS begins);
S39 = IACS body (words 2827–2854, 118 runes). Heading keys: S33 ᛝᚦᛇ (drop-cap word), S39 ᛡᚳᛋ.
Numbers the figure can give: 7, 8, 15 (=7+8), 56 (=7×8). A rule passes only if it succeeds on BOTH units.
English check for keyed readings: within-word rune bigram log-likelihood from the wordfreq top-20k list, frequency-weighted,
spelled letter by letter (E3; single-letter runes only, digraph runes allowed only for EA/OE/AE/IA/EO/NG as written in the list).
Calibration is run first (English words vs uniform random runes); pass = mean score above the midpoint.

A. Word selection with the PDD/IACS operator (heading key, reversed word, key restarts per word): body word #7, #8, #15, #56 (1-based),
   and the word starting at rune offset 56. Pass = the output is a dictionary word (≥3 runes) at the same slot on both units.
B. Period: index of coincidence of the body at periods 7, 8, 15, 56 vs all periods 2–60 on the same unit. Pass = z > 3 on both units.
C. The figure as key: repeating key (7,8) as rune values and as the primes 17,19 mod 29; decrypt c−k and c+k; restart at unit start. Pass = English.
D. The figure as a pointer to AN END (7×8 = 56): AN END's own method, key_i = φ(p_{s+i}) mod 29, s ∈ {7, 8, 15, 56}, c−k and c+k,
   with and without skipping ᚠ. Pass = English.
E. Lines: lines 7 and 8 (1-based, rune lines) of each figure's page, heading key operator per word. Pass = more dictionary words than the 99th
   percentile of all 29³ keys on the same lines, on both pages.
Nothing is changed after the run; every result is recorded.
