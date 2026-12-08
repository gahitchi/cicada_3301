# T391 The 9 red section openings: word order in the titles, 7 Dec 2026
Run length: about 10 min. Data: atomic/runes.csv + chars.csv (LP2 stream, 2,896 words). Script: scripts/t391_openings.py.
Already settled elsewhere (not redone): layout/red/drawing columns of the openings (SECTION_TABLE 2026-10-20, 1b), step 12 across titles (T345: carried by two long-word chains at the s2 and s3 openings), red titles keep no words together by the adjacent-product statistic (T359), no key restart at openings, MSVC/glibc seeds at red headings (done by others).

## Opening titles (title = the red first sentence, word lengths in runes)
s1 SHEOGMIAF SYENGC 8 5 | s2 2 11 3 | s3 (run-in, img 24 l9) 2 4 | s4 4 5 | s5 2 6 3 5 | s6 3 12 4 | s7 2 8 | s8 (img 57, runs on; its own red heading is 1 word, img 56 l6) 3 5 ... | s9 1 8 (one-rune word, real word dot after it).

## Measured
- First word to second word, length change (second minus first): s1 -3, s2 +9, s3 +2, s4 +1, s5 +4, s6 +9, s7 +6, s8 +2, s9 +7. Mean +4.1.
- LP2's own pairs: all 2,895 neighbouring word pairs average 0.0 (spread 3.3). 9 pairs drawn at random from them reach +4.1 in 9 of 100,000 draws. Using s8's 1-word heading on img 56 instead: +4.0, 14 of 100,000.
- Halves: openings s1-s6 +3.7 (389 of 100,000 reach); s7-s9 +5.0 (586 of 100,000). Both halves show it.
- Controls, same measure: first words of the other 151 sentences +0.17; first words of the 47 other pages +0.51; first words of 583 other lines +0.12; the 5 mid-page red headings (img 20 l6, 23 l4, 50 l5, 56 l6, 70 l5) 0, -3, +2, +1, -1. Only section-opening titles show it.
- Word dots confirm the segmentation: each drop-cap word is followed by a printed word dot (e.g. s9 "ᚪ-ᛗᛝᛞᛡᚦᛉᛁᛗ.").
- Section titles are short sentences of 2-4 words (s1-s7, s9), ended by a sentence mark.

## Inference (ours)
- Section titles open "short word, then long word". That is order with a direction. The adjacent-product statistic of T359 is blind to direction, so this does not contradict it; it adds something it could not see.
- Most direct reading: section titles kept their plaintext word order through the word scramble, while ordinary sentences did not (their starts show nothing). Mid-page red headings did not.
- Shape reading (labelled, outside yardstick used only as a picture): LP1 titles are "A WARNING", "SOME WISDOM", "A KOAN", "AN INSTRUCTION", "THE LOSS OF DIVINITY", "AN END": article, then noun. s9 "1-rune word + 8-rune word" has the shape of "A ________".
- Caveat: the measure was chosen after reading the title list (post hoc). Few alternatives were tried (first-word length: 2,090 of 100,000; short-then-long count: 103 of 100,000; length change: 9 of 100,000). Status: STRUCTURE, post hoc, both halves.
- Decision-archaeology note: if titles were left unscrambled on purpose, they are the one place in LP2 where word order is plaintext order. Not used for any key search.
