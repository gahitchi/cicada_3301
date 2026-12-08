# PREREG T395 - s4-s6 starts with a measure not based on word length (written 8 Dec 2026 before running)
Question: does the 12-word grid run on across the s4, s5, s6 starts (T393: +0.02 on 36 pairs, undecided)?
Candidate word features that do not use word length directly:
 F1 echo word: word holds an in-word equal rune pair at distance 5 (T354).
 F2 doublet word: word holds or ends at a cipher doublet (T356 list).
 F3 sentence-final word (followed by a 4-dot sentence mark).
Two-step rule, fixed now:
 GATE (power): for each feature, count pairs (i, i+12) inside s1-s6 sections (not crossing a start) where both words have it;
 null = 10,000 shuffles of the feature over s1-s6 words. A feature passes the gate only if <= 500 of 10,000 shuffles reach
 the real count AND the expected count on the 36 s4-s6 crossing pairs is >= 3. Doublet-leak positions mod 12 are not used:
 T356 found leaks blind to word positions, so they cannot carry a word grid.
 TEST (only for features that pass): crossing pairs at s4-s6 starts; RUNS ON if their co-occurrence count is reached by
 <= 500 of 10,000 shuffles; RESTARTS if at or below the shuffle median; else UNDECIDED.
 If no feature passes the gate, the answer is UNDECIDABLE with present data and the test stops there.
Halves: s1-s6 is all half A except img 45-49; report the gate on s1-s3 vs s4-s6 inside pairs as the repeat.
Run: under 2 minutes.
