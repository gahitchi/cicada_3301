# Transform graph of LP's drawings (overnight 2026-10-20)

Every drawing piece on all 75 pages (img 00-74) was tested against every other for an exact copy, mirror, turn or scale. Runes, ornaments and number blocks were masked out first. Pages: iddqd full set (identical pixels to the 2014.tar originals). Raw positions are in page px (2400 x 3600).
Sections: LP1 = img 0-16; s1 17-19 P, s2 20-24 M, s3 25-31 M, s4 32-39 M, s5 40-43 P, s6 44-49 P, s7 50-56 M, s8 57-70 M, s9 71-72 P, s10 73 M, s11 74 P. Half A = 17-44, half B = 45-72.

## Method
- `scripts/tg1_pieces.py`: ink (min channel < 200, not red), minus text line bands, marks and number blocks. Gives 591 whole pieces (15 px closing) and 1003 raw parts.
- `scripts/tg2_match.py`: for each pair, the 8 turns and flips of the square times a uniform scale (pairs pre-filtered by size and Hu moments). Score = the smaller of (share of A's ink within 2 px of B's) and (share of B's within 2 px of A's), at the best shift.
- Direct checks for pairs the survey cannot reach (large scale gaps, grey or blurred art): `tg3_grey_pairs.py`, `tg5b_tree_blur.py`, `tg6_loops.py`.

## Batch 1 (whole pieces, up to 16x area ratio; direct checks)
3484 candidate pairs scored. 1081 pairs score 0.9 or more with both pieces at least 100 px long, and 420 of those are the same bitmap at the same place on the next page (frame runs).

### New transforms
| # | from | to | operation | score | sections | halves |
|---|---|---|---|---|---|---|
| N1 | img 32 lemniscate (875,1510), 551 x 189 | small loops at x 1132, y 618 and y 2943 on img 17, 18, 19 (114-115 x 40-41) | scale 1/4.8 (x 4.8 wide, 4.7 high back), no flip. Flipped versions score 0.33-0.44 | 0.983-0.989 | s4 M -> s1 P | A -> A |
| N2 | img 72 grey outline tree (697,1466), 1006 x 984 | img 49 blurred grey tree, top-left (741, 2181) | same tree. Img 49 is blurred, img 72 is a thin outline. Scale 0.94 (72 -> 49), no flip. Blurred-outline correlation: no flip 0.656, H 0.471, V 0.584, 180-degree turn 0.564 | by eye identical branch layout | s9 P -> s6 P | B -> B |
| N3 | LP1 img 14-16 lying man (bottom band y 3142-3599) | img 39 corpse band (y 3149-3598) | left-right mirror about x 1199.5, scale 1.00. Black and grey together 0.997, grey only 0.989 | 0.997 | LP1 (p12-14) -> s4 M | LP1 -> A |
| N4 | LP1 side-view cicada, 674 x 224 (img 9, 13, 16; img 15 turned 90 deg) | img 19 closing cicada (885, 2647) | same bitmap: mirror of img 9 and img 16, identity of img 13 | 1.0 | LP1 -> s1 P | LP1 -> A |
| N5 | LP1 img 5 winged cicada, 482 x 170 at (957, 1605) | img 70 (637, 2711) and img 72 (703, 2778), 1123 x 394 | scale 2.324 (= 1 / 0.430), no flip | 0.982 | LP1 -> s8 M and s9 P | LP1 -> B |
| N6 | img 20 scroll frames, left pieces at x 273 and x 184 | right pieces at x 1836 and x 1895 | left-right mirror at scale 1.00. Frames 20-24 are mirrored, not copied | 1.0 | s2 M | A |

Confirmed again (already in the operations catalogue): crosses 17-19 turned 180 deg; tree and insect frames copied left/right (score 0.93-0.9999); vines 57-72 mirrored (0.97-0.986); img 70 -> 72 winged cicada copied and moved; s7 row-frame pieces copied from the bottom of img 50 (y 3050-3275) to the top of img 51 (y 155-381).

Inside LP1 the survey also finds LP1's own left/right mirror frames (img 1, 3-4, 10-13) and the side-view cicada turned 90 deg (img 15). These are template facts, listed in `transform-graph/batch1_lp1.txt` once written.

### Group check (sections 1-5 against 7-9; s6)
Count of transforms that join two different LP2 sections:
- **Inside 1-5:** N1 (s4 -> s1).
- **Inside 6-9:** N2 (s6 <-> s9) and the cicada move img 70 -> 72 (s8 -> s9). Vines run s8 -> s9.
- **From 1-5 to s10:** the five dots (s2/s5 -> s10).
- **Crossing 1-5 <-> 7-9:** none so far.
- **s6:** takes part in exactly one transform, the tree, and on the 7-9 side (s9).

LP1 drawings feed both groups: LP1 -> s1 (side cicada), LP1 -> s4 (lying man, mirrored), and LP1 -> s8/s9 (winged cicada, x 2.32). In each group the LP1 source is a different drawing.

## Batch 2 (raw parts, scale gaps up to 40x area, stretch allowed for large pieces)
- `tg2_match.py part`: 999 raw parts, 13,209 candidate pairs. Cross-section pairs at 0.9 or more, with both parts at least 40 px wide and 1500 px of ink, give only links already listed: LP1 side cicada -> img 19 (parts at scale 0.97-1.0), LP1 lying man -> img 39, LP1 img 5 cicada -> img 70/72 (x 2.336), vines s8 -> s9, cicada img 70 -> 72. Smaller and thinner parts (single strokes, 70 x 20 px) match almost anything at some scale, so they are not counted.
- LP1 img 1 (A WARNING) also carries the side-view cicada, turned 90 deg, at 1.03x (parts score 0.95-1.0 against img 19).
- `tg2_match.py whole` with scale gaps up to 40x area: the only new pairs are the img 17-19 loops against the img 32 lemniscate (x 4.80; N1 found independently) and grey insect fragments from LP1 img 10 (single strokes, not counted).
- `tg7_large_aniso.py` (88 unique large pieces, independent x and y scale): no new link. LP1's tree frames (img 3-4) match no LP2 tree.
- Faint-ink scan (`tg0b_faint.py`, min channel 225-250): no hidden drawing anywhere beyond the grey art already listed (LP1 6-16, img 39, 41-43, 49). Img 72's tree is darker (191-231) and shows in `tg0_grey.py`.

### Full LP2 edge list (whole book, after batches 1-2)
| edge | operation | from -> to | sections | kind | half |
|---|---|---|---|---|---|
| E1 | 180 deg turn about page centre | crosses left <-> right, img 17-19 | s1 | P | A |
| E2 | left-right mirror | scroll frames, img 20-24 | s2 | M | A |
| E3 | copy (translation) | tree frames, img 25-31 | s3 | M | A |
| E4 | copy | insect frames, img 41-43 | s5 | P | A |
| E5 | left-right mirror | vine frames, img 57-72 | s8, s9 | M, P | B |
| E6 | scale 1/4.8, no flip | img 32 lemniscate -> img 17-19 loops | s4 -> s1 | M -> P | A |
| E7 | top-bottom flip | five dots 24 -> 40 | s2 -> s5 | M -> P | A |
| E8 | left-right flip + up 419 | five dots 24 -> 73 | s2 -> s10 | M -> M | A -> end |
| E9 | 180 deg turn | five dots 40 -> 73 | s5 -> s10 | P -> M | A -> end |
| E10 | scale 0.47 | three-dot row 50 -> 56 | s7 | M | B |
| E11 | copy, moved +66 x / +67 y | winged cicada 70 -> 72 | s8 -> s9 | M -> P | B |
| E12 | same tree, scale 0.94, blurred vs outlined | img 72 -> img 49 | s9 -> s6 | P -> P | B |
| E13 | copy, page bottom -> page top | s7 pictograph row, img 50 -> 51-56 | s7 | M | B |
| L1 | same bitmap (mirror of img 9/16, identity of img 13) | LP1 side cicada -> img 19 | LP1 -> s1 | P | A |
| L2 | left-right mirror about x 1199.5 | LP1 lying man (img 14-16) -> img 39 | LP1 -> s4 | M | A |
| L3 | scale 2.324 | LP1 img 5 cicada -> img 70, 72 | LP1 -> s8, s9 | M, P | B |

### Group check after batch 2
- Edges joining two different LP2 sections: E6 (s4-s1), E7 (s2-s5), E11 (s8-s9), E12 (s6-s9), E5 (s8-s9 run). To the end page: E8, E9.
- **Crossing 1-5 <-> 7-9: 0.** s6: 1 edge (E12), to s9.
- LP1 sources: 2 into 1-5 (L1, L2), 1 into 8-9 (L3).

## Batch 3: rules the edges follow (observation over the 16 edges)
1. **Operation set.** LP2 uses only copy, left-right mirror, top-bottom flip and the 180 deg turn (with identity these four form a closed set), plus uniform scaling, translation and, once, blur vs outline (E12). No quarter turn (90 or 270 deg) anywhere in LP2 or the end pages. LP1 does use quarter turns: the side cicada stands upright on img 1 (turned 90 deg, 1.03x) and twice on img 15 (one copy also mirrored).
2. **The page's vertical centre line is the axis.** Midpoints between the two ends of every mirror or turn (box centres, px):
   - E1 crosses: centre of turn (1200.0, 1800.0), the page centre exactly.
   - E2 scrolls: axis x 1200.0 (top pair) and 1199.8 (lower pair).
   - E5 vines: axis x 1200.0 (img 57) and 1199.8 (img 58).
   - L2 lying man -> corpse: axis x 1200.0; moved down 3.5.
   - L1 img 9 cicada -> img 19: axis x 1200.5, then moved down 707.
   - E8 five dots: axis x 1201 (catalogue).
   Copies and scalings keep drawings on the centre line: L3 cicada 5 -> 70 centre x 1198.0 -> 1198.5 (moved down 1218); E12 tree centre x 1200.0 -> 1198.0 (down 693.5); E6 loops at x 1190, the lemniscate at 1150.5. The one move off the line is E11 (img 70 -> 72), +66 x and +67 y.
3. **Frame pairs by section.** s1 180 deg turn, s2 mirror, s3 copy, s5 copy, s8-s9 mirror. The top-bottom flip is never used for frames, only by the five dots (E7). Half A uses all four (copy, mirror, flip, turn). Half B uses copy and mirror, plus scaling (E10) and blur/outline (E12).
4. **Where LP1's drawings come back.** All three LP1 sources land on section last pages: img 19 (s1 end), img 39 (s4 end), img 70 (s8 end) and img 72 (s9 end). That is 4 of the 9 LP2 section last pages (19, 24, 31, 39, 43, 49, 56, 70, 72), and on no opening or middle page. Of the other last pages, 24 is the source of the five-dot flips, 49 holds the tree copied to 72, and 56 holds the scaled three-dot row. Only 31 (mayfly) and 43 (insect frames, no closing picture) have no cross-section partner, as the lab's T350 also found.
5. **Drawings with no partner at all.** The mayfly (img 31), the s6 wing (img 44) and the PARABLE insect (img 74) were checked as blurred silhouettes against each other, the insect frames 41-42, the cicadas and the corpse, with all 8 turns/flips and scales (`tg10_insects.py`). Best scores were 0.33-0.75, against 0.996 for the known copy 41 -> 42. No partner.
6. **Scale values (raw).** 1/4.80 (E6), 0.469 (E10), 2.324 (L3; 1/0.430). For E12 the lab's T349 finds the trees differ unevenly (width 0.938, height 1.021). My finer single-scale fit is flat from 0.93 to 0.96 (correlation 0.656 throughout), so E12 has no exact single scale.
7. **Ornament columns as an operation on figures.** Read as operations, the ornament grammar copies whole columns (a tripled in the 23-dot), swaps column roles (b as centre in 10 = c b c) and keeps every column symmetric about its centre dot. No drawing or dot figure is built from these columns: the three-dot rows' gap ratio 0.872 (417:478) matches no three dots of a, b or c (closest 0.949), and the five dots are no subset of any ornament (SG2). The column operations and the drawing operations share only copying and the centre line.

### Group check after batch 3 (unchanged)
- **Crossing 1-5 <-> 7-9:** 0 edges.
- **s6:** 1 edge (E12, to s9).
- **LP1 into 1-5:** 2 sources (L1 cicada, L2 lying man), both on last pages.
- **LP1 into 7-9:** 1 source (L3 winged cicada), on last pages.

## Batch 4: own symmetry of each drawing; LP1's frame moves as the template
- **Own symmetry** (`tg11_selfsym.py`: each distinct LP2 drawing against its own mirror, flip and half turn, same score as the survey):
  - The thin spindle frame on img 41-43 (205,1266; 218 x 1045) has all three (half turn 1.0, mirror 0.95, flip 0.95).
  - The cross over the corpse (img 39) is close to flip-symmetric (0.857).
  - The winged cicada (img 70/72) is close to mirror-symmetric (0.75).
  - Every other drawing scores 0.10-0.72 under all three: crosses, scrolls, trees, vines, mayfly, lemniscate, wing, tree outline, PARABLE insect.
- **LP1's frame pairs** (same survey, same-page pairs scoring 0.95 or more, pieces 200 px or more):
  - Every left/right pair is a mirror, about x 1197-1204: img 1 frame (1198.0), img 3-4 trees (1198.5), img 10-13 side pieces (1201.8-1202.0), img 11 (1203.5), img 13 (1204.0), img 15 cicadas (1200.0).
  - One top-bottom flip: img 1's top and bottom ornaments, about y 1796.0.
  - Quarter turns: the side cicada on img 1 and img 15.
  - LP1 has no unflipped left/right copy and no half turn.
- **So against the LP1 template:** LP2 adds the plain copy (s3 trees, s5 insects) and the half turn (s1 crosses). It drops the quarter turn. It keeps the mirror (s2, s8-s9), and the top-bottom flip moves from inside a page (LP1 img 1) to across pages (five dots 24 -> 40, axis y 1837.5).
- **Drawings against rune shapes** (`tg12_runes.py`: every small LP2 piece, 25-450 px, against the 29 rune glyph templates under all 8 turns/flips, fitted to the piece's box). The best is 0.85 (a 36 x 54 px bit of the img 19 cicada against a turned ᛟ). The s7 cuneiform-like signs (img 50-56) score 0.68-0.78, and solid dots 0.73-0.75 against ᚻ. No drawing piece is a rune in disguise.

### Resampled or redrawn (scaled edges)
| edge | scale | label | evidence |
|---|---|---|---|
| E6 lemniscate -> loops | 1/4.8 | **resampled** (plain shrink) | Everything connected, `connected/OVERNIGHT_2026-10-20.md` batch 12 |
| L3 LP1 img 5 cicada -> img 70/72 | 2.324 | **redrawn** (both drawn at their own size from a sharper common source) | same source: edge softness 2.36 on both, strokes only 1.79x wider |
| E10 three dots 50 -> 56 | 0.469 | **resampled** (closer to a plain shrink) | `tg13_dot_edges.py`: dot radius 33.3-33.4 -> 15.5-15.9 px (0.465). Edge rise (10-90 %) 4.0-4.8 -> 2.5-2.6 px. A plain shrink gives about 2.1 px; a dot drawn fresh at that size keeps about 4.5, like the five dots (4.5-4.9 on img 24, 40, 73) |
| E12 tree 72 -> 49 | width 0.938, height 1.021 (T349) | **re-rendered** (blur against outline, uneven scale) | not a plain resample of either |

## Batch 5: the opening page of LP2 against the opening page of LP1
- LP1 img 1 (A WARNING) carries two page-level moves. Its frame is mirrored left/right (axis x 1198.0), and its top and bottom ornaments are flipped top/bottom (765 x 253 px, axis y 1796.0). Its two upright cicadas also mirror about x 1198 (centres x 483.0 / 1912.5, y 1830).
- LP2 img 17 (s1 opening; the same on 18-19) carries the half turn of the crosses about (1200.0, 1800.0), which is a left-right mirror and a top-bottom flip done together. Its small loops (the img 32 lemniscate shrunk 4.8x) sit at the top and bottom, centres y 636.5 and 2963.5, so their midpoint is y 1800.0 exactly. But they are plain copies, not flipped: the lemniscate is not flip-symmetric (own-flip score 0.32), and top -> bottom scores 0.98 as a copy.
- So the two opening pages use the same two axes through the page centre. LP1 applies the mirror and the flip to separate drawings; LP2 applies both at once to one drawing (the crosses) and puts unflipped copies where LP1 had flipped ornaments.
- Vertical centres of the other side-frame pairs (box mid y): scrolls 1126.5 / 2244.0 (union 695-2918, mid 1806.5), trees 1783.5, insect frames 1784.5-1788.5, vines 1817.0. Only the crosses and the loops sit exactly on y 1800.

## Batch 6: red drop caps as figures (`tg14_dropcaps.py`)
- **One cap alphabet.** 19 red drop caps were extracted (LP1 1, 3, 4, 6; LP2 17-74; four LP1 caps the transcription does not flag were not picked up).
  - Every cap except PARABLE's is 495-498 px high.
  - Widths fall in three sizes: 149-151 px (ᛋ ᛚ ᚪ ᚠ ᚫ ᛒ ᚹ ᚱ 165), 219-231 px (ᚢ ᛈ ᛗ ᛞ ᛝ ᛡ) and 280-284 px (ᛉ, and PARABLE's ᛈ).
  - Against the body rune shapes stretched to the cap box, caps score 0.30-0.55. They are a separate drawn alphabet, not enlarged body runes.
- **Same letter, same bitmap.** Each repeated cap letter is an exact copy (score 1.0, mirror 0.27-0.62):
  - ᚢ LP1 img 3 -> img 40 (s5)
  - ᛚ img 20 (s2) -> img 32 (s4)
  - ᚪ img 23 (s2) -> img 71 (s9)
  - ᛈ img 20 (s2) -> img 74 (s11), the one scaled copy: x 1.223 wide, x 1.226 high (PARABLE's cap, the largest in the book)
- **Group check, typesetting layer.** The ᚪ copy runs from s2 to s9, so it crosses sections 1-5 -> 7-9. But a cap is fixed by which letter starts the paragraph, so this is reuse of one alphabet, not a chosen drawing move. Among drawings the crossing count stays 0.

## Batch 7: ornaments as bitmaps; which LP1 drawings LP2 reuses
- **Ornaments are stamped copies** (`tg16_ornament_copies.py`: dot centres of every ornament against the first of its kind). Each kind's dots agree within 0.85 px on every page:
  - 11-dot: 24 on LP1 img 1-16 (19 red, 4 black).
  - 13-dot: 31 on img 17-74 (30 red, 1 black).
  - 10-dot: 9 on LP1 img 10-12, 4 on img 53, 55, 66, 73.
  - 23-dot: 1 on img 74.
  - So the 10-dot is the same stamp in both books. LP2 replaced the 11-dot (c a c) with the 13-dot (b a b), swapping the side columns and keeping the centre.
- **Which LP1 drawings come back in LP2:** the side cicada (-> img 19), the winged cicada (-> img 70/72) and the lying man (-> img 39). LP1's frames never come back: the A WARNING frame (img 1), the trees (img 3-4), the tablet (img 6-9) and the women (img 10-13). LP2 takes LP1's figures, not its frames, and puts them on its own section last pages.
