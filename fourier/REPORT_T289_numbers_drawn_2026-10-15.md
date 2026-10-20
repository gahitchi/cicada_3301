# T289: LP2's own numbers used as drawing instructions (15 Oct 2026)

User (15 Oct 12:32): "something mathematical that could be solved into a drawing with a mathematical sacred structure?"
Sources, all from LP2 itself: the base-60 block (img 66-68, 256 two-character tokens), the 4x4 number block (img 32, 16 numbers), plus the rune-value and word-length streams. The numbered list 1-5 (img 53-55) and the digit 7 (img 27) are too few to draw anything.
Scripts: scripts/t289_numbers.py, scripts/t289_draw.py (2 seconds). Figures: t289/base60.png, t289/p30.png, t289/streams.png. Numbers and measurements: t289/numbers.json, t289/facts.json.
Assumption named: the base-60 alphabet is 0-9, A-Z, a-x (0-59). With it, every token is 0-255; the block holds 256 values, 161 of them different.

Drawings (each the same numbers in a different order or reading):
1. pairs as (x, y) points; 2. those points joined in order; 3. polar, radius = value around a full turn; 4. turtle, turn = value (base-60: x 360/256; img-32 block: degrees); 5. epicycles, pairs as Fourier coefficients (as in the dragonfly animation); 6. the numbers as a square grid of greys (16x16 and 4x4).

## What the figures do
- Base-60 block: the 127 different points fill the square evenly. Joined, polar and epicycle figures are dense scribbles with no repeating part. The turtle path wanders off: its end lies 0.053 of the path length from the start, with a net turn of 15.5 degrees, so it does not close. No point has a mirror partner across either diagonal or axis, and none is matched by a half-turn rotation. The 16x16 grey grid shows no pattern. None of the figures resembles any of the 47 drawings.
- Img-32 block: 12 of the 16 numbers lie between 2472 and 3299, and 10 of those between 3038 and 3299. The last row (4516, 1206, 708, 1820) breaks from the rest, which shows in every figure: the 4x4 grey grid is three even rows and one different row. Polar gives a lopsided 16-gon with one deep notch; the turtle path does not close (end 0.28 of the path from the start, net turn 263 degrees); the epicycle curve is two loops. No symmetry.
- Rune values (turn = value x 360/29) and word lengths: on both halves the paths look like random walks and do not close (end 0.010-0.016 of the path from the start). The two halves look alike.

## Structure found
None of the readings draws a closed, repeating or symmetric figure. The only plain fact is the layout of the img-32 block (three close rows, one different row).

## Addendum: magic-square sums
- Img 32 4x4: rows 12670, 12713, 12350, 8250; columns 14340, 11021, 10454, 10168; diagonal 11673, anti-diagonal 14146; corners 12632; centre 13187; quarters 13057, 12326, 12304, 8296; total 45983. No two are equal. Prime: row 2 (12713), centre (13187). Without the last row: rows 12670, 12713, 12350; columns 9824, 9815, 9746, 8348; total 37733; none equal; prime: row 2. No 1033 or 3301; no sum is the totient of another. The only prime entry is 3299.
- Base-60 as 16x16: row 5 = column 9 = 2154 (the only equality); prime quarters 8011 and 8627; diagonals 1937 and 1826; corners 639; centre 407; total 33035. No 1033 or 3301; no totient pairs.
- Not a magic square in either reading.

## Addendum 2: where the last row splits (img 32.jpg, measured)
Column ink spans in pixels: column 1 x 605-838, column 2 x 912-1148, column 3 x 1219-1454, column 4 x 1524-1758 (rows 1-3).
Last row: "4516" 601-841, "1206" 923-1148, "708" 1247-1420, "1820" 1536-1762. "708" sits inside column 3, followed by a gap of 116 px, and "1820" sits inside column 4. The image settles it: 708 | 1820, not 7081 | 820 (connected/PARAGRAPHS_numbers_2026-10-13.md has the wrong split). The sums above stand.
Side fact from the same measurement: "3299" (row 2, column 2) is printed in red ink (mean RGB 184/14/16; the other 15 numbers are black, 13-15 grey level). A first grey-scale reading called it grey; corrected in Addendum 3.

## Addendum 3: coloured and grey ink across LP2 (img 17-72)
- The page JPEGs here carry the exact original pixels (exact-originals report: only a C2PA metadata segment differs), so this holds for the originals.
- Red: the four digits of 3299 on img 32 are the only red digits in LP2. The base-60 pages (img 66-68) have no red digit; the one red spot on img 66 is the dotted ornament ending the text line above the block.
- Grey (neutral ink clearly lighter than black, components of 150+ px): 80 components, all inside pictures: trees img 25-31 (32), the corpse page img 39 (16), the insect frames img 41-43 (19), the blurred tree img 49 (2), the cicadas img 70 and 72 (11). Half A: 67, half B: 13. None in a rune line, number or mark. Script: scripts/t289_grey.py, list: t289/grey_components.json.

## Addendum 4: red 3299 against the section 4 frame (T286)
3299 sits on transcription line 2, cols 5-8 of page 30 (img 32), in paragraph 18. That paragraph is opened by the red 2-word heading on line 0, before the second red start (the 3-word red title with drop cap on line 5, which opens paragraph 19). Section 4's comma (word 324) stays in the paragraph opened by the line-5 title, so the comma rule is unchanged.
