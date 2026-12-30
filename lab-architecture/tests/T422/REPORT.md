# T422: one machine that mimics LP2's encrypter (30 Dec 2026)
Prereg: prereg.md (before the run). Script t422.py (43 s, 300 machine books per setting), output T422_output.txt, bands T422_raw.json. After-the-fact runs: posthoc.py, T422_posthoc_output.txt.
ASSUMPTIONS: LP1's solved text stands in for LP2's; fresh key is random; the even/odd word sum is a deliberate flag. Counted: 12 ladder settings (the prereg said 11, a miscount), 5 ablations, 3 rivals (the 2 unused echo sources were frozen in the script, not in the prereg text) = 20 settings; 33 cells each (12 fingerprints on the whole book, 11 of them on img 17-44, 10 on img 45-72). Post-hoc: 3 more settings.
Deviation from the prereg: it said up to 6 ablations; "minus echo" and "minus parity flag" were not in the frozen script (parity flag done post-hoc; echo is covered by S1).

## The machine
1. Word order: s1-s6 keep a fixed order inside 12-word blocks, with about 1 word in 5 moved elsewhere; s7-s9 fully shuffled.
2. Each word is marked "copying" or "fresh" by coin. Every rune = text + a fresh random key value, except as below.
3. Copying words: now and then (start chance 0.022 per place) a 2-rune piece is copied from 5 places back in the same word.
4. Copying words: about 1 place in 50 (first five places) takes the rune from the same place of a recent copying word, not the latest one.
5. All words: about 3 places in 100 use c' = 24 - 2c from 6 back.
6. If a rune equals the one before it, redraw 4 times in 5.
7. Redo a copying word until its sum is even, a fresh word until its sum is odd.
8. Redo a fresh word, 9 times in 10, if its first rune equals that of a fresh word of the same length among the last five.

## Ladder (cells inside the machine's own range, of 33)
| Machine | Cells | Whole book, of 12 | Machine books odder than LP2, of 300 | LP2 values missed |
|---|---|---|---|---|
| base: shuffle + random key + redraw | 18 | 6 | 0 | echo even, echo pieces, near-even equality, affine, step 12, first-rune |
| fixed 12-block, whole book | 16 | 5 | 0 | also step 12 in s7-s9 |
| fixed in s1-s6, shuffle s7-s9 | 18 | 6 | 0 | step 12 too strong in s1-s6 |
| same + 1 word in 5 moved (kept) | 19 | 7 | 0 | step 12 fits |
| + repeating 5-key in even words | 23 | 8 | 0 | echo pieces missed |
| + 1-rune copy from 5 back (kept) | 24 | 9 | 0 | pieces missed in half B |
| + 2-rune copy from 5 back | 24 | 9 | 0 | |
| + near copy, any recent even word | 24 | 8 | 0 | rank shape, echo pieces |
| + near copy, not the latest (kept) | 26 | 10 | 0 | |
| + first-rune check | 29 | 11 | 0 | affine |
| + affine step | 32 | 12 | 228 | echo pieces in half B |
| + lag-6 avoidance | 32 | 12 | 210 | same; rule not needed |
| rival: full, with 2-rune echo | **33** | **12** | 251 | none |
| post-hoc: that one without lag-6 avoidance | 32 | 11 | 209 | echo pieces 9/67 just under the range |
A book made by the machine itself has a median of 32 cells inside (5th lowest of 100: 29), so 32-33 is as good as a fit gets.

Ablation (full machine minus one rule; odder books of 300): word order 1, near copy 2, first-rune 0, affine 1, doublet redraw 0, parity forcing 0 (post-hoc). Each removal loses its own fingerprint (minus affine also puts echo pieces just outside), except parity forcing, which loses the even/odd echo split, the near-even equality and the first-rune avoidance together. Lag-6 avoidance: removable (LP2 32/1290 sits inside the range without it).

## Held-out predictions (LP2 not looked at before)
| | LP2 | halves | Machine says |
|---|---|---|---|
| H1 near-even equality followed by another | 19/321 | 8/157, 11/164 | single-rune copy: fits (33/300 as high). 2-rune copy: fails (0/300 as low) |
| H2 lag-5 differences in even words look like text differences | r 0.34 | 0.52, 0.05 | repeating 5-key: fails (0/300 as low), but half A alone fits it (126/300), half B 0/300. Copy: fits (31/300 as high; half A 9/300) |
| H3 affine hit followed by another | 3/48 | 1/24, 2/24 | fits single steps; no rival run |

## Blind check (post-hoc)
Replacing the text with random runes gives the same result (32 cells, 133/300 odder). In the lean machine about 1 rune choice in 99 ignores the text (copy or affine step); the rest is text + unknown random key.

## Inference
- All 12 fingerprints can come from one machine at once; they do not contradict each other. Six rules are needed on top of the random key, and each does a separate job. No rule produces another rule's fingerprint, so the list does not shrink to one mechanism here. Only the even/odd flag ties three of them together.
- The echo is better explained by copying written runes than by a repeating 5-value key (H2, F4); half A alone does not decide. Echo pieces lie between always-1 and always-2 runes; a mix was not run.
- The echo copies pieces, the near-even equality copies single runes: two different habits.
- Toy books have about 11,700 runes against 12,956, because LP1 words are shorter; rates, not counts, are compared.
- LIMIT 1: about 7 knobs and several rule shapes were set from the same counts they are scored on. The fit shows sufficiency, not that Cicada did this. Only H1-H3 are independent tests.
- LIMIT 2: the machine works equally with meaningless text. The fingerprints say how the output was tampered with, not what the text or key is. They cannot, by themselves, lead to a reading.
- Step 12: "fixed 12-block with some words moved" is one way; the mix share depends on the LP1 stand-in, and plain order with some words moved would do equally (T415).
- Use: bench/machine.py makes LP2-like books carrying every known fingerprint. Any future "pattern" should be checked against it first; a pattern the machine lacks is really new.
