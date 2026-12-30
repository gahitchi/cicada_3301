# T427: what decides whether an LP2 word is even or odd? (30 Dec 2026)
Prereg: prereg.md (before any count). Script t427.py (52 s), output T427_output.txt (a raw-file dump at the end of the script failed after all results were printed; the line was removed, nothing rerun). Family 27: 9 things the encrypter could see x 3 outcomes. Null: 2,000 machine.book() rule books on LP2's own words, where the class is a coin.

## 1. The class (1,446 even, 1,450 odd)
| Seen by the encrypter | Even / words | img 17-44 | img 45-72 | Books as uneven, of 2,000 (A, B) | Plants found, of 400 |
|---|---|---|---|---|---|
| Word length 1..8, 9+ | 43/83 224/448 347/720 283/513 153/317 122/256 98/216 81/156 95/187 | - | - | 620 (1,187, 1,339) | 400 |
| Sentence: first, inner, last | 82/168 1,282/2,562 82/166 | 40/85 673/1,341 40/83 | 42/83 609/1,221 42/83 | 1,894 (1,618, 1,967) | 377 |
| Line: first, inner, last | 298/592 852/1,714 296/590 | 161/309 448/891 144/309 | 137/283 404/823 152/281 | 1,920 (721, 589) | 400 |
| Page third | 466/987 503/963 477/946 | 243/515 265/501 245/493 | 223/472 238/462 232/453 | 147 (362, 654) | 400 |
| 12-cycle from book start, s1-s6 | 66 to 78 of 148-149 | - | - | 1,978 (1,964, 1,101) | 400 |
| 12-cycle from section starts | 67 to 82 of 146-152 | - | - | 1,803 (1,816, 1,101) | 400 |
| Beside a comma or quote mark | 20/34 against 1,426/2,862 | 9/12 | 11/22 | 638 (160, 2,000) | 127 |
| Section 1..9 | 71/158 126/255 207/383 210/437 109/224 165/326 188/378 341/669 29/66 | - | - | 1,245 (560, 1,489) | 400 |
| After an odd / even word | 714/1,449 731/1,446 | 365/756 387/752 | 349/693 344/694 | 1,029 (456, 1,550) | 400 |

No dependence anywhere. NULL with good power for eight of the nine; comma/quote UNDERPOWERED (14 quote marks and 4 of LP2's 5 commas matched, 34 words).

## 2. Strength of the copying in even words
Nothing reaches even the hint line (50 of 2,000). Lowest: near-even equality by page third 283, by section 370, by word length 415. Echo by previous word's class 1,851 is the only one with power above 0.8 (370/400; 33/481 after odd, 40/570 after even). Near misses on power: echo by line place 309/400, near-even by previous class 297/400. The other 15 are UNDERPOWERED (7 to 291 of 400), so a dependence of the strength is not excluded.

## 3. Is "choose first, then force the sum" needed?
300 books each, same knobs, T422's 33 cells.
| Order of the rule | Cells LP2 misses | Books odder than LP2 | Even words, median (LP2 1,446) | Fits? |
|---|---|---|---|---|
| FLAG: choose copying or fresh, redo until the sum agrees | F4 | 96 | 1,446 | yes |
| AFTER: write the word; if it is even, copy into it; no second look | F2 F3 F4 F3b | 13 | 1,411 | no, narrowly (line was 15) |
| KEEP: try a copy in any word; keep it only if the word ends up even | F4 | 122 | 1,488 (22 of 300 as low as LP2) | yes |

F4 (echo pieces, 9/67) sits at the edge of the range for the 2-rune copy, as in T422.

## Inference
- The flag is NOT needed. KEEP does as well with one act less: nobody chooses the class, it is whatever the random key gives, and the encrypter only checks the finished word before keeping a copy. That agrees with section 1: nothing visible decides the class.
- What cannot be dropped is the look at the finished word. If the copy goes in after the check, half the copied words turn odd and the even/odd split of the echo goes.
- FLAG and KEEP cannot be told apart yet. KEEP expects about 1,488 even words, FLAG 1,446; LP2's 1,446 is at its low edge but inside.
- This is about the toy, not proof of Cicada's steps; knobs were set on the same counts (T422).
