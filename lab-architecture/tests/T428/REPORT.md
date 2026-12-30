# T428: the fewest rules that still fit, and can FLAG and KEEP be told apart? (31 Dec 2026, about 01:10 local)
Prereg: prereg.md (before any run). Script t428.py, outputs T428_part1.txt, T428_part2.txt. Family 12 variants x 33 cells, plus 1 trained count. Covered before: T422 removed five rules and the parity forcing from the FLAG machine. New: removals from KEEP (T427), the 5-back copy alone, all merges.
Fits (frozen) = at most 4 of 33 cells out AND at least 15 of 300 of its books odder than LP2.

## 1. One rule out or merged at a time (base: KEEP, 300 books each)
| Version | Cells out | Odder books, of 300 | Fits | What breaks |
|---|---|---|---|---|
| KEEP, all six rules + word order | 2 | 112 | yes | echo pieces and lag-6 (img 17-44), both at the edge |
| without doublet redraw | 4 | 0 | no | doublets: 86, books give about 400 to 490 |
| without 5-back copy | 5 | 0 | no | echo in even words 73/1,054; echo pieces 9/67 |
| without even-sum check | 6 | 0 | no | echo in odd words too high (LP2 31/1,051) |
| without near reuse | 3 | 2 | no | near-even equality 471/11,306 vs 1,145/33,264 |
| without first-rune check | 3 | 0 | no | odd words sharing first rune 2/529 |
| without 24-2c | 4 | 1 | no | 24-2c at 6 back 80/1,290 |
| without the word-order rule | 3 | 2 | no | step 12 in s1-s6 +0.103 |
| LOOK: one "look at the word, redo 8 in 10" step for redraw + even check + first rune | 3 | 9 | no, narrowly | a leaky check lets copies into odd words; echo pieces too many |
| ONE-COPY-1: both copy habits as one, single runes, one rate | 2 | 94 | yes | echo pieces 9/67 just above its range (0..0.130) |
| ONE-COPY-2: the same with 2-rune pieces | 1 | 66 | yes on the 12 | fails the known H1: near-even repeats 19/321 = 0.059, books 0.139..0.223 |
| DRAFTS: write each word twice, keep the one with more repeats | 2 | 26 | yes | echo pieces 9/67 above its range (0..0.111), also in img 45-72 |
| LOOK + ONE-COPY-1 | 1 | 6 | no | joint fit |

## 2. FLAG or KEEP?
30 counts on LP2's own word lengths, a rule trained on 1,500 fake books of each kind and scored on 1,500 others: it catches 0.772 of KEEP books while flagging 1 FLAG book in 20, and 0.745 the other way. The line was 0.8, so NO usable count exists and LP2 was not measured.
Best single count: number of even words (FLAG about 1,448, KEEP about 1,498, spread 27), which catches about 0.60.
Already printed, not a new measurement (T428_seen_output.txt): LP2 has 1,446 even words. 971 of 2,000 FLAG books and 59 of 2,000 KEEP books have that few. A lean to FLAG, seen beforehand, and short of a decision. (T427's 22 of 300 used LP1 word lengths.)

## Inference
- No rule can simply be dropped: each removal loses the fingerprint it was put in for.
- Merging works. ONE-COPY-1 makes two copy rules one habit with one rate: five rules.
- DRAFTS is the shortest that passes: redraw, near reuse, first-rune check and "write twice, keep the better" (four rules). Choosing between two drafts raises a rare repeat to about twice chance by itself, which is about the size of both the echo in even words and 24-2c, with no rate to tune. But it moves the 24-2c rule into the choice instead of explaining it, and it cannot make echoes come in pieces: that is copying's one advantage.
- One step replacing all "look and redo" checks (LOOK) misses narrowly at one shared strength. Other strengths were not tried.
- FLAG and KEEP cannot be told apart with this book by the rule set beforehand.
- All of this is about toy machines whose rates were set on the same counts.
