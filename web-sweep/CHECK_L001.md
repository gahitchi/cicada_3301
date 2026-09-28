# Check of L-001 (4-rune repeat NG-EA-F-N), 2026-09-28

Stream: cribs/cribs_lp2.json (12,956 unsolved LP2 runes). Positions via atomic/runes.csv.

| stream idx | atomic page | image | line (0-based) | rune_in_page | word split |
|---|---|---|---|---|---|
| 575 | 17 | 19 | 2 | 47 | one word |
| 5501 | 37 | 39 | 5 | 126 | NG EA / F N (divider inside) |
| 6887 | 43 | 45 | 5 | 126 | one word |

- It is the only 4-gram occurring 3 times; 126 4-grams occur twice. Expected number of 4-grams with 3+ occurrences in a flat 12,956-rune stream is about 0.7, so a single triple is chance level.
- The same in-page offset (126) and line on images 39 and 45: roughly 1 in 80 for some pair of the three to share an offset. Sub-threshold residue.
- The word divider falls inside the group on image 39 but not on image 45, so the two plaintexts differ in word shape. Under "key restarts per page and the same key", identical cipher at the same offset would mean identical plaintext, so the differing split argues against that model rather than for it (compare residue R8 DJU-BEI, which had identical splits).
