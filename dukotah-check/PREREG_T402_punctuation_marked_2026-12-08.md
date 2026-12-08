# PREREG T402 - do quote marks and commas sit only in marked sections, like the apostrophes? (written 8 Dec 2026 before running)
Units (one placement each): 7 quote spans (T359 marks.json, 14 ticks), 5 three-dot commas (img 22, 28, 37, 55, 63), 4 apostrophes
(img 21, 38, 52, 58; ledger 16, already known all marked; reported, not part of the new test).
Marked sections s2, s3, s4, s7, s8; plain s1, s5, s6, s9. Expected share = word share of marked sections.
Statistic: number of units in marked sections. Null: each unit placed on a random LP2 word (s1-s9), 100,000 draws.
Rule: SAME BIAS if quote spans + commas (12 units) are reached by <= 100 of 100,000 AND each half (img 17-44 / 45-72, word
share within the half) is reached by <= 5,000. Else NO BIAS. Run: under 1 minute.
