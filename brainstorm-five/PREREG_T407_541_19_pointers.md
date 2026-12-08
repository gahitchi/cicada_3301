# T407 prereg: 541 and 19 as pointers, extension of T365 (written before any lookup, 8 Dec 2026)
Already done (T365): 1-based forward index from book start, units rune/word/line/clause, nothing.
New here:
- Units: rune, word, line, clause, page (56 pages, img 17-72), section (9). 541 and 19 apply only where the unit count allows.
- Origins (4): book start forward; book end backward; half B start (img 45) forward; half A end (img 44) backward. 1-based.
- Features (same as T365, plus line edges): red ink, page first/last, section first, holds or touches a doublet leak, clause first, line first/last (not for line/page/section units).
- Score = number of features the pointed unit carries.
- Null = the 40 neighbouring indices (pointer -20..-1, +1..+20) in the same unit and origin. Report score and how many neighbours score at least as high.
- Read-out: a pointer counts as "marked" only if its score is above every one of its 40 neighbours. Expect a few ties by chance; anything weaker is null. Both 541 and 19, both halves (half origins) reported separately. No other numbers, no other features.
