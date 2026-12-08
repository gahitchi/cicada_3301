# T395 s4-s6 starts with a measure not based on word length (8 Dec 2026)
Prereg: PREREG_T395_s4s6_second_measure_2026-12-08.md. Script scripts/t395.py. Run: about 1 min.
GATE results (pairs 12 apart inside s1-s6 sections where both words carry the feature; 10,000 shuffles):
- F1 echo word (in-word lag-5 equal pair): 60 of 1,783 words; 1 pair (shuffle median 2; 8,587 reach). Expected on the 36 s4-s6 crossing pairs: 0.04.
- F2 doublet word: 55 words; 1 pair (median 1; 8,012 reach). Expected on crossing pairs: 0.03.
- F3 sentence-final word: 104 words; 5 pairs (median 6; 7,014 reach). Expected on crossing pairs: 0.12.
- Repeat s1-s3 / s4-s6 inside pairs: F1 0 vs 0.9, 1 vs 1.1; F2 0 vs 0.7, 1 vs 0.9; F3 2 vs 2.6, 3 vs 3.2. Crossing s4-s6: 0 for all.
Verdict by frozen rule: no feature passes the gate (none shows step 12 even inside sections, and none could give 3 expected
hits on 36 pairs). UNDECIDABLE with present data. Doublet-leak positions were excluded in advance (T356: blind to words).
Reading: word length is the only word property in LP2 that carries step 12, so the s4-s6 question can only be answered by
word lengths, and those 36 pairs are too few. Closed: second-measure route for T393.
