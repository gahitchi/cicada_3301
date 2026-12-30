# T426: LP2's fingerprints in the solved pages (30 Dec 2026)
Prereg: prereg.md (before any count). Script t426.py (28 s), output T426_output.txt; cause check cause.py, T426_cause_output.txt. Family 20 (10 measures x printed runes and plaintext runes, img 1-16: 694 words, 2,797 runes), 2,000 shuffles each. Covered before: lag-5 per method (T355), lag-5 surplus in plaintext (T367), step 12 (T373, T381). No key search.
"Reached" = shuffles at least as extreme in LP2's direction. "Big enough" = fake books with LP2's rates on LP1's word lengths that pass the strict line, of 400 (optimistic: random runes instead of English).

| Fingerprint | LP2 | LP1 printed (reached of 2,000) | LP1 plaintext (reached) | Big enough? | Verdict |
|---|---|---|---|---|---|
| Few doublets | 86/12,955 | 73/2,796 (0) | 73/2,796 (0) | 400 | SHOWS weakly, other cause; ABSENT at LP2's level |
| Lag-5 echo | 104/2,105 | 21/382 (514) | 29/382 (33, hint, known T367) | 93 | UNDERPOWERED |
| Echo even / odd | 73/1,054, 31/1,051 | 10/163, 11/219 (694) | 17/185, 12/197 (612) | 74 | UNDERPOWERED |
| Echo pieces | 9/67 | 0/7 | 0/9 | 77 | UNDERPOWERED |
| Near-even equality | 471/11,306 vs 1,145/33,264 | 165/1,961 vs 487/5,377 (1,711) | 352/3,047 vs 984/8,733 (703) | 31 | UNDERPOWERED |
| Next even word weakest | 38, 43, 44, 46 per 1,000 | 84, 94, 74, 72 (1,233) | 89, 107, 148, 143 (2) | 24 | SHOWS in plaintext only, cause found |
| Affine 24-2c, 6 back | 80/1,290 | 11/221 (216) | 10/221 (183) | 69 | UNDERPOWERED |
| Lag-6 equal low | 32/1,290 | 11/221 (1,187) | 12/221 (1,027) | 0 | UNDERPOWERED |
| Odd words share first rune | 2/529 | 42/218 (2,000) | 25/125 (1,942) | 0 strict, 341 hint line | OPPOSITE: LP1 shares more, not less |
| Step 12 | +0.103 in s1-s6 | +0.169 (0) | same words | - | SHOWS, known, from the wording |

The twelfth, the missing plaintext-difference profile (T419, F7), is an absence in LP2 and was not measured here. Step 12 was one measure here, two in T422 (s1-s6, s7-s9).
Extras, raw: AN END 2/84 doublets, echo 0/4, affine 0/1. PARABLE 1/94, echo 2/20 (both in odd words), affine 1/13. Too small for any verdict.

## Causes (known key and plaintext)
- **Doublets.** LP1's are English spelling: plaintext has fewer equal neighbours than its own runes shuffled inside words, and the doubled ones are mostly L, S and E. On the Vigenere pages the key makes 25 doublets of 833, against about 29 by chance and about 6 at LP2's rate. So LP1's encrypter had no redraw. The redraw is new in LP2.
- **Next even word weakest.** In LP1 it comes from whole words repeating: English rarely repeats a word at once but often 2 to 4 words later. All words show it (9 of 1,000 shuffles as low), odd words too (8); leave identical word pairs out and it is gone (+0, 523 of 1,000). The even/odd flag plays no part. LP2 cannot get it this way as far as we can see: there the equal runes are single places, not whole words (T422 H1, 19/321).
- **Step 12.** Sits in the plaintext word lengths, untouched by any cipher (T373).

## Inference
- What LP2 shares with LP1 is only what comes from the text (step 12). The one cipher-side rule LP1 is big enough to test, the redraw, is not there.
- The five December fingerprints cannot be judged from LP1: 221 to 382 usable pairs against LP2's 1,290 to 2,105. A miss there is not evidence of absence, and no other solved LP text exists to add.
- The first-rune avoidance goes the other way in LP1 (words repeat), so it is not an English trait. It belongs to LP2's making.
