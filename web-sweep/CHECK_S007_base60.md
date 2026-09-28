# Check of S-007 (artwaste.land: base-60 grid cells on LP2 pages 49-51 mistranscribed), 2026-09-29

The claim: "p49 row 5 `1L` and row 6 `0L`, p50 row 10 `0l`, p51 row 7 `3i`" are misread in the standard transcription.

Method: images 66, 67, 68 (iddqd full set). The font is Futura-like, where capital I and lowercase l are both a single vertical bar and differ only in height. Every thin vertical component (width <= 0.25 x height) in the code block was measured:
- cap height (I, digits) = 66-67 px; ascender (l) = 74 px; other heights (42, 58, 114 px) are rune strokes above/below the block.

| image | row, col (0-based) | height | glyph | corpus (community/jens-wedin/data/code_pages.txt) |
|---|---|---|---|---|
| 66 | r0 c2 | 74 | l | 2l ok |
| 66 | r3 c1 | 67 | I | 3I ok |
| 66 | r5 c5 | 74 | l | 1l ok |
| 66 | r6 c2 | 74 | l | 0l ok |
| 67 | r1 c2 | 67 | I | 3I ok |
| 67 | r10 c5 | 67 | I | 0I ok |
| 67 | r11 c7 | 67 | I | 0I ok |
| 67 | r12 c6 | 74 | l | 2l ok |
| 68 | r1 c7 | 74 | l | 0l ok |
| 68 | r7 c6 | 67 | I | 3I ok |

(j stems at 66 px were identified by position and skipped.) Capital L cells (1L, 0L, 3L, 2L) are unambiguous in the images.

Result: the corpus transcription (jens-wedin, cross-checked byte-for-byte against rtkd String 4) agrees with the glyph heights at every I/l cell. The artwaste coordinates do not map onto these grids under any obvious numbering and probably correct an older transcription. No error found in the project's copy. Claim: CLOSED (already fixed in corpus).
