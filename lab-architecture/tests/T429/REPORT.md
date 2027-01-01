# T429: copied, or picked the better of two drafts? (1 Jan 2027). Last machine test
Prereg: prereg.md (before any run). Script t429.py (1 min), output T429_output.txt. 1,600 fake books per version on LP2's own word lengths; 3 sets of counts x 3 pairs. LP2 was NOT measured.

## Do the copy versions fit T422's 33 cells?
Single runes (COPY-1): 1 cell out, 165 of 300 books odder than LP2. Half single, half 2-rune pieces (COPY-MIX): 0 out, 291 of 300, the best fit so far. 2-rune pieces (COPY-2, the KEEP base): 2 out, 112 of 300 (T428). DRAFTS: 2 out, 26 of 300 (T428).

## Can a count separate DRAFTS from copying? (copy caught / drafts caught, flagging 1 in 20; line 0.8)
| Counts | COPY-1 | COPY-MIX | COPY-2 |
|---|---|---|---|
| Echo pieces (already seen in LP2) | 0.36 / 0.24 | 0.99 / 1.00 | 1.00 / 1.00 |
| Place in the word (partly seen) | 0.07 / 0.15 | 0.28 / 0.31 | 0.38 / 0.49 |
| The "fresh" set | 0.63 / 0.58 | 0.93 / 0.92 | 0.99 / 1.00 |
| All together | 0.68 / 0.63 | 1.00 / 1.00 | 1.00 / 1.00 |
COPY-1 fits LP2 and no set separates it from DRAFTS, so by the frozen rule no usable count exists and the two CANNOT BE TOLD APART blind. Correction to the prereg: "piece opens the word" in the fresh set was not fresh (T327 lists the piece words), and echo runs of 3 are close kin of the seen count; a second reason not to measure.

## The number already seen (a lean, not a result)
Books whose echoes continue at least as often as in LP2, of 1,600:
| LP2 | COPY-1 | COPY-MIX | COPY-2 | DRAFTS |
|---|---|---|---|---|
| whole 9/67 | 28 | 1,367 | 1,580 | 1 |
| img 17-44 4/41 | 324 | 1,454 | 1,567 | 84 |
| img 45-72 5/26 | 4 | 660 | 1,239 | 2 |
Both halves lean to copying, in pieces at least some of the time. CAUTION: 9/67 is why the piece rule was put into the machine, and DRAFTS could be rescued by also preferring pieces, which would be an added rule.

## What we can say about how LP2 was encrypted
Measured on LP2:
1. Runes look evenly spread, as after shifting each one by an unpredictable number. No repeat of the key found up to 97 places.
2. Double runes are mostly removed: 86 where about 447 would fall by chance. The rate is steady through the book. LP1 has no such step (T426).
3. The output was looked at, or depends on itself: repeats 5 back sit in words with an even sum (73/1,054 against 31/1,051); nearby even words share runes at the same place; odd words avoid a shared first rune (2/529); 24-2c turns up at 6 back (80/1,290). All of this on both halves.
4. Word lengths are not in English order, and s1-s6 keep a 12-word step.
Shown with the machine (sufficient, not proven):
5. One short procedure can make all of it: random key, redraw, a few copied runes, a check of the finished word. About 1 rune in 100 is touched by the copying and 24-2c rules.
6. The oddities come out the same with meaningless text.

## What we cannot say
1. What the text says, what the key is, or where the key came from.
2. Which procedure Cicada used. At least three fit: choose first, keep only if even, write twice. (Drafts are leaned against by 9/67.)
3. Why even sums, why 5 and 6 places, why 24-2c. No earlier puzzle supplies them (T424).
4. Whether the 12-word step is a fixed order with disturbance or something else.
5. Whether these marks were meant as clues or are side effects of a program.
6. Whether LP1 had the small oddities too: it is too short to show them (T426).
