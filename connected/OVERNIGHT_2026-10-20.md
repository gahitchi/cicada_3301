# Overnight 19-20 Oct: halves split, LP1 as template, ornament grammar

## Summary (20 Oct 09:10 local)
- **Held:**
  - The 10-dot ornament is one identical stamp in LP1 (img 10-12) and LP2 (img 53, 55, 66, 73), within 0.21-0.51 px (2a).
  - Drawing links stay on one side of the s5/s6 cut (s1-5 | s6 | s7-9), and only cuts at 5/6 do this. Shared layout features tend to cross it: 10 cross, 3 mid, 3 within, against a base of 15/8/13 for the 36 section pairs (10b).
  - The end pages take from both groups: AN END's five dots are reached by a G3-type mirror and a G1-type turn (5).
  - Plain/marked follows the kind of text, with LP1 as template (11).
  - Both shrinks inside LP2 are bitmap shrinks, one per group: the loops (img 32 -> 17-19, x 1/4.8) and the three-dot row (img 50 -> 56, x 0.47). Edge spread halves in both cases (12b).
  - The one LP1 -> LP2 enlargement (img 5 -> 70/72 cicada, x 2.32) was re-drawn (edge spread 2.36 = 2.36; stroke x 1.79). Copies at scale 1 are the same bitmap (12b, 12c).
- **Not LP1 habits:** the comma rule and the title-then-long-sentence rule (1a, 1b).
- **Dropped or withdrawn:** the mirror about s6 (3c); frames touching text as the s4/s6 cause (8a); "10 of 10 layouts cross" (hand-picked, 9a); the group reflection axes (s2 scrolls are mirrored, 9b); copies sitting left of centre (8b -> 8c).
- **Logged:** the LP1 img 12 five-dot mark (2b); 23-dot b a a a b against P M M M P, one instance (2c).
- **Open:**
  - Why the drawings keep to one side of s5/s6 while layouts cross.
  - The odd-section exceptions and why s4/s6 are frameless. Both are now the lab's.
  - LP1 has no scaled copy, so it cannot repeat the shrink test.
- **Not done:** the 06:00 check-in batch (operation chains across groups). The session restarted and the trigger was delivered only at 09:10 local.

The user handed over the night (19 Oct 22:12 UTC = 00:12 local, until 09:00 local, no brute force). This continues round 4 (LEADS_round4_halves_2026-10-19.md). Raw counts and positions only. Scripts: connected/scripts/lp1_template.py, title_long.py; the rest are inline in batches. Data: atomic/chars.csv and marks.csv (three-dot mark = the comma), bench lp2().

## Batch 1 (20 Oct 00:15 local): do LP2's two text rules hold on LP1's solved pages?
LP1 sections follow the red-opening rule: L0 img 1, L1 3-4, L2 5, L3 6-9, L4 10-13, L5 14-15, L6 16.

### 1a. Comma = one three-dot mark per marked section, in the paragraph opened by the second red start (LP2 rule) -> NOT an LP1 habit
| LP1 section | red starts (img line) | commas (img line, word in section / words) |
|---|---|---|
| L0 WARNING, img 1 | 1 l0, 1 l7 | none |
| L1 WELCOME, 3-4 | 4 l7 (WISDOM) | none |
| L2 SOME WISDOM, 5 | 5 l0, 5 l5 | none |
| L3 KOAN, 6-9 | 6 l0, 9 l6 | none |
| L4 LOSS OF DIVINITY, 10-13 | 10 l0, 10 l4, 11 l6, 12 l2, 13 l2, 13 l7 | 11 l1 (48/181), 12 l9 x2 (141, 142), 13 l1 (150): 4 marks |
| L5 KOAN 2, 14-15 | 14 l0 | 14 l5 (30/87), 15 l2 (79/87): 2 marks |
| L6 INSTRUCTION, 16 | 16 l0, 16 l4 | none |
- LP1: 6 marks in 2 of 7 sections. L4 has 4, L5 has 2 (L5 has only one red start). All four L4 marks sit in paragraph 7, which the first red start (THE LOSS OF DIVINITY) opens. The red sub-headings CONSUMPTION, PRESERVATION and ADHERENCE do not open paragraphs. Two of the 6 marks fall before the middle of their section (48/181, 30/87).
- LP2: 5 marks, one in each marked section (s2, s3, s4, s7, s8), each past the section's middle (T286). The same script matches them to s2 paragraph 15 (opened by the second red start, img 20 l6), s7 paragraph 23 (second red start, img 50 l5, inside list item 4) and s8 paragraph 25 (first red start). AN END: 1 mark, in its only paragraph.
- Shared: LP1's first mark (img 11 l1) sits one line after the numeral 2 (img 11 l0), inside the second numbered item. LP2's s7 mark sits inside list item 4. In both books, a comma falls inside a numbered list.
- So "one comma per section, past the middle" is LP2's own. Comma inside a numbered list happens once in each book.

### 1b. Red title followed by a long sentence -> follows the kind of text, not a Cicada habit
Sentence after each red title (words), against each book's own median sentence:
- LP1 (median 6 words, 88 sentences): 5, 1, 12, 6, 4, 10, 6, 11, 14, 9, 22, 3, 3, 8, 3. Long after WELCOME (12), KOAN (10), KOAN 2 (8) and the LOSS OF DIVINITY headings (11, 14, 9, 22). Short after SOME WISDOM (4, 3), AN INSTRUCTION (6, 3, 3) and A WARNING (5, 1).
- LP2 (median 13 words, 168 sentences): 33, 19, 40, 24, 52, 69, 31 (half A); 21, 31, 28, 64 (half B). The exceptions are where no ordinary title opens: the s3 run-in on img 24 l9 (3, 9), the img 32 l0 heading before the number block (3), and img 70 l5 (2, s8's closing red line).
- AN END 11, PARABLE 7.
- In LP1, long sentences follow titles of narrative and essay sections, and short ones follow aphorism and instruction sections. Every LP2 title is a narrative-type title by this measure. Holds on both LP2 halves.

### 1c. The old two-halves curiosities with the s6 cut (round 4, L1 follow-up)
- In-word lag-5 echo (neighbouring pairs): s1-s5 3, s6 1, s7-s9 5 (half A 4, half B 5). Not tied to either cut.
- Word-length lag 12 (curiosity "half A only"): s1-s5 0.100, s6 0.114, s7-s9 0.011 (half A 0.099, half B 0.030). Mean product per section at lag 12 (book variance 5.37): s1 0.59, s2 0.74, s3 0.47, s4 0.85, **s5 -0.21**, s6 0.71, s7 0.01, s8 0.14, s9 -0.69. It is carried by s1-s4 and s6, not s5. So it does not follow the s6 cut. Dropped as evidence for either split.

Batch 1 verdict: both LP2 text rules are LP2's own as stated. LP1 shares one comma inside a numbered list, and LP1's long-after-title sentences track its narrative sections. The s6 cut adds nothing to the two old curiosities.

## Batch 2 (20 Oct 00:21 local): ornament column grammar as an operation on other material
Script: connected/scripts/ten_dot.py (dot centres from external/primary/iddqd images, the same pixels as the originals). Column types from SG2: a = 5 dots, b = 4, c = 3.

### 2a. The 10-dot is one stamp, the same in both books (HELD)
- 13 10-dot ornaments: LP1 img 10 (2), 11 (3), 12 (4), and LP2 img 53, 55, 66, 73. All match the img 10 copy within 0.21-0.51 px mean dot distance. marks.csv's two pattern strings for the 10-dot (8 vs 5 copies) are sub-pixel binning, not two variants: a top-bottom flip fits worse every time (0.30-0.59).
- So LP2 kept LP1's list ornament exactly (c b c), and changed only the main ornament: LP1 c a c (11-dot) became LP2 b a b (13-dot). The operation from book to book is "replace the side columns c -> b", applied to the main ornament only.
- Where the 10-dot stands. In LP1 it is only in LOSS OF DIVINITY (img 10-12), in pairs around the red sub-headings CONSUMPTION (10 l4), PRESERVATION (11 l6) and ADHERENCE (12 l2), with single copies on 11, 12 and 12 l7. That is the three-behaviour enumeration, the section that also holds LP1's numerals 1 and 2 and 4 of its 6 commas (batch 1). In LP2 it is at the list (53, 55), base-60 (66) and AN END's hash (73).
- Both books: the 10-dot marks enumerated or data content and nothing else. That it frames lists is already in the operations catalogue. New here: it is one identical stamp across both books, while the main ornament changed.
- Community note: the 10-dot and 11-dot shapes are visible to anyone. The sub-pixel identity is our measurement.

### 2b. LP1's five-dot mark (img 12 line 4) on the ornament columns (LOGGED)
- Dot centres (px, centred): (-22, 0), (9, 0), (25, 0), (-6, -17), (-6, +17). Columns at x -22, -6, 9, 25 (pitch 15-16 px, the ornament column pitch). The vertical pair is 34 px apart (2 x 17, the b-column pitch). The centre point (-6, 0) is empty.
- This is the only dot figure in either book whose column word is not a palindrome (1 2 1 1). It sits mid-sentence inside ADHERENCE ("…AND BE RIGHT <> OR WE FOLLOW REASON…"), the same section as the 10-dots and the commas.
- One instance; nothing to repeat it against.

### 2c. The 23-dot's shape b a a a b against the section-kind sequence (LOGGED, one instance)
- s1-s5 kinds read P M M M P: one outer kind, the other tripled in the middle. That is the shape of the 23-dot b a a a b, which is the 13-dot b a b with its centre tripled (SG2). s7-s11 read M M P M P, which has no such shape. Shape coincidence only, counted once. Not a test.

## Batch 3 (20 Oct 00:30 local): odd-section exceptions and the crossing edge pairs, seen through the s6 cut
Sources: T319, T324 (the six exceptions in detail), T317, catalogue, drawings.json. Groups as in round 4: G1 = s1-s5 (img 17-43), hinge = s6 (44-49), G3 = s7-s9 (50-72), end = s10, s11.

### 3a. Layout templates always cross groups; figure operations stay inside a group or go to the end pages (SUPERSEDED by batch 10: drawings part holds; layout part was hand-picked)
| link | sections | groups | kind of link |
|---|---|---|---|
| img 19 ~ 70 (last pages, T319) | s1 ~ s8 | G1 ~ G3 | layout template |
| img 39 ~ 49 (last pages, T319) | s4 ~ s6 | G1 ~ hinge | layout template |
| img 44 ~ 71 (first pages, T319) | s6 ~ s9 | hinge ~ G3 | layout template |
| img 17 ~ 71 (openings, 244 px shift, T324) | s1 ~ s9 | G1 ~ G3 | layout template |
| run-in openings, title on the page before (img 24 l9 / 56 l6, T286) | s3 ~ s8 | G1 ~ G3 | layout template |
| unframed, drawings on first and last page only | s4 ~ s6 | G1 ~ hinge | layout template |
| five dots 24 -> 40, top-bottom flip | s2 -> s5 | G1 -> G1 | figure operation |
| three-dot row 50 -> 56, scale 0.47 | s7 -> s7 | G3 -> G3 | figure operation |
| crosses on img 17, 180 deg turn (T324) | s1 | G1 | figure operation |
| tree / insect frame copies; vine mirrors | s3, s5; s8-s9 | G1; G3 | figure operation |
| five dots 24 -> 73, 40 -> 73 | s2, s5 -> s10 | G1 -> end | figure operation |
- 6 of 6 layout-template pairs join two different groups (or a group and s6). None joins two sections of one group.
- Every figure operation acts inside one group, or from G1 to the end page (AN END). None goes from G1 to G3.
- So the two link types split the book differently: drawings are transformed inside a group, and page layouts are shared across groups. This is why the edge pairs cross both kind and half: the "half" they cross is the group switch at s6.
- Both directions occur: one template pair runs G1 -> G3 directly (19 ~ 70, and 17 ~ 71), one goes through s6 on each side (39 ~ 49, 44 ~ 71).

### 3b. Why the six exceptions sit in odd sections (NOT RESOLVED, raw tally)
- The six are of five different kinds (T324): 17 opens at y 730 with a 180 deg crosses pair; 31's mayfly is off-centre; 40's five dots stand in for the frame, which starts a page late; 43 and 56 are full last pages with no closing picture; 56 also holds s8's opening; 71 continues s8's vines.
- Frame run vs section: runs and sections agree for s1 (17-19), s2 (20-24), s3 (25-31) and s7 (cuneiform rows from the bottom of 50 to 56). They disagree for s5 (frames 41-43, section 40-43) and s9 (frames carry on from s8). s4 and s6 have no frame run. So run/section disagreement explains 40, 43 and 71, not 17, 31 or 56.
- The odd sections alternate kinds (P M P M P), and the first-page exceptions are all plain (17, 40, 71). No single mechanism covers all six. Cheap checks are used up here.

### 3c. Mirror about s6 across all 11 sections (DROPPED)
- s6 is the middle of s1-s11. Pairs i + j = 12: s1-s11, s2-s10, s3-s9, s4-s8, s5-s7.
- Explicit links that are such pairs: 24 -> 73 (s2-s10) only, 1 of the 7 cross-section links above. Shared content without an operation: number blocks in s4 and s8, and a dot figure on the first page of s5 and of s7. Kinds match on 3 of 5 pairs (s1/s11 P, s2/s10 M, s4/s8 M).
- Not a structure. Dropped, like the s5 mirror (round 8).
- Caveat: T319 set aside text-only matches (12 full lines from y 730 on img 17, 25, 43, 56; 11 lines from 730 on img 20, 50, 57) as full-page defaults. Those fall both inside and across groups. 3a counts only the templates T319/T324/T286 named.

## Batch 4 (20 Oct 00:30 local): does LP1 show the same layout / drawing split? (template check)
atomic/lines.csv (located lines), marks.csv grids. LP1 sections L0-L6 as in batch 1.
| LP1 page | section | lines | line pitch (non-188 gaps) | grids (count, y) |
|---|---|---|---|---|
| 1 | L0 WARNING | 9 | 216-217 | 11-dot x2 |
| 5 | L2 SOME WISDOM + 1033 square | 5 | 216-218, one 672 | 11-dot x3 (687, 1338, 2010) |
| 6, 7, 8 | L3 KOAN | 11 each | 224-225 | 1, 0, 0 |
| 14 | L5 KOAN 2 | 11 | 224-225 | 1 |
| 9 | L3 (ends with AN INSTRUCTION) | 7 | 224, one 937 | 3 |
| 16 | L6 INSTRUCTION + 3301 square | 5 | one 633 | 11-dot x3 (687, 1252, 1886) |
- Layouts shared across LP1 sections: KOAN (6-8) ~ KOAN 2 (14) (11 lines, 224 px small-font pitch); WARNING (1) ~ SOME WISDOM (5) (216 px large-font pitch); the two square pages 5 ~ 16 (5 text lines, three 11-dot grids down the page).
- LP1's picture copies stay inside their section's run (catalogue; one break at img 16, T180).
- So LP1 has the same split as LP2: drawings are copied inside a section, and layouts repeat across sections. In LP1 the shared layouts join sections of the same text type (koan ~ koan, square page ~ square page). In LP2 they join G1 sections to G3 sections (batch 3a).
- Template reading: layout is the book's way of marking "same type", across distance. Applied to LP2, it pairs s1 ~ s8 and s9, s3 ~ s8, s4 ~ s6, s6 ~ s9. This is a reading, not a test, and it is untestable without the plaintext.

## Batch 5 (20 Oct 00:35 local): the end pages take from both groups (HELD, from measured facts)
No new measurement; each item is from the catalogue, T319, T324, SG2 or PRIMES_map. G1 = s1-s5, G3 = s7-s9.
| end-page feature | page | where the habit lives in LP2 proper |
|---|---|---|
| five dots | 73 | G1 only (24 in s2, 40 in s5) |
| 24 -> 73 left-right mirror (+ up 419) | 73 | left-right mirroring is G3's frame operation (vines 57-72) |
| 40 -> 73 180 deg turn | 73 | the 180 deg turn is G1's (crosses on img 17, T324) |
| prime operation (phi(p) mod 29) | 73 | prime operations only in G1 (img 32, s4) |
| 10-dot before a data block (hex) | 73 | G3 only (list 53/55, base-60 66) |
| comma (three-dot mark) | 73 | marked sections of both groups |
| same picture slot as PARABLE (centres 1239,2598 / 1209,2606) | 73, 74 | layout template across sections (batch 3a) |
| lowered first line (y 974) | 74 | plain s6 and s9 (hinge, G3); s5 at 1218 (G1) |
| 23-dot = 13-dot with its centre tripled; holds LP1's 11-dot inside | 74 | LP2's 13-dot (both groups) + LP1's 11-dot |
- The five dots reach AN END by two routes. From s2 the route is a left-right mirror, which is G3's operation. From s5 it is a 180 deg turn, which is G1's. So the two groups' figure operations converge on one figure on AN END.
- AN END has G1's prime operation and G3's data framing (10-dot + block) on one page. PARABLE's ornament joins LP1's and LP2's.
- Halves: AN END draws on both groups; neither group is missing.

## Batch 6 (20 Oct 00:40 local): coordinator cross-link, the rune midpoint and the s6 switch
Input (What the solved pages teach, STATEMENTS_as_lenses_2026-10-20.md): LP2's middle rune falls on img 43; only s5 (1021) and s6 (1433) have prime rune counts.
Positions use bench lp2() (12,956 runes, rune 0 = first rune of img 17).
- Book midpoint: rune 6478 is on img 43, at rune 216 of the page's 265 (img 43 holds runes 6262-6526). s6's red opening is rune 6527, 49 runes after the midpoint, about two text lines (full lines hold 17-25 runes, T322).
- Group sizes: G1 (s1-s5) = 6527 runes; s6-s9 = 6429. The switch from G1 to the hinge sits 49 runes past the book's middle.
- Other midpoints and the exception pages (17, 31, 40, 43, 56, 71):
  | midpoint | rune | img |
  |---|---|---|
  | book | 6478 | **43** |
  | half A (pages 17-44) / G1 | 3380 / 3263 | 30 / 30 |
  | half B (pages 45-72) / G3 | 9858 / 10458 | 57 / 60 |
  | quarters 1 / 3 | 3239 / 9717 | 30 / 57 |
  | sections s1-s9 | - | 18, 22, 28, 35, 42, 46, 53, 62, **71** |
  | frame runs 17-19, 20-24, 25-31, 41-43, 51-56, 57-72 | - | 18, 22, 28, 42, 53, 63 |
  - Only two exceptions sit on a midpoint: 43 (book) and 71 (s9). 71 is forced: s9 has 308 runes and its first page holds 232 of them. 17, 31, 40 and 56 sit on no midpoint.
- Order: P M M M P P M M P has nine terms; its centre is s5 alone. With the end pages (P M M M P P M M P M P, eleven terms) the centre is s6. The s5/s6 pair is the centre by rune count, not by order.
- Prime counts: s5 1021 and s6 1433 are prime; 729 = 3^6, 1145 = 5 x 229, 1729 = 7 x 13 x 19, 1903 = 11 x 173, 1680, 3008, 308 are not. These are the two plain sections on either side of the midpoint. Section sizes as a designed number lane are closed (T275), so this is logged, not followed.
- Verdict: the s6 switch sits 49 runes after the book's rune midpoint. That places img 43 (the last G1 page) on the middle of the book, but it does not explain why img 43 has no closing picture. The other exceptions are tied to no midpoint, except 71, which is forced. Logged as a co-location, held for the reading.

## Batch 7 (20 Oct 00:45 local): coordinator cross-link, "insects climb the page in G1"
drawings.json tops and atomic/lines.csv last text line per page.
| page | picture | role | text lines | last text line y | picture top | gap |
|---|---|---|---|---|---|---|
| 19 (s1) | cicada | closing | 9 | 2236 | 2641 | 405 |
| 31 (s3) | mayfly | closing | 7 | 1860 | 2108 | 248 |
| 39 (s4) | cross over corpse | closing | 6 | 1743 | 2223 | 480 |
| 49 (s6) | tree | closing | 6 | 1672 | 2415 | 743 |
| 70 (s8) | cicada | closing | 9 | 2308 | 2706 | 398 |
| 72 (s9) | cicada (copy of 70) | closing | 4 | 1295 | 2706 | 1411 |
| 40 (s5) | five dots | opening | 10 | 2912 | 473 | above text |
| 44 (s6) | wing | opening | 11 | 2856 | 510 | above text |
- Insect frames on 41-43 (s5) run 1276-2251 down the side margins, beside the text, not above or below it.
- The rise 2641 -> 2108 -> 1276 -> 510 mixes three placements. Closing pictures sit 248-743 px under the last text line, so their height follows how much text the last page holds (9 lines -> 2641, 7 lines -> 2108). Side frames sit beside the text. Opening pictures sit above the first line (473, 510).
- Every other picture follows the same placements: the s4 lemniscate under the img 32 block (1504), the s4 corpse (2223), the s6 tree (2415), the s7 cuneiform rows under text on 50 (3044) and at the top of 51-56 (151).
- One exception to "follows the text": img 72's cicada keeps img 70's height (2706) with only 4 text lines above it. It is a frame-style copy (T316), not re-placed.
- Verdict: the climb is explained by page roles (closing under short last pages, side frames, opening above text). It is not a group habit. Dropped as a group rule; img 72's unmoved copy is noted.

## Batch 8 (20 Oct 04:15 local): unframed s4/s6, and where each group puts its left/right pairs
atomic/lines.csv (text column per line), image-key/results/drawings.json (frame boxes). Page width 2400, centre x 1200.

### 8a. Frames do not touch the text column (s4/s6 cause, DROPPED)
- Median line start x 601 on every section, framed or not. Median line end 1758-1782, maximum 1789-1835. Median runes per full line 22-23, with s4 22 and s6 22.
- So the frames sit in the margins, and leaving them out (s4, s6) changes nothing in the text block. Being unframed is a picture choice only.
- What s4 and s6 still share (raw): the only drawing-free pages in LP2 (33-38, 45-48); drawings only on the first and last page; one last-page template (T319); about the same runes per page (s4 1903/8 = 238, s6 1433/6 = 239; others 154-255).
- Placement: unframed sections are one in G1 (s4, the number-block section) and the hinge (s6). G3's number section (s8, base-60) is framed (vines). No cheap mechanism left. Open.

### 8b. Left/right pairs: turned and mirrored pairs sit on the page centre, copied pairs sit left of it (first pass; see 8c, DOWNGRADED)
| pair | operation | group | symmetry centre x | left / right margin |
|---|---|---|---|---|
| crosses img 17 | 180 deg turn (T324) | G1 | 1200.0 | 51 / 51 |
| trees img 25 / 26 (catalogue) | translated copy | G1 | 1156 | 157 / 245 |
| insects img 41 | translated copy | G1 | 1176.5 | 222 / 269 |
| insects img 42 | translated copy | G1 | 1192.5 | 255 / 270 |
| small insect pieces 42 / 41 | translated copy | G1 | 1178.0 | 305 / 349 |
| vines img 58, 63, 65 | left-right mirror | G3 | 1200.0 | 22 / 22 |
- Every pair made by a symmetric operation (turn, mirror) sits exactly on the page centre with equal margins, in both groups.
- Every translated copy (G1 only) sits 8-44 px left of the centre, with the left margin 15-88 px narrower. All shifts are to the left; none is to the right.
- So G1's copies are both unflipped and off-centre. The page centre is kept only by the two symmetric operations, one in each group.
- Text column: lines run x 601 to about 1795, centred near 1198, so the copies' offset is not the text column's.

### 8c. Mechanism check on 8b (coordinator note): own text centre, ink centroid (connected/scripts/pair_centres.py)
Margin ink (x < 560, x > 1840) per page; centre = midpoint of the left and right pieces, by bounding box and by ink centroid; text centre = (median line start + max line end) / 2 on the same pages.
| pair | operation | box - text centre | centroid - text centre |
|---|---|---|---|
| crosses 17 | turn | +2.0 | +2.0 |
| vines 58 / 63 | mirror | 0.0 / +3.0 | -0.5 / +2.5 |
| trees 25 / 26 | copy | -21.2 | **-5.7** |
| insects 41 / 42 / 43 | copy | -36.0 / -38.5 / -36.0 | -38.7 / -39.3 / -38.7 |
- Turned and mirrored pairs sit on their text centre within 3 px, by both measures. This part holds.
- Trees: most of the left shift is the drawing's own shape (box -21, centroid -6). It does not survive.
- Insects (s5): -36 to -39 px by both measures. But their pages' text runs further right (line ends up to x 1835, text centre 1218, against about 1797 / 1197 elsewhere). The left and right insect pieces also differ in make-up (right-side centroid sits 81-83 px off its own box, left 1-3 px), so the centroid is not a clean test here.
- Follow-up: the long line ends on 41-43 are not text. On all three pages, line 3 ends at 1834-1835 and line 8 at 1809-1822: frame ink touching the same two text lines on each page (other lines end at 1733-1794). Using the median line end (about 1783), the text centre on 41-43 is about 1192, and the insects sit 10-13 px left of it. No other LP2 page has a line end past 1799.
- Verdict: "symmetric operations keep the centre" holds. "Copies sit left" is downgraded. It is one run (s5 insects), on pages whose text block is itself shifted right. Logged, not held.

## Batch 9 (20 Oct 04:25 local): follow-up to 3a, every named layout template, and the reflection axes per group
### 9a. All layout templates named in our reports, by group (SUPERSEDED by batch 10: hand-named partial matches)
Sources: T286 (openings), T290 (red closing lines), T319, T320 (244/488 steps), T324.
| # | shared layout | pages | sections | groups |
|---|---|---|---|---|
| 1 | last page: 9 lines from 730, cicada below | 19 ~ 70 | s1 ~ s8 | G1 ~ G3 |
| 2 | last page: 6 lines, upright centred picture | 39 ~ 49 | s4 ~ s6 | G1 ~ hinge |
| 3 | first page: 11 lines from 974 | 44 ~ 71 | s6 ~ s9 | hinge ~ G3 |
| 4 | opening shifted one 244 step | 17 ~ 71 | s1 ~ s9 | G1 ~ G3 |
| 5 | run-in opening, title words on the page before | 24/25 ~ 56/57 | s3 ~ s8 | G1 ~ G3 |
| 6 | unframed, drawings on first and last page only | 32-39 ~ 44-49 | s4 ~ s6 | G1 ~ hinge |
| 7 | 488 px (2 x 244) step before the second red title | 20 ~ 50 | s2 ~ s7 | G1 ~ G3 |
| 8 | second red title + drop cap on line 5 of the first page | 32 ~ 50 | s4 ~ s7 | G1 ~ G3 |
| 9 | full 12-line last page, no closing picture | 43 ~ 56 | s5 ~ s7 | G1 ~ G3 |
| 10 | red closing line on the last page | 24 ~ 70 | s2 ~ s8 | G1 ~ G3 |
- 10 of 10 join G1 with G3 or the hinge. None joins two sections of one group. (s2's second title is on line 6, not line 5 as on s4 and s7, so s2 ~ s4 is not a template.)
- Every G1 section has a G3 or hinge partner: s1 (s8, s9), s2 (s7, s8), s3 (s8), s4 (s6, s7), s5 (s7). Every G3 section has a G1 or hinge partner: s7 (s2, s4, s5), s8 (s1, s2, s3), s9 (s1, s6).
- Not counted: T319's full-page defaults (12 or 11 lines from 730), which are page fill, not templates.

### 9b. Reflection axes per group (WITHDRAWN in 10c: s2 scrolls are mirrored)
- G1 figure operations: top-bottom flip (five dots 24 -> 40), 180 deg turn (crosses 17), unflipped copies (trees, insects). No left-right mirror.
- G3: left-right mirror (vines), scaling 0.47 (three-dot row). No top-bottom flip, no turn. New check: the two left vines (img 57 and 58) are the same drawing (overlap 1.000; top-bottom 0.119, turn 0.091), and 58's right vine is its left-right mirror (0.994). So G3 has no second vine shape and no flip.
- The end page joins them: AN END's five dots arrive by G3's left-right mirror (from 24) and by G1's turn (from 40). Turn = top-bottom flip followed by left-right mirror, so G1's turn is the composition of its own flip and G3's mirror (catalogue closure, {I, V, H, R}).
- So G1 reflects only across a horizontal axis and G3 only across the vertical page axis. The two meet only on AN END.
- Raw follow-up on 9a: kind of the two sections in each template pair. Same kind 6 (s6/s9 P-P, s1/s9 P-P, s3/s8 M-M, s2/s7 M-M, s4/s7 M-M, s2/s8 M-M), cross kind 4 (s1/s8, s4/s6 twice, s5/s7). Section-number sums of the pairs: 9 (s1/s8, s2/s7), 10 (s1/s9, s2/s8, s4/s6), 11 (s3/s8, s4/s7), 12 (s5/s7). There is no single mirror and no fixed step. The pairing follows the group switch, not kind or position.

## Batch 10 (20 Oct 04:45 local): mechanism check of 9a (systematic layout matching, every split) and revision of 9b
Script: connected/scripts/layout_pairs.py. Page signature per img 17-74 = (first line y, line count, 244/488 steps with line index, mid-page red lines, picture above the text, picture below the text). Pictures are drawings.json pieces whose centre lies inside the text column, plus the dot figures on 24, 40, 50, 56 and 73. 224 px gaps (a printing effect, LAYOUT_RULES R4) are ignored.

### 10a. Whole-page matches
- 420 page pairs from different sections (s1-s9) share a full signature. 419 of them are the default full page (12 lines from 730, nothing else). The only non-default full match is 39 ~ 49 (s4 ~ s6).
- So 9a's templates were partial matches, each sharing one or two features. They were hand-named, not found by a full-page rule.

### 10b. Feature by feature, across all 15 contiguous splits
Each layout feature carried by 2-3 sections (distinctive): picture above text on the first page (s5, s6); first line at 974 (s6, s9); 244 step and 488 step (s2, s7); last page 6 lines (s4, s6), 9 lines (s1, s8); last page with no picture below (s5, s7); mid-page red line on line 5 (s4, s7, s8), on line 6 (s2, s7, s8); red line on the last page (s2, s7, s8). That gives 16 section pairs. Broad features (first line 730: 6 sections; picture below: 7) are left out.
| split | within | middle | cross | drawing links (s2-s5, s4-s1, s6-s9, s8-s9) |
|---|---|---|---|---|
| s1-s5 / s6-s9 | 4 | - | 12 | all 4 within |
| s1-s4 / mid s5 / s6-s9 | 4 | 2 | 10 | 3 within, 1 middle |
| **s1-s5 / mid s6 / s7-s9** | **3** | 3 | 10 | 3 within, 1 middle (the s6-s9 tree) |
| s1-s6 / s7-s9 | 5 | - | 11 | 3 within, 1 cross |
| s1-s4 / s5-s9 | 6 | - | 10 | 3 within, 1 cross |
| s1-s6 / mid s7 / s8-s9 | 2 | 9 | 5 | 3 within, 1 cross |
| s1-s3 / mid s4 / s5-s9 | 6 | 3 | 7 | 2 within, 1 middle, 1 cross |
| other 8 splits | 8-15 | 0-7 | 1-8 | 1-2 cross each |
- Base count for the s6-middle split: of the 36 pairs of sections, 13 are within a group, 8 touch s6 and 15 cross (23 not within).
- The best splits all cut at s5/s6. With s6 as the middle, 3 of 16 distinctive pairs stay within a group, and all 3 are s7 ~ s8 red lines of different function: s8's one-word heading printed on s7's last page (img 56 line 6), and s8's red closing lines (img 70 lines 5-8). No split gives all-crossing layouts.
- Drawing links: only the three splits that cut at s5/s6 keep every drawing link inside a group or on the middle section. The s6-s9 tree (sacred-geometry N2) ties s6 to the second group.
- Verdict on 9a: "10 of 10 cross" was a hand-picked set and does not survive as stated. What is left: of the 15 splits, the one at s5/s6 gives the most crossing layout features (10-12 of 16) and is the only cut that keeps every drawing link inside a group. Layout features lean across the cut, and drawing links stay on one side of it. It is a tendency in the layout, and exact for drawings.

### 10c. 9b revised (axes)
- sacred-geometry TRANSFORM_GRAPH N6: the s2 scroll frames (img 20-24) are left-right mirrors. So G1 also mirrors left-right, and "G1 flips only top-to-bottom" is withdrawn.
- What stays: the top-bottom flip (five dots 24 -> 40) and the 180 deg turn (crosses 17, 40 -> 73) occur only in G1 (s1-s5). Left-right mirroring occurs in both groups (scrolls s2; vines s8-s9). Scaling occurs in both (lemniscate s4 -> loops s1, N1; three-dot row s7).

## Batch 11 (20 Oct 04:35 local): what the plain/marked split lines up with, LP1 as template
Builds on solved-template/sections/SECTION_TABLE_2026-10-20.md (2a: 20 binary columns, no more alignment than shuffles; marked ~ digits except s2, marked ~ quote ticks except s3). No repeat of that test.

### 11a. LP1's sections by the same marks (atomic marks.csv in the text band, chars.csv digits)
| LP1 section | text type | ticks | commas (3-dot) | digits | paragraphs |
|---|---|---|---|---|---|
| L0 WARNING (img 1) | address to the reader | 2 | 0 | 0 | 1 |
| L1 WELCOME (3-4) | address to the reader | 0 | 0 | 0 | 2 |
| L2 SOME WISDOM + 1033 square (5) | sayings + number figure | 0 | 0 | 34 | 2 |
| L3 KOAN (6-9) | dialogue story | 42 | 0 | 0 | 2 |
| L4 LOSS OF DIVINITY (10-13) | essay with a three-item enumeration | 0 | 4 | 2 | 3 |
| L5 KOAN 2 (14-15) | dialogue story | 17 | 2 | 0 | 1 |
| L6 INSTRUCTION + 3301 square (16) | instruction + number figure | 0 | 0 | 79 | 2 |
- In LP1, marks follow the text type: ticks come with dialogue (both koans), commas with the essay and its enumeration and with KOAN 2, digits with the number figures and the enumeration's numerals. The two addresses to the reader carry almost none (WARNING's 2 ticks, WELCOME 0).
- LP2's marked sections carry the same kinds of content, by their marks: dialogue (s8, 10 quote marks; s2 and s4 one remark each), enumeration (s7's list, framed by the same 10-dot as LP1's L4, batch 2a), number figures (s4's block, s8's base-60). Only s3 has neither ticks nor a figure: one numeral 7 and one comma.
- LP2's plain sections (s1, s5, s6, s9) have none of these: one paragraph, one red title, no second title, no list, no dialogue. By the LP1 template they are the unmarked type, addresses or narration without quoted speech, lists or figures. This is a template reading. The plaintext is needed to confirm it.

### 11b. Everything the night adds to the split (raw, s1-s9)
| feature | plain s1, s5, s6, s9 | marked s2, s3, s4, s7, s8 |
|---|---|---|
| first line lowered (974 / 1218) | s5, s6, s9 (not s1) | none |
| single paragraph | all 4 | s3 only |
| number figure or list | none | s4, s7, s8 (+ s3's lone 7) |
| 10-dot | none | s7, s8 |
| red closing line | none | s2, s8 |
| prime rune count | s5, s6 | none |
| insect drawing (section table 2a) | all 4 | s3, s8 |
| tree | s6, s9 | s3 |
| grey ink | s5, s6, s9 | s3, s4 |
| group (batch 10) | G1: s1, s5; hinge s6; G3: s9 | G1: s2, s3, s4; G3: s7, s8 |
| layout exceptions (T324) | 17, 40, 43, 71 | 31, 56 |
- Exact alignments with kind: single paragraph (except s3), and everything that is content-type (numbers, lists, 10-dot, red closing lines, dialogue) on the marked side. Drawings (insects, trees, grey), groups and exceptions spread over both kinds.
- Both halves: G1/A has P M M M P, G3/B has M M P, so each half has both kinds. The content-type alignment holds in each.
- Verdict: the plain/marked split lines up with text type, as in LP1, and with nothing in the drawings or the group cut. No new count beyond SECTION_TABLE 2a.

## Batch 12 (20 Oct 04:45 local): drawing technique per piece, and resampling traces on the known scaled cases
Script: connected/scripts/draw_technique.py, results in connected/results_draw_technique.json. iddqd pages (pixels = originals, T346 control), RGB, red masked. Per piece: ink = min channel < 128. Stroke = 2 x median distance-to-edge on the ink ridge. Dark = median min channel of the ink. Edge spread = mid-tone pixels (64-191) per edge pixel; this is near 0 for pure two-tone art and grows with soft or resampled edges. Grey ratio = pixels 128-224 per ink pixel. (drawings.json's img 73 entries are hex glyphs and are left out.)

### 12a. Technique by section (representative pieces; full list in the json)
| sec | group | piece | stroke | dark | edge spread | grey ratio |
|---|---|---|---|---|---|---|
| s1 | G1 | crosses 17 | 10 | 0 | 1.39 | 0.08 |
| s1 | G1 | side cicada 19 (= LP1, N4) | 8.7 | 0 | **0.08** | 0.08 |
| s1 | G1 | small loops 17/18 (= lemniscate / 4.8, N1) | 4 | 21-22 | 0.83-0.97 | 0.35-0.42 |
| s2 | G1 | scrolls 20-24 | 8-9 | 2 | 1.42-1.45 | 0.33-0.36 |
| s3 | G1 | trees 25-30 | 6-8 | 36-47 | 2.1-2.3 | 0.56-0.69 |
| s3 | G1 | mayfly 31 | 7.2 | 23 | 3.04 | 0.44 |
| s4 | G1 | lemniscate 32 | 16 | 1 | 1.57 | 0.16 |
| s4 | G1 | cross 39 / corpse band 39 | 14 / 10 | 0 / 67 | 2.33 / 9.02 | 0.09 / 1.19 |
| s5 | G1 | insect frames 41-42 | 4 (+16 bodies) | 18-26 | 4.7-6.1 | 1.2-2.0 |
| s6 | hinge | wing 44 | 8 | 0 | 0.83 | 0.12 |
| s6 | hinge | blurred tree 49 | 2.8 | 91 | 43.4 | 1.38 |
| s7 | G3 | cuneiform rows 50-51 | 9.5-10 | 0-1 | 0.85-1.25 | 0.11-0.19 |
| s8 | G3 | vines 57-65 | 10 | 1 | 1.09-1.10 | 0.19 |
| s8 | G3 | small pieces 67, 68 | 8 | 0 | 0.51-0.54 | 0.08-0.09 |
| s8/s9 | G3 | winged cicada 70, 72 (= LP1 img 5 x 2.324, N5) | 8 | 18 | 2.36 | 0.44 |
| s11 | end | stipple insect 74 | 4 | 0 | 0.00 | 0.00 |
| LP1 | - | img 1 vine frame | 14 | 0 | 0.07 | 0.06 |
| LP1 | - | img 3 tree arch / img 6 tablet / img 10 women / img 14 lying man | 8 / 12 / 10 / 12 | 19 / 33 / 48 / 72 | 2.5 / 3.65 / 5.5 / 10.7 | 0.5-1.5 |
| LP1 | - | img 5 winged cicada | 4.5 | 48 | 2.36 | 0.77 |
- Two techniques: crisp black line art (dark 0-2, edge spread 0.5-1.6) and soft shaded art (dark 18-91, edge spread 2.1-43).
- G3 is crisp line art throughout (cuneiform rows, vines, small pieces). Its one soft piece is the cicada, which comes from LP1. The s9 tree is s6's tree (N2).
- G1 has both techniques: crisp crosses, scrolls and lemniscate, and soft trees, mayfly, corpse band and insect frames.
- LP1 is mostly soft shaded art (tree arch, tablet, women, lying man), with crisp two-tone only in img 1's frame. So G1's soft pieces have LP1's technique, and G3's frames are LP2's own crisp style. This repeats the grey-ink finding (T346 / SECTION_TABLE 2c) in edge terms. It does not add a new split at s5/s6 beyond the drawing kind.
- Exactly two-tone pieces (edge spread under 0.1): LP1 img 1's frame, the s1 cicada (a direct copy of LP1's side cicada, N4 score 1.0) and the PARABLE stipple. The s1 cicada keeps LP1's rendering unchanged.

### 12b. Resampling traces on the three known scaled cases (HELD, raw)
| case | known scale | stroke source -> copy | dark | edge spread source -> copy | what a plain bitmap resize would give |
|---|---|---|---|---|---|
| lemniscate 32 -> loops 17-19 (N1) | 1 / 4.8 | 16 -> 4 (/4.0) | 1 -> 21-22 | 1.57 -> 0.83-0.97 | thinner, greyer strokes (averaging), tighter edges: **matches** |
| LP1 img 5 cicada -> img 70 / 72 (N5) | x 2.324 | 4.47 -> 8 (x 1.79) | 48 -> 18 | 2.36 -> 2.36 | edge spread x ~2.3 (about 5.5) and stroke x 2.3 (about 10.4): **does not match** |
| img 70 -> img 72 cicada | x 1 (moved) | 8 -> 8 | 18 -> 18 | 2.36 -> 2.36 | identical: matches |
- The loops show the traces of a bitmap shrink of the lemniscate: strokes 4 times thinner and greyer, edges tighter.
- The s8/s9 cicada is not a bitmap enlargement of LP1's img 5 pixels. Its edges are exactly as soft as img 5's (2.36 both), and its strokes are darker and only 1.79 times wider. Both look rendered at their own size from one sharper common source.
- The three-dot rows (50 -> 56, x 0.47), measured at 05:00 local from the dot positions:
  - img 50 (s7, half B): dots at y ~1744, x 766.3 / 1183.8 / 1662.0; diameter 69-70 px, area 3533-3559 px, fully black (dark tone 0), edge spread 0.85-0.88.
  - img 56 (s7, half B): dots at y 1694, x 1297.5 / 1493.5 / 1718.0; diameter 32-33 px, area 784-817 px, fully black, edge spread 0.45-0.48.
  - Gaps 196 / 224.5 against 417.5 / 478.2, and diameters 32.5 against 69.5: both x 0.47.
  - The edge spread halves with the size, as it does for a bitmap shrink. The loops (s4 -> s1, G1, x 1/4.8) show the same trace. So both measurable shrinks inside LP2 look like a shrunk bitmap, one in each group. The one cross-book enlargement (LP1 img 5 -> 70/72) does not: it was re-drawn.

### 12c. The same check on LP1 (NOT POSSIBLE, raw)
- LP1 holds no scaled copy of its own drawings. TRANSFORM_GRAPH's part and whole matching (tg2, tg7) finds inside LP1 only mirror frames (img 1, 3-4, 10-13) and the side cicada turned 90 deg (img 15), all at scale 1.
- LP1 -> LP2 copies at scale 1 are the same bitmap (side cicada -> img 19, 1.0; lying man -> img 39, 0.997). The one scaled LP1 -> LP2 copy (img 5 -> 70/72) is re-drawn (12b).
- So the pattern reads: copies at scale 1 are the same bitmap in both books; shrinks inside LP2 are bitmap shrinks (one per group); the enlargement from LP1 is drawn anew. LP1 cannot repeat the shrink test.
- Group note: the one bitmap-shrink trace is inside G1 (s4 -> s1). The LP1 cicada reaches G3 by re-rendering, not resizing. One case each, so no group rule.

## Batch 13 (20 Oct 10:35 local): operation chains within and across the two drawing groups (from TRANSFORM_GRAPH E1-E13, L1-L3; nothing re-measured)
### 13a. Figure chains (one figure followed through every edge it takes)
| figure | chain | steps | group | half |
|---|---|---|---|---|
| five dots | s2 img 24 -(top-bottom flip)-> s5 img 40 -(180 turn)-> s10 img 73; and s2 -(left-right mirror)-> s10 directly | 2, closes into a triangle (flip then turn = mirror) | G1 -> end | A -> end |
| lemniscate | s4 img 32 -(scale 1/4.8)-> s1 img 17-19 | 1 | G1 | A |
| side cicada | LP1 img 9/13/16 -(same bitmap / mirror)-> s1 img 19 | 1 | LP1 -> G1 | A |
| lying man | LP1 img 14-16 -(left-right mirror)-> s4 img 39 | 1 | LP1 -> G1 | A |
| winged cicada | LP1 img 5 -(scale 2.32, re-drawn)-> s8 img 70 -(copy, moved +66/+67)-> s9 img 72 | 2, open | LP1 -> G3 | B |
| tree | s9 img 72 <-(same tree, 0.94, blur vs outline)-> s6 img 49 | 1 | hinge s6 + G3 | B |
| three-dot row | s7 img 50 -(scale 0.47)-> img 56 | 1, inside s7 | G3 | B |
| pictograph row | s7 img 50 -(copy)-> img 51-56 | 1, inside s7 | G3 | B |
| frames | s1 turn, s2 mirror, s3 copy, s5 copy (G1); s8-s9 mirror (G3) | 1 each | own group | A / B |

- Figures followed: 9 (incl. frames as one row). Figures present in both G1 and G3: 0. Edges between G1 and G3: 0 of 16. Edges between half A and half B: 0 (E12 is 49 <-> 72, both B).
- Longest chain in each group: 2 steps. G1's (five dots) uses two rigid symmetries and closes; G3's (winged cicada) is scale then copy and stays open.

### 13b. Shared operations and sequences
- Operations per group, edges counted: G1 + its end edges: copy 2 (E3, E4), mirror 3 (E2, E8, L2), top-bottom flip 1 (E7), 180 turn 2 (E1, E9), scale 1 (E6), same bitmap 1 (L1). G3 + s6: copy 2 (E11, E13), mirror 1 (E5), scale 2 (E10, L3), blur/outline 1 (E12).
- Single operations used by both groups: copy, left-right mirror, scale. The top-bottom flip and the turn are G1 only. G1 uses all four of copy, mirror, flip, turn (a closed set); G3 uses copy and mirror only, plus scale and blur.
- Shared sequence of two operations: none. G1's only 2-step sequence is flip -> turn; G3's is scale -> copy.
- Scale inside LP2: one bitmap shrink per group (E6 G1, between sections s4 -> s1; E10 G3, inside s7). Same operation, different use.
- Links that touch both groups go through third places only: LP1 sends a different drawing to each (2 into G1, 1 into G3), and AN END takes G1's five dots (E8, E9) next to the 10-dot stamp that G3 uses.

### 13c. What this shows about drawings vs layouts (observation; the last line is inferred)
- Every multi-page figure lives in one group: 9 of 9. The cut at s5/s6 is where one set of figures ends and another begins; no figure is carried over it, so no drawing edge can cross it.
- Layout features are page templates (line counts, start heights, picture slots), not copies of a figure, so nothing stops them from repeating across the cut, and they do (10 cross, batch 10).
- Inferred: drawings respect the cut because each group has its own figures and its own operation habit (G1 symmetry group, G3 scale/copy), while layouts are a shared page grammar. Both halves give the same picture: 0 drawing edges between A and B.
