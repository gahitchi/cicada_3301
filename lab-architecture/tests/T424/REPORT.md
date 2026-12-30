# T424: Cicada's earlier puzzles as hints on how LP2 was encoded (30 Dec 2026)
User's idea: earlier puzzles may show the method, not only hold a key. Prereg: prereg.md (before the run). Script t424.py (1 min), output T424_output.txt. Family 45 cells in 5 groups; the word-order cells were run in both key directions (8 settings). No key search.

## 1. Each machine rule and its nearest forerunner
| Machine rule | Nearest thing Cicada did or taught | Status |
|---|---|---|
| Every rune shifted by a number (mod 29) | Vigenere (2012 subreddit; 2014 Welcome, Koan 2); prime-minus-one stream (AN END); BASE29 and RAND in the 2013 server task | DIRECT forerunner of the shift. The key source stays unknown |
| Doublet redraw | LP1's bare F: at one kind of rune the key is skipped and not used up | RESEMBLANCE of the act (skip a key value under a condition). The F rule itself does not make LP2's doublets (closed earlier) |
| Word order changed, 12-blocks | 2014 transpositions: 7 columns by 1736254, 14 columns; both on letters | TESTED here (A): neither shape gives step 12 |
| Copy from 5 back | Fives recur: order-5 magic squares, 2014 hidden text in groups of 5, 5 of 10 secret shares | RESEMBLANCE only; "5" gives no further rule to test |
| Copying one's own output | 2012 and 2014 keys taken from the text's own words; QUINE (a program that prints itself) in the 2013 task | TESTED for the self-key form (E): no |
| Even/odd word flag | Hidden bits in tabs and spaces (2012-2014); Warning lines and signed messages with prime sums | TESTED here (B, C): not a bit message, not prime sums. The habit of steering a sum is a RESEMBLANCE |
| 24 - 2c from 6 back | Atbash (28 - c) and Atbash+3 in LP1 | TESTED here (D): LP1's own letter rules do not occur between runes of a word. The factor 2 has no forerunner found |
| First-rune check | none found | - |
Already closed before: Cicada files as XOR pads, book codes, OutGuess, RSA keys, columnar word orders undone on LP2 (T172, T259), magic squares.

## 2. Tests
- A. Step 12 in s1-s6, LP2 +0.103. Blocks of 7 by 1736254: +0.015..+0.065. Blocks of 14: -0.042..+0.058. Seven columns: -0.074..-0.010. Fourteen columns: -0.051..+0.051. All out, both key directions. (Fixed 12-blocks with 1 word in 5 moved: fits, T423.) LP1 stand-in = ASSUMPTION.
- B. Lag-5 echo in words with prime sum 17/370 vs others 87/1,735 (img 17-44: 12/228 vs 48/895; img 45-72: 5/142 vs 39/840); 1,581 of 2,000 label shuffles as far. Even/odd stays the label: 73/1,054 vs 31/1,051, 0 of 2,000.
- C. The flags are 1,446 even, 1,450 odd. As bits: no repeat pattern up to 32 words (725 of 2,000 coin strings as strong), no 8-bit text (1,882), no 7-bit text (1,456), no 5-bit alphabet (525); halves the same. Planted English with 1 bit in 10 wrong was found 200 of 200 times.
- D. Best of 32 letter-rule cells: c+3 at 2 back, 283 vs 249 expected; 908 of 2,000 machine books have a best cell as strong.
- E. Self-key over 5 runes in even words: best match with LP1 letter frequencies 1,932 of 2,000 machine books do better. Planted in 1 even word of 3: found 190 of 200.

## Inference
- No earlier puzzle technique, taken as printed, replaces a rule of the machine or improves its fit. What carries over is habits: shift mod 29, skipping a key value under a condition, steering sums, re-using own output, transposition as a second layer.
- C is new and useful: the even/odd flags are not a hidden message in print order. If the words were flagged before shuffling, the message would be scrambled and this test could not see it.
- Not tested: any key values from the puzzles (by rule), transpositions of other sizes at word level, and "24 - 2c" as anything but Atbash.
