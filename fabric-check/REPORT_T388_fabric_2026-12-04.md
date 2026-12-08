# T388 - LP2 as a woven fabric: do weave orders inside 12-word blocks restore word neighbours in s1-s6? (4 Dec 2026)

Question (user, 4 Dec): can LP be treated as a fabric? Word-level version: if s1-s6 (img 17-49, 1,783 words) was reordered by one fixed order inside each 12-word block (T374 hint), is that order a simple weave? Structure only, no key, no decryption. Run time about 1 minute in all. Script fabric-check/weave.py (`plant`, `plantbig`, no argument = LP2).

Family fixed before running (59 distinct orders of 12, each also as its inverse): blocks of 2, 3, 4, 6, 12 tiled to 12; laid on every grid r x c; column reading (transpose), serpentine rows, serpentine columns, twill (each row or column shifted by s), satin (step k coprime to block size), reverse. Plain over-under interleave = transpose of 2 x n. Every order tried at all 12 grid starts.
Observable: word-length product of neighbours (lag 1) after undoing the order; the most negative of the 12 starts is kept. Ordered LP text has negative lag 1 (LP1 plaintext -0.092, assumption that LP2's plaintext is alike). Step 12 itself cannot discriminate: any fixed 12-block order keeps it.
Null: random orders of 12, scored the same way (1,000 for LP2), and "best of 59 random orders" (200 draws) for the whole family.

## Measured
Power, planted weaves in LP1 plaintext:
- At LP1 size (739 words): true order first in the family 2 of 12 times; random-scrambled LP1 gives family bests of -0.092 to -0.122. No power at this size.
- At s1-s6 size (LP1 tiled to 1,783 words; repeated text, so this power reading is optimistic): true order first 12 of 12, score -0.091 to -0.093, 0 of 300 random orders reach it. False alarms (LP1 scrambled by non-family orders): family bests -0.061 to -0.083.

LP2:
- s1-s6: as is 0.005. Best weave twill-cols 4x3 s1 inv -0.037; 103 of 1,000 random orders reach it; best of 59 random reaches it 200 of 200. Family median -0.012, random median -0.022.
- First half (891 words): best twill-cols 4x3 s1 -0.057 (68 of 1,000 random reach it; best-of-59: 198/200).
- Second half (892): best satin step 11 -0.059 (214 of 1,000; 200/200).
- The two halves pick different weaves.
- s7-s9 (side check, 1,113 words, no step 12): best twill 3x4 s1 -0.092 from -0.049 as is (48 of 1,000; 192/200).

## Inference
- No simple weave (plain, twill, satin, column or serpentine on any grid, blocks 2-12, any start) brings back neighbour order in s1-s6. The best one sits among random orders, and the halves disagree.
- If s1-s6 had been woven this way and its plaintext neighbours behave like LP1's, the planted runs say we would see about -0.09 with no random order reaching it. LP2 gives -0.037.
- What stays open: a fixed 12-block order that is not a textbook weave (one of the 479 million others, untestable from word lengths, T375), or no block order at all. The fabric idea at rune level was closed earlier (27x27 grid, rune lattice, page grids).
- NULL (power present only under the tiled-LP1 assumption). Closed lane: weave orders for step 12.
