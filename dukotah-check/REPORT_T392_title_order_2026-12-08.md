# T392 Section-title word order, preregistered recheck (8 Dec 2026)
Prereg: PREREG_T392_title_order_2026-12-08.md (written before the run; not blind, lengths seen in T391). Script scripts/t392.py. Run: under 2 min.
Null: each title against random adjacent non-title word pairs from its own stream section, 100,000 draws. (The s3 run-in title on img 24 lies in s2's stream run, so it is drawn against s2.)

## Measured
- P3 mean (word 2 - word 1): +4.11; 22 of 100,000 section-matched draws reach it. Half A (s1-s6) +3.67, 414 of 100,000; half B (s7-s9) +5.0, 1,028 of 100,000. s8 via its img 56 heading: +4.0, 24 of 100,000.
- P2 word 1 <= 3 and word 2 >= 5: 6 of 9; 125 of 100,000. Half A 3 of 6 (6,011); half B 3 of 3 (660).
- P1 word 1 <= 2 runes (article-length: A, AN, THE, OF): 5 of 9; 1,273 of 100,000. Half A 3 of 6 (7,589); half B 2 of 3 (8,797). Per-section share of <=2-rune words: 0.146-0.213.
- Pass rule (P3 <= 100 overall, each half <= 2,000): PASSED.

## Reading
- The direction "short then long" survives a section-matched null and holds in both halves. The "word 1 is article length" version is weaker (5 of 9) and does not hold per half, so the result is about the pair's direction, not about a fixed set of article words.
- Still one family of 9 units whose lengths were seen first; status STRUCTURE (post hoc measure, preregistered recheck passed).

## Cheapest next observation (not run)
Title start word indices in s1-s6 counted mod 12: 0, 2, 0, 4, 9, 5. If titles stayed in place and one fixed 12-block order ran over s1-s6 as a single stream, that order would have to keep phases 0-1, 2-3, 4-6 and 9-10 adjacent and in order, which clashes with the null lag 1 (0.005) in s1-s6. T345 says step 12 weakens when titles are dropped from the count, so titles are inside the 12-count. Together: either the 12-grid restarts at each section (every title at block phase 0) or titles were set after the reorder. Cheap test: lag-12 word-length agreement in s1-s6 with phase counted from each section start, versus from the book start (T374 used book phase only).
