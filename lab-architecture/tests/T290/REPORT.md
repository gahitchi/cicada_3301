# T290 Red ink layer of LP2 (15 Oct 2026, observation only)
Scripts: red.py (RGB scan of img 17-72: R>110, R-G>60, R-B>60), layer.py, grids.py, link.py. Data: red_elements.json, layer.json, grids.json. Uses atomic/chars.csv, marks.csv (red share per rune and per ornament).

## What is red
- 213 runes in 17 runs, 50 whole words (red never stops inside a word). 13 drop caps. 30 of 31 dotted ornaments (grids). 9 digits: 3299 on img 32 and the list numerals 1-5 on img 53-55 (RGB about 187/18/19). The numeral 7 on img 27 and the whole base-60 block are black. No red inside any picture.
- Correction: earlier "3299 is the only red number" (T289 addendum) is wrong; the five list numerals are red too.

## Where it sits
- Red runs: every one is a title or heading at a paragraph start (16 runs), except the 12-word red sentence on img 70 lines 5-8 that closes section 8 before the section 9 title.
- Grids: every paragraph end that closes text carries a red grid (14 of 16); the two paragraph ends without one close a number block (img 32 after the 4x4 block, img 68 after the base-60 block). Red titles end with a red grid in place of the full stop. The two red headings without a drop cap (img 24 line 9, img 32 line 0) have a red grid on both sides.
- The only black grid: img 24 line 8, closing section 2's last black sentence, the line above the red title of section 3.
- 10-dot grids (3, all half B) touch number material only: before the list (img 53), at the start of the line after it (img 55), before the base-60 block (img 66). The 4x4 block is preceded by the 13-dot grid ending its heading.
- img 32 block: the 16 numbers are |3301 - p_i| with i = F+1 over Fibonacci F (known, research map R14). Laid in the grid they run as a clockwise spiral out from row 2 col 2: 3299 (prime 2, first term) -> 3298 right -> 3296 down -> 3294, 3288 left -> 3278, 3258 up -> 3222, 3152, 3038 right -> 2838, 2472, 1820 down -> 708, 1206, 4516 left. The red number is the spiral's starting cell.
- Two 1-word 3-rune red headings with drop cap, both on line 6: img 20 (section 2) and img 56 (heading of section 8).

## Order of the red layer
Red marks starts: section and paragraph titles, drop caps, each list item's number, the first term of the block's spiral. Red grids mark ends of paragraphs and titles. The one red element that is neither is the img 70 sentence closing section 8.

## Halves (img 17-44 / 45-72)
Runs 11 / 6; red runes 124 / 89; red words 29 / 21; drop caps 8 / 5; grids 18 (one black) / 13; 10-dot grids 0 / 3; red digits 4 / 5. The atomic file reads 4 grids with a different bottom-row dot layout (img 19, 23, 32, 43, all half A); not confirmed by eye.

## Blocks checks (2) and (3)
Not run: covered. Img 32 block vs LP2 counts/GP sums is T52 (NULL) and its law is R14. Base-60 block as bytes, text, container, image, other bases is M-J18 (NULL).

## Addendum 1 (coordinator questions, 15 Oct 13:05)
### Section junctions in the red layer
| junction | how the last text of the section ends | red on the last page after it | how the next section opens |
|---|---|---|---|
| 1/2 | red grid (img 19 L8) | nothing | img 20 red title + drop cap |
| 2/3 | BLACK grid (img 24 L8) | line 9: red grid, 5-word red title (2 sentences, red 4-dot stop between), red grid | img 25 drop cap, red runs into 9-word sentence |
| 3/4 | red grid (img 31 L6) | nothing | img 32 red grid, 2-word heading (no drop cap), red grid; number block; title + drop cap on line 5 |
| 4/5 | red grid (img 39 L5) | nothing | img 40 red title + drop cap |
| 5/6 | red grid (img 43 L11) | nothing | img 44 red title + drop cap |
| 6/7 | red grid (img 49 L5) | nothing | img 50 red title + drop cap |
| 7/8 | red grid (img 56 L5) | line 6: 1-word red heading + drop cap, red grid, black text ending in a red grid (L11) | img 57 drop cap, red runs into 8-word sentence |
| 8/9 | ordinary BLACK 4-dot stop (img 70 L5) | lines 5-8: 12-word red sentence, no drop cap, ending in a red grid | img 71 red title + drop cap |
Only 2/3 and 8/9 break the pattern; 3/4 and 7/8 do not. What the two share: red words WITHOUT a drop cap stand on the same last page right after the black text, and that black text then ends in a black mark, not a red grid. At 7/8 the red heading on the last page has a drop cap and the black text ends red. At 3/4 the red heading without drop cap is on the next page, and the black text ends red.

### Spiral in the img 32 block
Consecutive terms of the sequence |3301 - p_i|, i = F+1 (Fibonacci F = 0,1,2,3,5,8,...,987), always sit in neighbouring cells, and the path turns clockwise: 3299 (r2c2) > 3298 (r2c3) > 3296 (r3c3) > 3294 (r3c2) > 3288 (r3c1) > 3278 (r2c1) > 3258 (r1c1) > 3222, 3152, 3038 (r1c2-c4) > 2838, 2472, 1820 (r2c4-r4c4) > 708, 1206, 4516 (r4c3-r4c1). Moves: right 1, down 1, left 2, up 2, right 3, down 3, left 3: the square spiral. Values fall from 3299 to 708 (primes 2 up to 2593); the last two primes pass 3301 (4507, 7817), so the printed difference rises again: 1206, 4516.

## T291 What sets junctions 2/3 and 8/9 apart (15 Oct 13:30; atomic runes/lines, T283 sentences)
- Pages whose first rune is red: img 17, 20, 25, 32, 40, 44, 50, 57, 71, exactly the 9 section openings. Pages whose last rune is red: img 24 and img 70 only, exactly the two broken junctions, one in each half.
- On both pages the red stands on the bottom lines (img 24 line 9 of 10; img 70 lines 5-8 of 9), has no drop cap, and follows the section's last black sentence (7 words on img 24, 18 words with a quote on img 70), which ends in a black mark (black 13-dot grid on img 24, ordinary black 4-dot stop on img 70).
- What the red is differs: img 24 is section 3's title (2 + 3 words, two red sentences); img 70 is a 14-word red sentence (12 if two disputed word dots are read as joins) that belongs to section 8, with section 9's own title on the next page.
- The other junction with red on the last page (7/8, img 56) puts its 1-word heading with a drop cap mid-page (line 6 of 12) and black text follows it, so the page ends black and the black text before it ends with a red grid.
- Last black sentence before each junction: 43, 7, 10, 4, 19, 19, 7/32, 18 words: nothing marks 2/3 and 8/9 out by length.

## T292 Red layer on the solved pages (LP1 img 1-16), read through the plaintext (15 Oct 13:50)
Assumption named: LP1 and LP2 share layout habits (as the red-opening rule showed). LP1 used only to learn what an element means. Scan: red_lp1.py -> red_elements_lp1.json; plaintext from atomic chars plain_latin; crops checked by eye.
- Red runs (atomic): A WARNING, FOR ALL IS SACRED, WELCOME, WISDOM, SOME WISDOM, KNOW THIS (img 5), A KOAN, AN INSTRUCTION (x3), THE LOSS OF DIVINITY, CONSUMPTION, PRESERVATION, ADHERENCE, SOME WISDOM, A KOAN, KNOW THIS (img 16). Plus one atomic missed: img 4 bottom, small red line. Titles are 1-4 word labels.
- Pages ending in red: img 1 and img 4.
  - img 1: black "...EITHER THE WORDS OR THEIR NUMBERS" ends in an ordinary black 4-dot stop; then red "FOR ALL IS SACRED" + red grid closes the page and the WARNING section. Same form as LP2 img 70 (black 4-dot stop, red sentence without drop cap, red grid, page end, next section's title on the next page).
  - img 4: black text ends "...FOR ALL THAT LIVES IS HOLY" with a BLACK grid; then a small red line between red grids: "AN INSTRUCTION. COMMAND YOUR OWN SELF." closes the page; img 5 opens with its own red title SOME WISDOM. Same form as LP2 img 24 (black grid, red line bracketed by red grids, 2 words then a short sentence, page end). In LP1 that line closes the section before; it is not the next section's title.
- Black grids in LP1: img 4 L6 (before red title WISDOM with drop cap on the same page), img 4 L11 (above), img 5 L3 (before red KNOW THIS on the same page), img 9 (unlinked), img 12 L4 (a 5-dot mark mid-sentence). In the three readable cases the black grid closes black text that has red text after it on the same page.
- Red headings without drop cap introducing numbers: "KNOW THIS" on img 5 and img 16, each followed by a black number block. LP2 match: img 32 line 0 red 2-word heading without drop cap, then the 4x4 block.
- Red digits in LP1: list numerals "1" (img 10) and "2" (img 11) of AN INSTRUCTION's list, same glyph size as LP2's red 1-5 (about 116 x 49 px for "1"). Number blocks on img 5 and img 16 are black. No LP1 counterpart for a red number inside a block (LP2's 3299).
- Two readings of the img 24 red line, undecided: A (T286) section 3's title carried on the page before; B (T292) a closing line of section 2. Statements that hold only under A: "sections 3 and 8 both have their title words on the page before" and "section 2 ends carrying section 3's title" (section 8's heading on img 56 is unaffected); "every red title is followed by a 22-80 word sentence, except the run-ins" keeps its exceptions under both readings (under B section 3 simply has no title).

## T293 Number material as its own layer (15 Oct 14:05)
| item | section | where in section (words) | ink | what precedes it |
|---|---|---|---|---|
| numeral 7 (img 27) | 3 | word 150 of 383 | black | running text |
| 4x4 block (img 32) | 4 | after word 2 of 437 (the line-0 heading) | black, 3299 red (spiral start) | red heading between red 13-dot grids |
| list 1-5 (img 53-55) | 7 | words 193-287 of 378 | numerals red | red 10-dot grid; another after |
| base-60 block (img 66-68) | 8 | after word 551 of 669 | black | red 10-dot grid |
- Numbers sit only in marked sections, in two pairs of neighbouring sections, one pair per half: 3+4 (half A) and 7+8 (half B). In each pair the first section carries a small number set inside its text (the 7; the list 1-5) and the second carries a block (4x4; base-60). Section 2, the other marked section, has none.
- Commas against numbers: s3 comma after the 7 (222 vs 150); s4 comma after the block (324); s7 comma inside the list (281, item 4); s8 comma before the block (373 vs 551). No common order.
- Each pair holds exactly one red number set: 3299 in half A's block, the list numerals 1-5 in half B's text set.
- Solved pages (layout reference only): block on img 5 (after red KNOW THIS), list 1-2 on img 10-11 (red numerals), block on img 16 (after red KNOW THIS); no lone digit inside text.

## T294 The two halves side by side (15 Oct 14:40; counts and positions only)
Half A = img 17-44, half B = img 45-72. The split falls inside section 6: A holds sections 1-5 whole and section 6's opening page (img 44); B holds the rest of section 6 and sections 7-9.
Section openings in each half: A img 17 (s1 P), 20 (s2 M), 25 (s3 M), 32 (s4 M), 40 (s5 P), 44 (s6 P); B img 50 (s7 M), 57 (s8 M), 71 (s9 P).

| element | half A (img) | half B (img) |
|---|---|---|
| red runs / drop caps | 11 / 8 | 6 / 5 |
| paragraph ends | 8: 19, 20, 23, 24, 31, 32, 39, 43 | 8: 49, 50, 56, 56, 66, 68, 70, 72 |
| page ending in red | 24 | 70 |
| black ornament | 24 | none |
| 10-dot ornaments | none | 53, 55, 66 |
| 1-word 3-rune red heading with drop cap, line 6 | 20 (s2) | 56 (s7/s8) |
| second red title on line 5 with drop cap | 32 (s4) | 50 (s7) |
| red title on line 4 with drop cap (4 words) | 23 (s2) | none |
| red heading without drop cap on a start page | 32 line 0 (s4, above the block) | none |
| run-in opening | 25 (s3) | 57 (s8) |
| small number set in text | 27 (the 7, s3) | 53-55 (list 1-5, s7) |
| number block | 32 (4x4, s4) | 66-68 (base-60, s8) |
| red number set | 3299 inside the block | the list numerals |
| commas | 3: 22 (s2), 28 (s3), 37 (s4) | 2: 55 (s7), 63 (s8) |
| quotes | 4: 23, 24 (s2); 39, 39 (s4) | 10: 57 x4, 59 x3, 60, 70 x2 (all s8) |
| apostrophes | 2: 21 (s2), 38 (s4) | 2: 52 (s7), 58 (s8) |
| cicada pictures | 19 (end of s1); wing on 44 | 70 (end of s8), 72 (end of s9) |
| other pictures (T286) | crosses 17-19, scroll frames s2, five dots 24 and 40, bare trees 25-31, mayfly 31, lemniscate 32, corpse 39, insect frames 41-43 | blurred tree 49, three-dot rows 50 and 56, vine frames s8-s9 |
| img 24 red line | reading A: s3's title; reading B: a closing line of s2 | (no second such line; img 70 is a red closing sentence) |

Counterparts found in both halves: red-ending page; 1-word line-6 heading; line-5 second title; run-in opening; small number set; number block; one red number set; apostrophes in two marked sections; paragraph ends 8 and 8; cicadas at section ends.
No counterpart: black ornament (A), line-4 title (A), red heading without drop cap above a block (A), 10-dot ornaments (B), the red closing sentence (B; under reading B of img 24 its counterpart is the img 24 line).

Order of the matched elements (H = 1-word line-6 heading, E = red-ending page, R = run-in, n = small number set, K = block, T = line-5 second title):
- A: H (20), E (24), R (25), n (27), K (32, lines 1-4), T (32, line 5)
- B: T (50), n (53-55), H (56), R (57), K (66-68), E (70)
Neither the same order nor reversed. Kept in both halves: H before R, R before K, n before K. Changed: T stands after the block in A and opens the run in B; E stands just before the run-in in A and last in B.

## T295 Pictures as a layer (15 Oct 14:55; image-key/results/drawings.json, 47 distinct pieces in img 17-72, repeats from its "also" lists; T180/T286 names)
| section (kind) | pages | frame repeated on every page? | single pictures | pages with no drawing |
|---|---|---|---|---|
| 1 (P) | 17-19 | yes, cross frames | cicada 19 (last page) | none |
| 2 (M) | 20-24 | yes, spiral scroll frames (a variant piece only on 24) | five dots 24 (marks) | none |
| 3 (M) | 25-31 | yes, bare trees | mayfly 31 (last page) | none |
| 4 (M) | 32-39 | no | lemniscate 32, directly under the 4x4 block and above the line-5 red title; fallen cross over corpse 39 (last page) | 33-38 |
| 5 (P) | 40-43 | on 41-43 only, insect frames | five dots 40 (marks) | 40 |
| 6 (P) | 44-49 | no | cicada wing 44 (first page), blurred tree 49 (last page) | 45-48 |
| 7 (M) | 50-56 | yes, cuneiform-like rows (bottom of 50, top of 51-56) | none | none |
| 8 (M) | 57-70 | yes, vine frames (one bitmap) | cicada 70 (last page) | none |
| 9 (P) | 71-72 | yes, the same vine frames as s8 | cicada 72 (same piece as 70) | none |
- Pieces first seen: half A 30, half B 17. Pages with a drawing: A 21 of 28 (none on 33-38, 40), B 24 of 28 (none on 45-48).
- Only two sections have no repeated frame: 4 (marked) and 6 (plain); both have a picture on their first and last page and bare pages between. Only one frame family crosses a section start: the vine frames run from s8 into s9.
- Against the red layer: the two red-ending pages are both last pages of a framed section, img 24 (last scroll-frame page, the only page with the variant frame piece) and img 70 (cicada, repeated on 72 at the book end). The line-6 1-word headings sit on framed pages (20 scroll frames, 56 last page of the rows); the line-5 second titles sit on 32 (lemniscate just above it) and 50 (first page of the rows).
- Against the number pairs: pair A = s3 framed (trees) + s4 unframed, whose block carries the lemniscate directly beneath it. Pair B = s7 framed (rows, the list sits inside them) + s8 framed (vines run past the base-60 block; the small pieces on 67-68 are vine sprigs, not drawings tied to the block). Only the 4x4 block has a drawing of its own.
- Against section kinds: frames in plain s1, s5 (partly), s9 and marked s2, s3, s7, s8; no frames in marked s4 and plain s6.
- Insects: cicadas 19, 70, 72 and wing 44; mayfly 31; insect frames 41-43. Three of the four cicada items end a section (19, 70, 72); the wing opens one (44).

## T296 What sections 4 and 6 share (15 Oct 16:05; atomic pages.csv + T286-T295)
Shared by 4 and 6 and by no other section:
- no repeated frame (T295);
- a single picture on both the first and the last page (4: lemniscate 32, corpse under fallen cross 39; 6: cicada wing 44, blurred tree 49); every other section has a frame or a picture at one end only;
- bare middle pages, each a full 12-line rune page with no drawing (4: 33-38; 6: 45-48);
- a 6-line last page (39: 131 runes; 49: 121 runes). Other last pages: 9, 10, 7, 12, 12, 9, 4 lines.
Only one of them:
- 4: marked; 2 paragraphs; red heading without drop cap over the 4x4 block (red 3299) and line-5 second title; comma (word 324), 2 quotes and 1 apostrophe (img 38-39); wholly in half A; 8 pages.
- 6: plain; 1 paragraph; one red title (3, 12, 4 runes); no commas, quotes, apostrophes or numbers; straddles the half split (44 in A, 45-49 in B); 6 pages.
- Between them stands section 5 (img 40-43), whose opening page 40 also has no drawing (five dots only); frames there cover 41-43 only.

## T297 Page fill (lines per page, img 17-72; atomic pages.csv)
17:12 18:12 19:9 20:11 21:12 22:12 23:10 24:10 25:12 26-30:12 31:7 32:12 33-38:12 39:6 40:10 41-43:12 44:11 45-48:12 49:6 50:11 51:12 52:12 53:11 54:11 55:11 56:12 57:11 58-65:12 66:13 67:13 68:13 69:12 70:9 71:11 72:4
- Every page is 12 lines except where a layout element sits: section first pages (20, 40, 44, 50, 57, 71 at 10-11 lines; 17, 25, 32 keep 12), section last pages (19, 24, 31, 39, 49, 70, 72 at 4-10; 43 and 56 keep 12), img 23 (paragraph end + line-4 red title), the list pages 53-55 (11) and the base-60 pages 66-68 (13, the only pages over 12).
- No page outside those places departs from 12. Page fill adds no structure beyond the layout already mapped. Halves: short last pages A 19, 24, 31, 39; B 49, 70, 72.

## T298 Word-length shapes of LP2's red closing lines against LP1 (15 Oct 16:50)
LP2: img 24 red line [2,4] + [3,2,3]; img 70 red sentence [5,4,4,11,2,3,2,6,5,5,2,2] (atomic word ids) or [1,4,4,4,11,1,1,3,2,6,5,5,2,2] (T283).
LP1 red lines (rune word lengths): A WARNING [1,5]; FOR ALL IS SACRED [3,3,2,6]; WELCOME [7]; WISDOM [6]; AN INSTRUCTION [2,10] + COMMAND YOUR OWN SELF [7,4,3,4]; SOME WISDOM [4,6]; A KOAN [1,4]; THE LOSS OF DIVINITY [2,4,2,8]; CONSUMPTION [10]; PRESERVATION [11]; ADHERENCE [9]; KNOW THIS [4,3].
Exact matches: none, against the red lines or against any of LP1's sentences. Nearest: [2,4] is the start of THE LOSS OF DIVINITY [2,4,2,8], a prefix only. The T292 twins differ: [2,4]+[3,2,3] vs [2,10]+[7,4,3,4]; 12-14 words vs [3,3,2,6].

## T300 Ornament grammar: dot counts and shapes, LP2 against the solved pages (15 Oct 17:10; atomic marks.csv)
LP1 (img 1-16), 34 grids:
- 11 dots, columns 3-5-3: 24 (20 red, 4 black). Red ones close a red title (A WARNING, WELCOME, WISDOM, SOME WISDOM, A KOAN, AN INSTRUCTION, THE LOSS OF DIVINITY, KNOW THIS) or close a paragraph/section. Black ones close black text that has red after it on the same page (img 4 L6, 4 L11, 5 L3; img 9 unlinked).
- 10 dots, columns 3-4-3: 9, all red, all in img 10-12, the part of THE LOSS OF DIVINITY split into the named sub-parts CONSUMPTION, PRESERVATION, ADHERENCE (they close those sub-titles and their paragraphs). The red list numerals 1 and 2 (img 10-11) sit in the same stretch.
- 5 dots, 4 x 3: 1 black, img 12 L4, mid-sentence ("...AND BE RIGHT <> OR WE FOLLOW REASON...").
LP2 (img 17-72), 31 grids:
- 13 dots, columns 4-5-4: 28 (27 red, 1 black img 24 L8). Same jobs as LP1's 11-dot grid: close red titles and paragraphs; the black one closes black text with red after it on the same page. Bottom-row variant (atomic reading, unconfirmed by eye) 4 times, all half A: img 19, 23, 32, 43.
- 10 dots, columns 3-4-3: 3, all red, all half B: img 53 (before the list), 55 (after it), 66 (before the base-60 block). Same shape as LP1's 10-dot grid; in both books it appears only in the stretch that holds the red-numbered list.
- No 5-dot mark. Other dot groups: the five dots on img 24 (closing s2) and img 40 (opening s5) are drawings (T286/T295); 8 dot clusters per page on 57-72 belong to the vine frames; 2 big dots on img 39.
Counts by half: A 18 grids (14 thirteen-dot standard, 4 variant, 0 ten-dot; 1 black); B 13 grids (10 thirteen-dot, 3 ten-dot). The dot counts (13, 10) equal no item count beside them (list has 5 items; s5's dot group has 5).

## T301 The solved end pages (img 73 AN END, img 74 PARABLE) and the 10-dot pair (15 Oct 17:25; marks.csv, lines.csv, crop of img 73 by eye)
Correction to T300: its LP1 template covered img 1-16 only. The solved pages after LP2 use LP2's ornaments, not LP1's 11-dot one:
- img 73 (AN END): red drop cap + red title, closed by a red 13-dot grid (4-5-4); black text of 2.5 lines closed by a red 10-dot grid (3-4-3, line 2); a black hex block of 5 rows (26, 25, 25, 27, 25 characters, lines 3-7); 2 black lines closed by a red 13-dot grid (line 9). 10 lines on the page. One black three-dot mark (comma) on line 0.
- img 74 (PARABLE): red 13-dot grid after the title; one 23-dot red grid (5 columns 4-5-5-5-4, line 4), the only one of its kind.
- So 10-dot grids sit in three places: LP1 img 10-12 (sub-parts + red list 1-2), LP2 img 53/55 (red list 1-5) and 66 (base-60 block), img 73 (hex block).
Img 73 next to LP2 img 66-68:
| | img 73 hex block | LP2 base-60 block |
|---|---|---|
| directly before | black sentence closed by a red 10-dot grid | black sentence closed by a red 10-dot grid (66 L2), then a paragraph end |
| red title before it | on the same page, 2 lines up (AN END) | on img 57, the section opening (9 pages earlier) |
| block | 5 rows, 25-27 hex characters, black | 32 rows (66: 10, 67: 13, 68: 9), 8 two-character tokens per row, black |
| directly after | 2 black lines closed by a red 13-dot grid | paragraph end with no grid (68), then text |
| lines per page | 10 | 13, 13, 13 |
Shared: a black sentence closed by a red 10-dot grid immediately before a black data block, in both. Different: what follows, block size, page fill.
Order and spacing of the 10-dot pairs: LP1 list (img 10-12) then data block (img 73), with all of LP2 between them; LP2 list (img 53-55) then data block (img 66-68), 11 pages apart inside section 7-8. Same order (list first, block second); spacing not the same.

## T302 Img 73 (AN END) and img 74 (PARABLE) read in LP2's own grammar (15 Oct 17:35; RGB scan red_end.py, atomic chars/marks, both pages viewed)
| | img 73 AN END | img 74 PARABLE |
|---|---|---|
| red | drop cap + red title (2 words), line 0 | drop cap + red title (1 word), line 0 |
| ornaments | red 13-dot closes the title; red 10-dot closes the sentence before the hex block (line 2); red 13-dot closes the last sentence (line 9, page end) | red 13-dot closes the title; red 23-dot (5 columns 4-5-5-5-4) closes the last sentence, paragraph and page (line 4) |
| other marks | 1 black three-dot comma (line 0); black 4-dot stops | black 4-dot stops |
| numbers | black hex block, 5 rows (lines 3-7) | none |
| picture | none | stippled insect below the text |
| lines | 10 | 5 |
| sentences / paragraph ends | 3 / 3 | 4 / 1 |
| quotes | 0 | 0 |
Against LP2 rules: both pages open like an LP2 section (red title + drop cap on line 0, title closed by a red 13-dot grid); every paragraph end that closes text carries a red grid; no red follows black text on either page, so the closing-before-red rule does not arise. Unlike LP2's titled openings, the sentence after each title is short (about 12 and 7 words), not 22-80.
Against the halves: the 10-dot grid before a data block is a half-B element (LP2 img 53, 55, 66); the 13-dot grid is in both halves. Nothing on these pages is half-A-only.
The 23-dot grid stands at the very end of the PARABLE, after "...FIND THE DIVINITY WITHIN AND EMERGE", closing the last sentence of the solved book; it is the only grid of that size anywhere.
As LP2 sections: each page opens with its own red title and drop cap, so in LP2's grammar they read as two sections, not one: img 73 marked (comma, data block, 10-dot grid, 3 paragraphs), img 74 plain (one paragraph, one red title, runes, stops), with a picture at its end like LP2's closing cicadas (19, 70, 72). Continuing the order: ... s8 M, s9 P, AN END M, PARABLE P.

## T303 LP2 frame rules on the readable end pages (15 Oct 17:40; atomic chars plaintext)
Plaintext with marks: AN END [red 13] WITHIN THE DEEP WEB [comma] THERE EXISTS A PAGE THAT HASHES TO [red 10-dot] [para] hex block (5 rows) [para] IT IS THE DUTY OF EVERY PILGRIM TO SEEK OUT THIS PAGE [red 13] [para][page end] | PARABLE [red 13] LIKE THE INSTAR TUNNELING TO THE SURFACE [.] WE MUST SHED OUR OWN CIRCUMFERENCES [.] FIND THE DIVINITY WITHIN AND EMERGE [red 23-dot] [para][page end].
- Comma rule (T286): AN END has one red start, so there is no second red start; the comma sits in paragraph 1, in the first sentence after the title, after word 4 ("WEB"). Rule not applicable (needs a second red start).
- Plain rule: PARABLE has no comma (English would put one after INSTAR), no quote, apostrophe, digit or paragraph break inside; holds.
- Red title as its own sentence (T276): AN END and PARABLE each stand as a title sentence closed by their own red grid; holds.
- Beside the marks: comma between DEEP WEB | THERE EXISTS; 10-dot grid between HASHES TO | the hex block; 23-dot grid after AND EMERGE, last words of the book; paragraph ends after HASHES TO, after the hex block, after THIS PAGE, after AND EMERGE.

## T304 Two open marks checked by eye (15 Oct 17:50)
1. Five dots (img 24 bottom, img 40 top) vs LP1's black 5-dot mark (img 12 line 4):
- img 24 and 40: five large round black dots, scattered (not in a grid), outside the text block: below the last line on 24, above the title on 40. Each dot is far larger than a grid dot.
- img 12: five small square dots at word-dot size, inside a text line (x 654-710, y 1517-1560; 56 x 43 px, smaller than a 13-dot grid at about 40 x 85 px), laid 1 / 3 / 1 like a three-dot comma with a word dot each side. Plaintext: "WE FOLLOW DOGMA SO THAT WE CAN BELONG AND BE RIGHT [mark] OR WE FOLLOW REASON SO WE CAN BELONG AND BE RIGHT", where English puts a comma.
- Not the same mark: different size, shape, place and job. T300 stands (the img 12 mark has no LP2 match except as a comma; LP2's commas are the plain three-dot form).
2. The four half-A grids read as a variant bottom row (img 19 L8, 23 L4, 32 L5, 43 L11): dot centres measured in the image give rows 1/2/1/2/1/2/1/2/1 for all 31 thirteen-dot grids in img 17-74, the four included. The variant is a transcription artefact; there is one 13-dot shape. T290/T300 corrected.

## T305-T307 Cheap batch on the end pages (15 Oct 18:05)
Already on record before this batch (decoded-pages-inventory/CATALOGUE 28 Sep): 10-dot grids on LP1 img 10-12 and img 73; the 23-dot grid; AN END's totient key and literal F at index 56; AN END's five dots as the mirror of img 24's (research map R15); the PARABLE insect as a stippled 96 dpi bitmap. T301 restated the 10-dot finding.
T305 Number blocks end bare. Every paragraph that ends in numbers has no ornament: LP1 img 5 (KNOW THIS block, line 9), img 16 (KNOW THIS block, line 9), img 73 (hex block, line 7), LP2 img 32 (4x4 block) and img 68 (base-60 block): 5 of 5. Every paragraph that ends in runes on the readable pages carries a grid where atomic links one (img 4 L12 and img 9 have grids atomic did not link). LP1's list on img 10-12 contains no paragraph end.
T306 Encipherment of the end pages. AN END (85 runes): key = phi(p) mod 29 over the primes in order; one deviation, rune 56, plaintext F (in "OF") written as F with the key not advancing: LP1's literal-F rule. Ciphertext doublets 2 (plaintext 3), so no doublet suppression: not LP2's rule. PARABLE (95 runes): not enciphered (every key difference 0). The end pages follow LP1's front rule, not LP2's.
T307 The last insect. PARABLE's insect is stippled (dots only); LP2's closing cicadas are line drawings: img 19 a side-view cicada, img 70 and 72 the same winged logo cicada. Not alike in style, pose or size; not pixel-identical. By eye the PARABLE figure has the pose of the insect in LP2's frames on img 41-43 (raised V of legs or antennae, four wings, straight body, three long tails), drawn there in grey blur and here in dots; the mayfly on img 31 is a side-view line drawing.

## T308 Drawing motifs by section kind (15 Oct 18:20; T295 table, catalogue, crops viewed in T307)
| motif | sections (kind) | style |
|---|---|---|
| cross frames | 1 (P) | line |
| fallen cross over corpse | 4 (M) | grey |
| cicada, side view | 1 (P), img 19 | line |
| cicada wing | 6 (P), img 44 | line |
| winged cicada | 8 (M) img 70, 9 (P) img 72 | line with grey |
| spiral scroll frames | 2 (M) | line |
| bare-tree frames | 3 (M) | grey |
| blurred tree | 6 (P), img 49 | grey |
| mayfly, side view | 3 (M), img 31 | line |
| three-tailed insect, front view | 5 (P) frames 41-43; 11 (P) PARABLE | grey blur (s5), stipple (s11) |
| infinity loop | 4 (M) | line |
| row frames | 7 (M) | line |
| vine frames with dot clusters | 8 (M), 9 (P) | line |
| five large dots | 2 (M) img 24, 5 (P) img 40, 10 (M) img 73 | solid dots |
| three large dots in a row | 7 (M) img 50 | solid dots |
Only in plain sections: the three-tailed front-view insect (s5 half A, s11 after half B), and the cicada side view and wing (s1, s6; half A only). Only in marked sections: scroll frames (s2), bare-tree frames and the side-view mayfly (s3), infinity loop and corpse (s4), row frames (s7), three dots (s7); each in one section only. Mixed: winged cicada, vine frames, trees, crosses, five dots.
Style by kind: stipple only in s11 (P); grey in s3, s4, s8 (M) and s5, s6, s9 (P); line in both.

## T309 Large round dots (64-70 px, solid) across all 75 page images (scan dots.py)
- img 1 (A WARNING, LP1): 2, centred top (1177, 381) and bottom (1190, 3210).
- img 24: 5 below the text, centres (1297,2867) (1528,2937) (797,3106) (1480,3128) (993,3167).
- img 40: 5 above the title, (993,508) (1480,547) (797,569) (1528,738) (1297,808): the same five x positions as img 24, mirrored top-bottom.
- img 50: 3 in a horizontal row at y 1744, x 767, 1184, 1662, between the paragraph ending on line 4 and the red line-5 title. Img 56 has the same three-dot figure scaled 0.469 (dots below this scan's size limit; state-machine T70-T73), at the s7/s8 junction, with the same 7:8 gap ratio.
- img 73 (AN END): 5 below the text, (1104,2448) (874,2517) (1604,2687) (922,2708) (1408,2748): the left-right mirror of img 24 moved up (catalogue, R15).
- None elsewhere in LP2 half B, LP1 or img 74. The five-dot group: twice in half A (24, 40) and once on AN END; half B of LP2 has only the three-dot rows on img 50 and 56 (both s7, which opens and closes with them).
Correction to T302: img 73 has a drawing, the five large dots below the text.

## T310 Plain-section insects in reading order (15 Oct 18:35; crops by eye, drawings.json boxes)
| order | section, img | what is drawn | view | where, size (px) | style |
|---|---|---|---|---|---|
| 1 | s1, img 19 | whole insect: body, legs, wings folded along the body | side | bottom of last page, 686 x 236 | bold line |
| 2 | s5, img 41-43 | four insects per page, each with four spread wings, legs raised in a V, three long tails; pairs mirrored top/bottom and joined by the tails into a long diamond | top | left and right margins, each about 181 x 491 | grey blur |
| 3 | s6, img 44 | one wing alone, veins drawn, no body | flat | top of first page, above the title, 1156 x 354 | line |
| 4 | s9, img 72 | whole insect: four spread wings, head, segmented body | top | bottom of last page, 1133 x 404 (same piece as img 70) | line with grey |
| 5 | s11, img 74 | insect with four spread wings, legs raised in a V, three long tails (the s5 figure) | top | below the text, about 958 x 1021 | dots only |
Steps: side view of a whole body (1), then top views (2-5). The three-tailed figure appears twice (2, 5), once in grey frames and once alone in dots. Each half has the same step "whole cicada, then the three-tailed figure": half A s1 -> s5, half B and end s9 -> s11. Half A adds the lone wing (s6) after the three-tailed figure; half B has nothing between s9 and s11.

## T311 Dot figures, exact positions (page pixels, 2400 x 3600)
- img 24, dots 69-70 px: (1297,2867) (1528,2937) (797,3106) (1480,3128) (993,3167). Figure: no line, cross, arc or quincunx; two close pairs (1528/1480, 197 px apart; 797/993, 205 px) and one lone top dot. Span x 797-1528 inside the text block (x 589-1810), below the last line.
- img 40: (993,508) (1480,547) (797,569) (1528,738) (1297,808): x unchanged, y' = 3675 - y for all five (exact). Top-bottom flip, above the title.
- img 73: (1104,2448) (874,2517) (1604,2687) (922,2708) (1408,2748): x' = 2401/2402 - x (axis = page centre 1201), y' = y - 419/420. Left-right flip, moved up.
- img 50, dots 69-70 px: (767,1744) (1184,1744) (1662,1744); gaps 417, 478 (ratio 0.872). Between line 4 (paragraph end) and the line-5 red title with drop cap.
- img 56, dots 32-33 px: (1298,1693) (1494,1693) (1718,1693); gaps 196, 224 (ratio 0.875). Scale 0.47 of img 50 (gaps and dot size), same orientation (shorter gap on the left): a scaled copy, not a mirror. On line 5 to the right of the paragraph end, just above the line-6 red heading with drop cap.
- img 1: 2 dots, 64 px, (1177,381) and (1190,3210): near the page centre line, above the first line and at the page bottom.
- Both three-dot rows stand directly before a red drop-cap heading inside section 7 (line 5 on img 50, line 6 on img 56).

## T312 Drawing key points as pointers (2026-10-15 21:23, NULL)
Script tests/T312/points.py, full list tests/T312/out.txt. 47 crops (top, bottom, left, right extreme ink pixel + centre) and the big dots of img 24, 40, 50, 56, 73 = 352 points, each mapped to the nearest located line of its own page (band +-50 px of line centre, pitch 188) and to the character under it or the row start/end.
- 275 points fall in line gaps, 62 at row starts/ends in the margin, 0 on a rune, 5 on img 67 (no text). Shifted copies (+-150 px, +-94 px, 50 runs): 278.7 gaps, 54.5 row starts/ends, 2.8 on runes.
- Red drop-cap rows: 4 real (img 20 scroll top and centre, img 25 tree top and right tip, all at the drop cap the frame stands next to) vs 3.5 shifted.
- Only alignment that repeats on both its pages: the three-dot rows. img 50: dots at y 1744 in the empty line slot between L4 (ends in a clause mark, x 1486) and L5 (drop cap); img 56: dots on the baseline of L5, filling the line after its last word and clause mark (x 883), before the L6 red heading. Both = after a paragraph end, before a red drop cap (half B only, s7).
- Five-dot figures (24, 40, 73) sit 350-710 px outside the text block, on no line.
- No tail, tip or column alignment recurs.

## T313 Altered first-of-run art copies (2026-10-15 21:23, NULL)
Script tests/T313/diff2.py, maps tests/T313/diff_*.png (grey both, pink edge change, blue interior change). Tar originals (2014.tar), RGB, change = any channel differs > 48, text block masked.
| pair | changed px | on ink edges | away from edges | ink only A / only B | shift |
|---|---|---|---|---|---|
| 17 vs 18 | 13,913 | 13,731 | 182 (largest 7 px) | 4,388 / 4,598 | none |
| 20 vs 21 | 8,100 | 8,093 | 7 | 2,334 / 2,335 | none |
| 25 vs 27 | 16,075 | 16,064 | 11 | 5,432 / 5,604 | none |
| 42 vs 43 | 7,072 | 5,655 | 1,417 (1-px lines along the bodies) | 3,484 / 3,469 | dy -1, dx -1 (XOR 7,038 -> 2,382) |
- Changes spread over the whole outline: left/right of text 7,194/6,694 (17), 4,235/3,847 (20), 3,371/3,701 (42); height thirds even (17: 4,314/4,915/4,684; 25: 5,157/5,643/5,275). 25's tree is left only.
- No shape, letter, digit or line in the changed pixels. 17, 20, 25 differ the same way (outline re-rasterised, no net shift); 42 differs by a 1-px diagonal shift.

## T314 Drawing counts (2026-10-15, NULL as numbers)
tests/T314/count.py, count2.py, counts.txt. Page pixels from the 2014.tar originals, RGB.
- Ink tones: every drawing is black (grey peak 4) with no red. A second, light grey family (184-228) appears only on img 25-27 (small figure) and img 39, 41, 42 (the grey insects, corpse page). Half B drawings are all black.
- PARABLE insect (img 74): stippled with 4x4 px square dots (419 single dots, 182 of 4x5 px, the rest merged). There are 814 separate ink pieces below the text: 128 left wing, 511 body, 175 right wing. The count is the same at thresholds 100-200 (bitonal art).
- By eye: three long tails on the img 31 mayfly, the img 41-43 grey insects and the PARABLE insect; four wings on the img 70 cicada and the img 41-43 insects.
- Frame runs by page: crosses 3 (17-19), scrolls 5 (20-24), trees 7 (25-31), insects 3 (41-43), vines 16 (57-72). Scroll pieces on img 20 repeat 875 px apart.
- None of these counts equals 3301, 3299, 1033, 29, a base-60 value, or a section or page count.

## T315 Shapes as functions (2026-10-15, NULL)
tests/T315/fits.py, spiral.py.
- Five-dot figures (24, 40, 73) are the same 10 distances (196.9 ... 750.3; ratios to the shortest 1, 1.042, 1.226, 1.619, 2.169, 2.481, 2.814, 2.957, 3.470, 3.810). They are not on a circle: rms 71 px, against a median of 42 for 5 random points in the same box. The angular gaps 138/23/128/39/32 deg are not a regular pentagon.
- The three-dot rows have gaps of 417 and 478 px (ratio 0.872, close to 7:8, as T72 found).
- The img 32 lemniscate is not a Bernoulli lemniscate: the lobes are unequal (left 297x166, right 247x142; ratio 1.20 wide, 1.17 high). It crosses at x 1172.
- Spirals traced from their inner end, with the centre left free (Archimedean r=a+bt vs logarithmic r=a e^(bt), rms in px; the same points in shuffled order give 16-27 px):
  - img 20 scroll lower curl: 2.0 turns; Archimedean 5.3 (b 10.0 px/rad), log 6.3.
  - img 20 second scroll top curl: 2.2 turns; Archimedean 7.3, log 5.5 (b 0.149).
  - img 57/58 vine top curl (mirror pair): 1.5 turns; log 4.2 (b 0.186/0.189), Archimedean 5.4.
  - vine curl at y ~1259: 1.3-1.5 turns; log 11.5 (b 0.297/0.295), Archimedean 15.6.
  - vine curl at y ~1586: 1.3 turns; log 18.0 (b 0.222), Archimedean 19.9.
  - The golden spiral's b is 0.306. The growth rates differ from curl to curl (0.149-0.297), and no one rule covers all of them.
- PARABLE stipple body: axis at 89.9 deg (vertical), with spread 83 px off the axis.

## T316 Proportions and symmetry (2026-10-15, STRUCTURE, small)
tests/T316/sym.py. Page width 2400, centre x 1200.
| pair | axis x | same-orientation overlap | mirrored overlap |
|---|---|---|---|
| crosses img 17 (y 640 / 1684) | 1199.5 | 0.186 | 0.357 |
| tree tops 25/26 | 1155.8 | 0.778 | 0.231 |
| trees 25/28 | 1178.8 | 0.754 | 0.079 |
| insect frames 41 | 1176.0 | 0.985 | 0.681 |
| insect frames 42 | 1192.2 | 0.891 | 0.597 |
| vines 57/58 and 58 L/R | 1204-1206 | 0.088 | 0.983 |
| small figures 25/26 | 1251.5 | 0.756 | 0.192 |
- Half A side frames (trees, insects) are the same drawing copied left and right. Half B vines are a true mirror image (0.983), about x 1204-1206.
- Height-to-width per drawing is in tests/T314/counts.txt. Frames are 2.4-4.5 high per unit of width. The vines are 3.75-3.95, and the insect frames 2.83 (41) and 3.56 (42).
- The five-dot figures are flips of one another (T311). The ratio pattern above holds exactly on 24, 40 and 73.

## T317 Picture placement in unframed s4 and s6 (2026-10-19, PARTIAL)
Ink boxes from image-key/crops; line y from atomic/lines.csv.
| page | picture | bbox x | bbox y | centre | text lines |
|---|---|---|---|---|---|
| 32 (s4 first) | lemniscate | 875-1425 | 1510-1698 | 1150, 1604 | title line y 730, block, then text from 1792 |
| 44 (s6 first) | cicada wing | 643-1786 | 516-857 | 1214, 686 | text from 974 (picture above all text) |
| 39 (s4 last) | cross over corpse | 627-1756 / 0-2399 | 2229-2631 / 3147-3598 | 1192, 2430 / 1200, 3372 | 6 lines y 730-1743 |
| 49 (s6 last) | blurred tree | 981-1341 | 2421-3114 | 1161, 2768 | 6 lines y 730-1672 |
- Last pages: same arrangement in both (6 lines from y 730, one picture below in the lower half, centred on x 1161-1200, upright). Picture top 486 px (39) and 749 px (49) below the last line. Copy of layout, no flip, no mirror (both centred, so a mirror about x 1200 would look the same).
- First pages: none of copy, top-bottom flip (3600-1604 = 1996 vs 686) or mirror; s4's picture sits mid-page under the title and block, s6's at the top over the text.
- img 39's last three lines step 188, 224, 224 px (others 188).

## T318 Runes on a lattice (2026-10-19, NULL)
tests/T318/lattice.py; atomic/runes.csv verified rune centres.
| group | rune advance median (quartiles) | distinct advances | line pitch median (quartiles) | offsets to nearest rune above: <=5 px / near half step |
|---|---|---|---|---|
| LP1 img 1-16 | 54 (39-59) | 78 | 189 (188-224) | 556 / 525 of 2,374 |
| half A 17-44 | 54 (39-59) | 68 | 188 (188-189) | 1,422 / 1,393 of 6,171 |
| half B 45-72 | 54 (39-59) | 73 | 188 (188-189) | 1,323 / 1,251 of 5,593 |
| end 73-74 | 54 (39-59) | 30 | 188 (188-189) | 28 / 20 of 140 |
- Runes are set with proportional widths; line-to-line offsets spread smoothly over 0-30 px with no peak at 0 (square grid) or at a half step (60 deg). Neither lattice, same on both halves, LP1 and end pages. Only fixed spacing: the 188 px line pitch.

## T319 Section edge pages as templates (2026-10-19, STRUCTURE small)
tests/T319/edges.py, out.txt (full table). Text lines = located rune lines (number blocks excluded); pictures = single drawings and dot figures (side frames listed as framed/unframed only; frames copy within a run by construction, T313/T316).
- Closing ornament on every edge page is the 13-dot b a b, except PARABLE (b a a a b); s3 and s8 first pages have none (run-in openings).
- First text line y: 730 on every marked section's first page (s2, s3, s4*, s7, s8, s10; *s4's runes start at 730 with the block below) and on s1. Plain s6, s9, s11 open at y 974 (one picture or title band higher); plain s5 opens at 1218 under the five dots. So the lower opening is plain-only (4 of 5 plain sections), both halves and the end.
- Last pages: the picture is centred on the page middle below the text on img 19 (1221), 24 (1162), 39 (1191), 49 (1161), 70 (1198), 73 (1239), 74 (1209); img 31's mayfly is off-centre (1429). img 43, 56, 72 end without a single picture below text.
- Matching pairs and their operation:
  | pair | kinds | halves | operation |
  |---|---|---|---|
  | s1 last img 19 ~ s8 last img 70 | P ~ M | A ~ B | same template: 9 lines from y 730, closing cicada below (tops 2647 / 2712, centres x 1221 / 1198); picture swapped side-view -> winged and scaled 1.66 wide x 1.75 high |
  | s4 last img 39 ~ s6 last img 49 | M ~ P | A ~ B | same template: 6 lines from y 730, upright centred picture below (cross / tree); copy, no flip (T317) |
  | s2 last img 24 -> s5 first img 40 | M -> P | A | five dots flipped top-bottom (y' = 3675 - y) |
  | s2 last img 24 -> s10 img 73 | M -> M | A -> end | five dots mirrored left-right + up 419 px |
  | s10 img 73 ~ s11 img 74 | M ~ P | end | same picture slot: centres (1239,2598) / (1209,2606); dots -> stippled insect |
  | s7 first img 50 -> s7 last img 56 | M | B | three-dot row scaled 0.47, shifted right (centre x 1214 -> 1508) |
  | s6 first img 44 ~ s9 first img 71 | P ~ P | A ~ B | same text opening: 11 lines from y 974, drop cap at 974 |
- Text-only coincidences (12 full lines from 730: img 17, 25, 43, 56; 11 lines from 730: img 20, 50, 57) are full-page defaults, not templates.
- Every last-page template pair crosses kinds and halves (s1 P/A with s8 M/B; s4 M/A with s6 P/B). The opening pair s6/s9 is plain with plain, across halves.

## T320 Is 244 px a vertical layout unit? (2026-10-19, STRUCTURE small)
atomic/lines.csv, all located lines img 1-74; consecutive line gaps that are not 188 px.
- 244 px = 188 + 56 is a real spacing step, used as a whole number of extra gaps between text lines:
  - 1 x 244 (243-245 px, 15 gaps): LP1 img 4, 10, 11, 12 (x2), 13 (list items and closing block); LP2 img 24 (before the red closing line), 53, 54 (x3), 55 (x2), 56 (list items 1-5 and the line before the s8 heading); img 74 (PARABLE, after its title sentence lines).
  - 432-433 px = 188 + 244: LP1 img 11, 12.
  - 487-488 px = 2 x 244: img 20 (before the s2 second red title, y 2159), img 23 (before the drop cap at 1782), img 50 (before the s7 second red title at 1971, three-dot row in the gap).
  - First text line: y 730 on 67 pages; 974 = 730 + 244 on img 44, 71, 74 (each with the red title's 13-dot in that line band, 931-1017); 1218 = 730 + 488 on img 40 (under the five dots).
- So: one 244 step separates list items, closing lines and a title from its text; two steps (488) open a red heading mid-page or push a plain section's first line down. Same use in LP1 and LP2, both halves (A: 20, 23, 24, 40, 44; B: 50, 53-56, 71) and the end page 74.
- 224/225 px gaps (45) are LP1 small-font pages 6-10, 14 only.
- Not a picture or drop-cap unit: picture box edges give (y-730)/244 = 7.86, 8.61, 6.14, -1.05, -0.88, 6.93, 8.12, 6.90, 5.92, 3.20 (tops of img 19, 24, 39, 40, 44, 49, 70, 73, 74, 32); no common grid. Drop caps span the first three lines (indent x 765-890 for lines 0-2), i.e. 3 x 188, not 244.

## T321 LP1 openings as template (2026-10-19, NULL for LP1)
atomic/lines.csv, runes.csv; ink rows in the text column (x 550-1850) above y 620.
- All 15 LP1 pages (img 1, 3-16) start their first text line at y 730, with or without a drop cap (drop caps at 730 on img 1, 3, 6, 14, 16; mid-page on 4 at 2104, 13 at 1552).
- Ink above the text column on img 1, 3, 4, 6-13 (y 100/168/175-619: the picture/frame art of those runs); none on 5, 14, 15, 16. The text does not move down under it on any page.
- No LP1 page starts at 974 or 1218. The lowered opening (974, 1218) is LP2-only plus the solved end page 74 (img 40, 44, 71, 74).

## T322 Text amount on the T319 layout pairs (2026-10-19, NULL)
Runes / words per located line (words split across lines counted on both).
| page | per line | total runes |
|---|---|---|
| 19 (s1 last) | 21/6 24/5 22/5 25/5 23/5 21/5 24/5 22/6 19/3 | 201 |
| 70 (s8 last) | 22/6 22/5 20/5 23/6 23/4 19/7 24/5 22/6 4/2 | 179 |
| 39 (s4 last) | 22/7 24/5 23/4 23/5 19/6 20/5 | 131 |
| 49 (s6 last) | 25/5 23/4 23/4 21/5 22/6 7/2 | 121 |
| 44 (s6 first) | 20/4 17/6 18/5 22/6 21/5 22/6 25/6 21/7 24/3 22/4 22/5 | 234 |
| 71 (s9 first) | 19/4 21/7 17/5 23/4 22/6 22/7 21/6 23/5 21/5 22/6 21/3 | 232 |
- Only the layout repeats (line count, start y, picture slot). Rune and word counts per line differ line by line; last lines differ (19 vs 4, 20 vs 7). Full lines hold 17-25 runes on every page.

## T324 The six T323 exceptions in detail (2026-10-19, STRUCTURE)
tests/T324/exc.py; crops; lines.csv; marks.csv.
| img | sec, kind, place | what stands where the rule expected something | operation found |
|---|---|---|---|
| 17 | s1 P, first | text from y 730 (12 lines, drop cap indent x 772), red title + 13-dot on line 730 (grid y 687-773); a small ornament above the text (ink y 620-657). Crosses: left x 57-546 y 1684-2959, right x 1853-2342 y 640-1915 | crosses = **180 deg rotation** of each other (overlap 0.987; copy 0.149, mirror 0.36, top-bottom flip 0.295), centre (1199, 1799) = page centre. Opening = img 71's opening shifted up 244 (71: 11 lines from 974, title 13-dot y 931-1017, nothing above 914) |
| 31 | s3 M, last | 7 lines to y 1860, red 13-dot 1817; mayfly x 1043-1815 y 2114-2569, centre x 1429 | off-centre by +229 px from page middle; no flip/copy of another closing picture found |
| 40 | s5 P, first | five dots (y 473-843) above the text (10 lines from 1218); insect frames only from 41 | five dots = img 24's flipped top-bottom; the dots replace the frame on the opening page |
| 43 | s5 P, last | 12 full lines from 730, closing 13-dot y 2759; insect frame only | no closing picture: page full |
| 56 | s7 M, last | 12 lines; s7 ends mid-page (L5 + three-dot row on its baseline), s8's 1-word red heading + drop cap on L6 after a single 244 step | three-dot row = img 50's at 0.47; s8 opens on s7's last page, so s7 has no picture-closing page |
| 71 | s9 P, first | 11 lines from 974; s8's vines continue | vines run through 57-72 unchanged (mirrored pair, T316) |
- Section positions: all six exceptions are in the odd sections s1, s3, s5, s7, s9; none in s2, s4, s6, s8, s10, s11. First pages: 17, 40, 71 (plain openings). Last pages: 31, 43, 56. Half A: 17, 31, 40, 43; half B: 56, 71.
- Pairs: 17 ~ 71 (first and last plain section of LP2 proper, both first pages): same opening shifted by 244 px, 12 vs 11 lines. 40 and 71 are the two plain openings where frame run and section start disagree (frame starts a page late / carries on). 43 and 56 are the two full 12-line last pages without a closing picture.
- R10 revised: half A frame pairs are copies (trees, insects) except the crosses, which are a 180 deg turn about the page centre, the same operation as five dots 40 -> 73. With this, img 17's crosses are no longer an exception.
- LP1 template: LP1 opens every page at 730 (T321), so img 17 follows LP1's habit, not LP2's lowered plain opening. LP1's picture run and cipher run agree except one break on img 16 flagged by an added cicada (T180 addendum): a run boundary off its section, the same kind of place as 40/71.
- Text counts (runes / words / in-word doublets / clause marks) are inside their sections' ranges: 17: 262/59/1/2 vs 266, 201 / 63, 38 / 1, 0 / 5, 2; 31: 137/31/0/4 (short last page) vs 255-273 / 51-65 / 0-3 / 2-6; 40: 213/46/1/1 vs 270, 273 / 64, 58 / 4, 2 / 3, 2; 43: 265/59/2/3; 56: 240/55/0/4 vs 214-271 / 47-61 / 0-3 / 2-5; 71: 232/50/0/1 vs 76/17/1/1. No commas, quotes or apostrophes on any exception page.

## T325 Curiosities against layout units (2026-10-19, NULL)
tests/T325/curio.py. Lag-5 hits from connected/results_lag5_words.json (93 words, matched by page + spelling); word-length lag 12 recomputed per half. Raw counts; "all" = all 815 words of 6+ runes.
| | lag-5 hit words | all 6+ words |
|---|---|---|
| n | 93 (A 55, B 38) | 815 (A 438, B 377) |
| split over a line break | 37 | 237 |
| split over a page break | 3 | 18 |
| first word on its line / last word on its line | 41 / 40 | 285 / 284 |
| on a section first or last page | 18 | 237 |
| on one of the six exception pages | 5 | 94 |
| on a line after a 244/488 gap | 0 | 15 |
| on a line after a 224 gap | 3 | 34 |
- The 8 bigram-echo words sit on img 26 (L10, L11), 43 (L1), 44 (L8), 53 (L1), 56 (L9), 68 (L10), 72 (L2): A 4, B 4; 2 on exception pages (43, 56), 4 on section edge pages (43, 44, 56, 72), 3 split over lines, 1 over a page.
- Word-length lag 12: autocorrelation 0.099 half A, 0.031 half B (12 words = 2.17 / 2.13 lines). Pairs whose 12-word span crosses a page: half A mean 0.200 (n 324) vs 0.072 other (n 1,173); half B 0.044 (n 312) vs 0.027. Spans touching an exception page: A 0.026 (n 230), B -0.063 (n 129). Starting at a line start: A 0.108 vs 0.097. Pages carrying the largest positive sums: A 19, 38, 25, 35, 36, 26; B 51, 46, 49, 50, 61, 62.
- Neither curiosity sits on a layout unit: lag-5 words avoid 244 gaps (0) and do not gather on exception or edge pages; the lag-12 excess is larger across page breaks on both halves but carried by ordinary pages, not by section edges or exceptions.

## T326 Where the short words are missing, and what could cause it (2026-10-20 night, NULL as a location; mechanism narrowed)
tests/T326/short.py + inline checks on atomic/chars.csv, marks.csv, words.csv. LP2 img 17-72, 2,896 words.
- Word sizes (1, 2, 3, 4, 5-7, 8+ runes): all 83 / 448 / 720 / 513 / 789 / 343.
- Same on both halves (2-rune: A 243 of 1,524 transcription words, B 222 of 1,404) and in every section (2-rune / words: s1 29/160, s2 35/259, s3 56/385, s4 78/441, s5 34/227, s6 52/329, s7 64/380, s8 106/680, s9 11/67); plain 126/783, marked 339/2,145.
- Same at every position in the sentence, both halves: words right after a clause mark or title A 14 of 85, B 16 of 78; right before a clause mark A 14/84, B 14/84; between word dots A 206/1,323, B 184/1,211.
- Neighbours: a 2-rune word is followed by 1, 2, 3, 4, 5, 6, 7, 8+ rune words 15, 61, 112, 68, 39, 38, 35, 52 times and preceded 13, 61, 115, 61, 39, 38, 32, 51: no side preference. No two 1-rune words stand next to each other (0 pairs; 83 one-rune words).
- Word-break layer checked in the images: of 355 LP2 word dots not linked to a transcription '-', 292 sit right next to a transcribed '-', 30 past a line end and 15 before a line start (the 12 past a line end whose line continues a word are the same spot on every page of a frame run: img 17-19 L4, 20-24 L2, 41-43 L3, plus 43 L8, i.e. frame art), 16 off the text lines. None sits between two runes of one word. So no word dot is missing from the transcription: the word breaks are as printed.
- Line ends: 452 LP2 lines end inside a word, 110 on a word dot. In LP1's solved text all 78 words split over a line break are single plaintext words (e.g. CNOWLEDGE, EXPERIENCE, PILGRIMAGE), and on the end pages too (THERE, HASHES, CIRCUMFERENCES): a line end is never a hidden word break.
- Skip rule: it only decides whether the key advances; it never adds or removes a rune or a word dot, so it cannot change word lengths.
- End point: the short-word deficit is spread evenly over halves, sections, kinds, sentence positions and line positions, with no hidden word breaks in the images. It belongs to the text as printed (written that way, or joined before the page layout), not to the layout, the word dots or the cipher. It cannot be pushed further without a reading.

## T327 The in-word lag-5 echo, every instance and what they share (2026-10-20 night, PARTIAL)
tests/T327/lag5.py (instances, pairs.json), models.py (operations). LP2 img 17-72.
- 104 in-word pairs of equal runes 5 apart, in 93 words. Half A 60, half B 44 (6+ rune words: A 438, B 377).
- By section (pairs / 6+ words): s1 7/56, s2 5/77, s3 18/107, s4 18/117, s5 8/68, s6 9/83, s7 13/102, s8 23/184, s9 3/21. Plain 27/228, marked 77/587. They follow the long words; no section or kind holds them.
- Position in the word (pairs / available slots): pos 0 36/815, 1 27/559, 2 18/343, 3 11/187, 4 7/109, 5 2/57, 6 3/25, 7 0/7.
- Values: 15 (ᛋ) 11, 24, 21, 13 7 each, 9 6; no value dominates. Word lengths 6-14 (7: 19, 8: 22, 10: 20).
- Stream position: mod 2, 3, 5 flat (mod 5: 21, 22, 23, 20, 18); gaps between successive pairs 1-617 runes, median 80.
- The 8 bigram-echo words: img 26 L10 and L11 (28 runes apart), 43 L1, 44 L8, 53 L1, 56 L9, 68 L10 (one word, two overlapping echoes), 72 L2. Six repeat their own first two runes at position 5. Around them the whole stream (across word gaps) has 2-7 lag-5 equalities per 86 runes (mean over LP2 3.18): 6 and 7 at img 26, 6 at 43, 7 at 68; 2 at 44 and 56.
- Lag profile, in-word equal pairs at lags 2-10: real 252, 181, 131, 104, 32, 30, 10, 5, 2. Across word gaps the same lags are even (lag 5: 375 of 10,846 slots; lag 6: 423 of 11,660). So the in-word profile has a surplus at 4-5 and a shortfall at 6 that the across-word stream does not have.
- Operations applied to English words in LP2's own length slots (mean of 40 runs, lags 2-10):
  - flat key + skip rule: 258.8, 167.7, 110.8, 69.7, 46.8, 25.4, 13.0, 6.0, 3.4
  - no key (plaintext itself): 241.0, 291.9, 186.9, 134.9, 80.6, 43.4, 26.2, 14.0, 5.4
  - one fixed 20-value sequence added at each word's start: 257.3, 161.9, 106.4, 70.2, 44.5, 25.6, 12.9, 7.8, 3.6
  - each rune plus the rune before it: 272.2, 158.1, 106.4, 74.3, 46.0, 28.7, 12.9, 8.8, 3.2
  None gives the real 104 at lag 5 together with 32 at lag 6.
- Shared by the instances: only being inside long words. No page, line position, section, kind, value or stream offset holds them. The in-word-only surplus at lag 5 with a shortfall at lag 6 is the open fact; no tested operation makes it.

## T328 The lag 5/6 in-word pattern by word length, start position and half (2026-10-20 night, PARTIAL)
tests/T327/bylen.py. Real LP2 vs flat key + skip rule on English words in LP2's slots (mean of 60 runs). Cells: real / simulated.
| word length | half A lag 4 | lag 5 | lag 6 | half B lag 4 | lag 5 | lag 6 |
|---|---|---|---|---|---|---|
| 5 | 4/4.8 | - | - | 10/5.6 | - | - |
| 6 | 13/9.9 | 7/5.0 | - | 8/8.2 | 2/3.9 | - |
| 7 | 12/12.4 | 14/8.5 | 2/4.3 | 13/10.1 | 5/7.0 | 6/3.2 |
| 8 | 14/10.4 | 10/8.1 | 3/5.2 | 11/10.5 | 12/8.0 | 3/5.8 |
| 9 | 4/7.2 | 9/5.1 | 2/4.2 | 11/6.5 | 6/5.6 | 6/4.0 |
| 10 | 7/5.6 | 7/4.6 | 3/3.9 | 6/4.9 | 13/4.0 | 1/3.3 |
| 11+ | 8/8.6 | 13/7.0 | 4/6.2 | 10/6.4 | 6/5.8 | 2/4.6 |
- Totals: lag 5 A 60 / 38.3, B 44 / 34.3; lag 6 A 14 / 23.9, B 18 / 20.9. Most of the pattern is in half A.
- Lag 5 by start position in the word: A pos 0 24 / 14.6, pos 1 17 / 10.9, pos 2 8 / 6.0; B pos 0 12 / 12.6, pos 1 10 / 9.6, pos 2 10 / 5.6, pos 3 6 / 3.2, pos 4 5 / 1.9. In half A the repeats start at the word's first two runes; in half B they start later in the word.
- Lag 6 shortfall: A pos 0 6 / 10.5, pos 1 3 / 6.1; B pos 0 10 / 9.0.
- So the two halves do not show the same thing: half A has the surplus at the word start and the lag-6 shortfall; half B has a smaller surplus deeper in the word (lengths 8 and 10) and no clear shortfall. Half A also holds the word-length lag-12 curiosity (T325).
- By section (word-start lag-5 pairs / start slots; later pairs / later slots): s1 4/94, 3/41; s2 4/122, 1/61; s3 14/179, 4/112; s4 12/197, 6/98; s5 4/117, 4/51; s6 7/143, 2/84; s7 5/173, 8/91; s8 11/315, 12/171; s9 2/34, 1/22. The word-start surplus sits in s3 and s4 (marked, half A).
- Word-length lag-12 mean product by section: s1 0.110, s2 0.137, s3 0.087, s4 0.158, s5 -0.039, s6 0.132, s7 0.002, s8 0.027, s9 -0.128. "Half A only" is really s1-s4 plus s6; s5 (plain, half A) goes with half B.
- Equal-rune pairs inside words vs across a word gap (pairs counted where both runes are in one word, or straddle exactly one gap): doublets A 36/5,253 in-word, 9/1,508 across; B 27/4,807 in-word, 14/1,387 across. Lag 2: in-word 252/7,247, across 189/5,707. Lag 3: in-word 181/4,882, across 258/8,071. Doublets are rarer inside words than across gaps in both halves (skip rule acts on the stream; in-word English doublets are removed while gap doublets come from chance). Lag 2 is denser in-word; lag 3 is denser across gaps. The in-word lag profile is a property of the hidden words, not of the cipher stream.

## T330 Odd vs even sections in the text (2026-10-20 00:30)
All six layout exceptions are in odd sections. In the text the odd sections (s1, s3, s5, s7, s9) and even sections (s2, s4, s6, s8) match: runes per word 4.52 vs 4.44; words per clause 18.0 vs 16.7; 2-rune words 190/1,209 vs 258/1,687; doublets 27/4,258 vs 36/5,802; in-word lag-5 pairs 49/914 vs 55/1,191. Per section: s1 729 runes/158 words/9 clauses, s2 1145/255/17, s3 1729/383/26, s4 1903/437/20, s5 1021/224/9, s6 1433/326/23, s7 1680/378/21, s8 3008/669/41, s9 308/66/2. The odd/even split is a layout property only. Script tests/T330/oddeven.py.

## T331 The s3/s4 word-start lag-5 pairs; equal first and last rune (2026-10-20 00:30)
The 15 word-start lag-5 pairs in img 25-38 sit mid-line and mid-clause (0 at a line start, 0 at a clause start). Five are 6-rune words whose first and last runes match. Book-wide, words with equal first and last rune: 92 of 2,365 words of 3+ runes; by length 3: 32/720, 4: 20/513, 5: 14/317, 6: 9/256, 7: 8/216, 8: 8/156, 9+: 1/187; by section s1 2/125, s2 8/215, s3 8/316, s4 17/345, s5 7/186, s6 14/263, s7 13/307, s8 20/555, s9 3/53. No 5+-rune cipher word occurs twice in LP2. Nothing places the s3/s4 surplus. Script tests/T330/s34.py.

## T332 Copies and mirrors in the word-length sequence (2026-10-20 00:31)
Longest stretch of the 2,896 word lengths repeated elsewhere: 7 words (img 22 and img 47: 7 6 3 6 4 3 3). Longest mirrored stretch: 11 words, a palindrome on img 43 (2 3 4 7 3 6 3 7 4 3 2, centre word 1445). 20 shuffles of LP2's own word lengths give copy runs 7-10 and mirror runs 8-13. Both LP2 runs sit inside that spread. Script tests/T332/wlops.py.

## T333 Clause word counts per section (2026-10-20 00:31)
Raw clause sequences are in tests/T332/clauses.py output. Longest clause per section: s1 36, s2 40, s3 58, s4 129, s5 69, s6 70, s7 64, s8 47, s9 64. Clauses after a red title: 33, 19, 40, 24, 21, 52, 69, 31, 21, 31, 10, 64 words (sum 415 over 12) against 2,896 words in 168 clauses book-wide. Paragraph 26 (img 66) is the numbered list and holds no runes, which is why the rune paragraphs jump from 25 to 27. Nothing beyond the known title-then-long-sentence rule.

## T334 Lines per page and line edges (2026-10-20 00:31)
Lines per page img 17-72: 12 12 9 11 12 12 10 10 12 12 12 12 12 12 7 8 12 12 12 12 12 12 6 10 12 12 12 11 | 12 12 12 12 6 11 12 12 11 11 11 12 11 12 12 12 12 12 12 12 12 3 0 4 12 9 11 4. Half A page k equals half B page k on 10 pages, half B reversed on 13; both come from the run of 12s. Runes per line peak at 22-23 (range 3-26). Text is left-aligned at x 600 (556 lines) and ragged right (last rune x 1640-1760). Script tests/T332/pagelines.py.

## T335 Word dots as pixels (2026-10-20 00:31)
2,769 LP2 word dots: boxes 8-11 px wide and high, none more than twice or under half the median area; 2,727 sit exactly on the line centre. The 24 off-centre items are at x 188-379 and 2015-2200, inside the copied frames of img 17-25 and 41-43, so they belong to drawings, not text. Word dots carry no size or height information (agrees with M-G5/M-G6 for runes). Script tests/T335/dots.py.

## T336 Words cut at line ends (2026-10-20 00:36)
420 of 2,896 LP2 words run over a line end (A 209, B 211; s1 24, s2 36, s3 49, s4 58, s5 36, s6 42, s7 60, s8 104, s9 11), 32 of them over a page turn. The cut falls anywhere: after 1 rune 111 times, 2: 105, 3: 61, 4: 53, 5: 37, 6: 24, 7+: 29; even 2-rune words are cut (18). With left-aligned lines ending at x 1640-1760 (T334), the lines are filled rune by rune to a fixed width with no word-break rule. Line ends carry no word structure in LP2. Script tests/T336/splits.py.

## T337 Where the word-length lag-12 pattern switches off (2026-10-20 04:12)
Centred cumulative sum of z(i)*z(i+12) over the 2,896 word lengths peaks at word 1,887 (img 51, rune 8,392); lag 24 peaks at word 1,873 (img 51). s7 starts at word 1,783 (img 50). 300-word windows: positive from img 17 to img 47 (0.036-0.212), then -0.024 at img 50, -0.066 at img 52, 0.018, 0.083, 0.071, -0.009, -0.074 to img 66. Before the rune midpoint 0.1015 (1,446 words), after 0.0375 (1,438 words). So the lag-12 pattern runs through s1-s6 and stops early in s7, which matches the drawing groups (s1-s5, s6 between, s7-s9; Everything connected thread) better than the img 44 half split. s5's negative section value (T328) is a local dip inside the run. A change point always lands somewhere; the observation is only that it lands at the group switch. Script tests/T337/switch.py.

## T338 A word-length palindrome at the book's middle (2026-10-20 04:12)
The longest palindrome in LP2's word lengths is 11 words (2 3 4 7 3 6 3 7 4 3 2, words 1,440-1,450, img 43 lines 8-10, 44 runes). Its rune centre is 6,475.5; the book's middle is 6,477.5 (12,956 runes), so it sits 2 runes from the exact middle (2.5 words from the word middle 1,447.5). It starts on the first word of a clause (clause 167, paragraph 20). Its core 4 7 3 6 3 7 4 appears once more, as a 7-word palindrome on img 58 (words 2,265-2,271). Mirror scores around word 1,445 stay positive to about 50 words each side (k 1-5: 0.636, 6-10: 0.849, 11-25: 0.425, 26-50: 0.479, 51-100: 0.139, beyond: about 0). But the strength is ordinary: LP2's best mirror score over all centres is matched or beaten by 46/200 own-shuffles at K=50, 168/200 at K=100, 127/200 at K=200; the next palindromes are 9 words (img 37) and 8 words (img 21). So the size and reach are what shuffled word lengths give; only the place (2 runes from the middle, on img 43, a layout exception and the middle page) is notable, and that is one observation, not a pattern. Scripts tests/T337/middle.py, mirror.py.

## T339 Text measures by drawing group (2026-10-20 04:14)
G1 (s1-s5, 1,457 words), s6 (326), G2 (s7-s9, 1,113): mean word length 4.48 / 4.40 / 4.49; 2-rune 223 / 51 / 174; 9+ runes 92 / 23 / 72; in-word lag-5 56/1,072, 9/227, 39/806; word-start lag-5 22/425, 2/83, 12/307; doublets 32/5,070, 8/1,107, 23/3,883. Change points of word length and of the 9+ flag at word 650 (img 29), of the 2-rune flag at word 890 (img 33), none at a group switch. Only step 12 follows the groups. Script tests/T339/groups.py.

## T340 Word-length lag profile 1-40 per group (2026-10-20 04:14)
s1-s6 (1,783 words): lag 12 is the only peak, 0.103; next 19: 0.037, 2: 0.033; lags 24 = 0.021, 36 = -0.032, 11 = -0.043, 13 = -0.018. 0 of 200 own-shuffles reach 0.103 at any lag 1-40 (median of their maxima 0.052). s7-s9 (1,113 words): top lag 36 at 0.055, lag 12 at 0.011; 153 of 200 shuffles beat its top. So step 12 is real in s1-s6, single (no 24/36 echo, so not a repeating 12-word frame), and absent in s7-s9. Script tests/T339/lagprof.py.

## T341 Step 12 reconciled by section, and the change point under section-order shuffles (2026-10-20 04:14)
Mean z(i)z(i+12), pairs inside the section / pairs starting in it: s1 -0.028/+0.110 (146/158 pairs), s2 +0.114/+0.137, s3 +0.085/+0.087, s4 +0.161/+0.158, s5 -0.035/-0.039, s6 +0.121/+0.132, s7 +0.003/+0.002, s8 +0.035/+0.027, s9 -0.128/-0.128 (54 pairs). Settled: s2, s3, s4 and s6 carry it, s5 does not, s7-s9 do not; s1 depends on its 12 pairs crossing into s2. T328's per-section statement stands. T337's "runs s1 through s6" was the smoothed cumulative view, which passes over s5's dip; it is withdrawn as a group statement. Change point under all 362,879 other section orders: within 104 words of some section start in 317,297, within 104 words of s7's start in 153,114. So a stop near a section start is the normal case and the img 51 stop is no extra evidence. Boundary matched: the end of s6 / opening of s7, which is the far edge of the Everything connected switch (s1-5 | s6 | s7-9), not the img 44 half and not the rune midpoint (img 43). Script tests/T339/reconcile.py.

## T342 What drives step 12 in s1-s6 (2026-10-20 04:15)
Same-length-class pairs 12 words apart (s1-s6, 1,783 words), with lags 11 and 13 beside them and the count expected from the class sizes: 8+ runes 36 (lag 11: 10, lag 13: 21; expected 23.2); 5-7 runes 147 (134, 134; 133.8); 3-4 runes 327 (312, 332; 318.4); 1-2 runes 72 (68, 63; 61.8). The step is carried by long words recurring 12 words apart. It is a word step, not a rune step: 12 words span 33-85 runes (median 52), and fixed rune steps 48-60 give mean products 0.075 or less. Chains of 3+ long words at step 12: words 145-157-169 (img 19-20, across the s1/s2 boundary), 406-418-430-442 (img 24-25, a chain of 4 across the s2/s3 boundary), 1142-1154-1166 and 1157-1169-1181 (img 37-38, interleaved), 1393-1405-1417 (img 42-43, before the book's middle). Script tests/T342/mech.py.

## T343 A 12-word grid column? (2026-10-20 04:16)
Long words (8+ runes) by word index mod 12, s1-s6: 22 22 12 15 14 18 20 15 15 15 24 12 (max 24; 459 of 1,000 random placements of 204 words reach it). Per section the fullest column moves (s1 col 0, s2 1, s3 0, s4 10, s5 1, s6 6). So step 12 is local chains (T342), not a fixed 12-word grid. Side check, s7-s9 at moduli 2-30: mod 29 column 26 holds 14 of 139 long words (0 of 300 random placements reach 14). But the pair count at lag 29 is 19 against about 16.9 expected, so the column is a scatter of steps 29, 58, 87 and more. One extreme among 29 moduli tried; logged as chance. Script tests/T342/grid.py.

## T344 Long-word pairs at lags 1-60 (2026-10-20 04:16)
Pairs of 8+ rune words k apart. s1-s6 (204 long words, about 23.0 expected per lag): lag 12 36, lag 4 35, lags 1 and 2 29. 63 of 500 own-shuffles reach 36 at some lag. s7-s9 (139 long words, about 16.9 expected): top lag 23 27, then 35, 58 and 60 at 24, lag 12 23, lag 29 19. 130 of 500 shuffles reach 27. So long words alone do not make step 12 extreme. The full word-length product does (T340: 0 of 200), so step 12 comes from long and short words together. Script tests/T342/lag29.py.

## T345 Step 12 around the red titles (2026-10-20 04:19)
50 red title words. s1-s6 lag-12 profile with titles (lags 9-15): -0.023, 0.015, -0.043, 0.103, -0.018, -0.037, 0.016; with titles dropped: -0.008, 0.010, -0.027, 0.078, -0.009, -0.037, 0.017. s7-s9 lag 12: 0.011 with titles, -0.001 without. s1-s6 pairs 12 apart split three ways: one end on a title word, 56 pairs, mean 0.317 (sum 17.7); pair strictly spans a title, 57 pairs, mean 0.442 (sum 25.2); no title between, 1,658 pairs, mean 0.084 (sum 139.0). With titles dropped, the 84 pairs spanning a former title average -0.053. So step 12 is strongest across the title breaks, and only when the title words are counted. The titles sit inside the same word count as the text around them. Away from titles the step is weaker but still positive. Script tests/T345/titles.py.

## T346 Grey ink in RGB, all LP2 pages (2026-10-20 04:19)
From the extracted originals. Grey = brightness 120-230, colour spread under 25, no dark pixel within 4 px, blobs of 200+ px. Pages with grey: img 31 (2,063 px, 5 blobs, tone 192), 39 (214,056 px, corpse band y 3140-3598, tone 192), 41, 42, 43 (about 84,500 px each, frames, tone 200), 49 (329,062 px, one blob x 732-1658 y 2155-3148, tone 187, the blurred tree), 72 (153,357 px, 3 blobs x 697-1702 y 1466-2449, tone 204, the outline tree). img 26-30 have one ~410 px grey blob each (copied frame piece). Every other page from img 17 to 74 has none. Control: the same box on img 71 holds only black and white. Confirmed: img 72 (s9) and img 49 (s6) carry grey, both half B. R14 is revised to "grey in s3, s4, s5, s6, s9; never in s1, s2, s7, s8". img 43 is added to its page list. Operations catalogue row 25 is updated, and grey tone is removed from the "half A only" list. Scripts tests/T346/grey.py, greypages.py.
- T345 null and breakdown: 2,000 random placements of the same title-sized blocks (2, 3, 1, 4, 7, 5, 4, 3 words) in s1-s6 give a spanning-pair mean with median 0.108 and 95th percentile 0.349; 26 reach 0.442. Per title, the sum of spanning products is s2 opening (img 20, words 158-160) 15.3 over 9 pairs, s3 opening (img 24, words 408-414) 6.0 over 5, and 0.0-1.3 at the other six (img 20 second title, 23, 32, 40, 44). So the cross-title effect is the two long-word chains of T342 at the s2 and s3 openings, not a rule for every title. Downgraded to PARTIAL.

## T347 Grey sits on section last pages (2026-10-20 04:21)
From T346: grey blobs of 2,000+ px are on img 31, 39, 41-43, 49, 72. The last pages of s3, s4, s5, s6 and s9 are img 31, 39, 43, 49 and 72, so each of those five sections has grey on its last page; s5's frames carry it on all three framed pages (41-43). The other four section ends have none: img 19 (s1, black cicada), 24 (s2, five dots), 56 (s7, scaled three-dot row) and 70 (s8, cicada with colour). Grey is never on an opening page. Grey section ends: 2 marked (s3, s4) and 3 plain (s5, s6, s9); non-grey ends: 1 plain (s1) and 3 marked (s2, s7, s8). Also logged in the operations catalogue: rows 27 (tree 49 -> 72, copy plus scale 1.064, no flip, half B) and 28 (cicada 70 -> 72, copy). "Translated copies in half A only" now holds only for copies within a page. Observation; no test.

## T348 Do step-12 pairs line up on the page? (2026-10-20 04:21)
Same-page word pairs (s1-s6) with first-rune x within 60 px: lag 11 178 of 1,420, lag 12 154 of 1,387, lag 13 119 of 1,354. Long-long pairs (8+ runes both) within 60 px: lag 12 4 of 22 (median |dx| 325 px), lag 11 1 of 8, lag 13 3 of 14. Lag 12 spans 2 lines (828) or 3 lines (512). The step does not form a visual column on the page. Script tests/T342/xpos.py.

## T349 Exact scale between the two grey trees (2026-10-20 04:22)
Grey extents: img 72 outline tree 984 h x 1,006 w px; img 49 blurred tree 1,005 h x 944 w. Ratios 49/72: height 1.021, width 0.938. A single scale fitted by correlation of blurred grey masks (0.88-1.00) rises slowly to a broad top at 0.99 (0.638), with 0.94 at 0.605. Blur widens both axes alike, so it cannot make img 49 narrower and taller. The copy is either stretched unevenly (height +2 %, width -6 %) or re-drawn. The survey's 0.94 is the width ratio only, so no exact link to the 0.47 scaling of the three-dot row (op 4) is supported. Catalogue row 27's parameter reads as "width 0.938, height 1.021". Script tests/T349/treescale.py.

## T350 Section last pages as one chain of operations (2026-10-20 04:23)
Assembled from measured results only (T319 edge pairs, survey N2 and the cicada copy, T346-T347, catalogue ops 1-4):
- img 19 (s1 end) ~ img 70 (s8 end): same layout (9 lines, closing cicada, T319).
- img 39 (s4 end) ~ img 49 (s6 end): same layout (6 lines, centred picture, T319).
- img 70 -> img 72: the cicada is copied (op 28). img 49 -> img 72: the grey tree is copied (op 27).
So img 72, the last page of s9 and of LP2's cipher pages, carries one drawing from each edge-pair page: the cicada from 70 and the tree from 49. Through the layout twins it reaches back to img 19 and img 39.
The other section ends: img 24 (s2) five dots -> 40 (flip) and -> 73 (mirror); img 56 (s7) three-dot row <- 50 (x0.47); img 31 (s3) and img 43 (s5) link only inside their own section (frames).
Every section end except s3's and s5's takes part in a cross-section operation. Grey section ends (31, 39, 43, 49, 72) and the edge pairs overlap on 39, 49 and 72. Observation; no test.

## T351 Hotspot overlay of tonight's special pages (2026-10-20 04:27)
Sets over img 17-72:
- exceptions: 17, 31, 40, 43, 56, 71
- grey: 31, 39, 43, 49, 72
- edge pairs: 19, 70, 39, 49
- lag-5 bigram cases: 26, 43, 44, 53, 56, 68, 72
- middle rune: 43
- composite: 72
- commas: 22, 28, 37, 55, 63
- number blocks: 32, 53-55, 66-68

Openings 17, 20, 25, 32, 40, 44, 50, 57, 71 and last pages 19, 24, 31, 39, 43, 49, 56, 70, 72 serve as the page roles.

Pages in 3+ sets: img 43 in 4 (exceptions, grey, lag-5, middle; a last page) and img 72 in 3 (grey, lag-5, composite; a last page). Pages in 2 sets: 31, 39, 49, 53, 55, 56, 68. Memberships: half A 17, half B 19. By role: openings 5, last pages 17 (on 9 pages), inner pages 14 (on 38 pages).

Forced overlaps:
- grey & edge pairs (39, 49): both sets are last pages, and grey sits on last pages by T347.
- grey & composite (72): the composite is defined by the grey tree.
- exceptions & grey (31, 43): 3 of the 6 exceptions are last pages by definition (no closing picture or an off-centre one).

5,000 page-label shuffles per set:
- Free shuffle: 481 reach a page in 4 sets.
  - Overlap counts reached: exceptions & grey 396, grey & edge pairs 196, lag-5 & numbers 1,061, commas & numbers 2,509; the rest 427-778.
- Shuffle with each page's role kept (opening / last / inner): 2,620 reach a page in 4 sets.
  - Every overlap is reached by 1,663-4,174 shuffles, except lag-5 & numbers (53, 68), reached by 474.

So img 43 and 72 stand out only because nine last pages carry most of the special features. Once roles are kept, no overlap survives. The weakest-explained pair, lag-5 cases on number pages 53 and 68, is reached by 474 of 5,000 role-kept shuffles, which counts as ordinary, so it gets no follow-up. Script tests/T351/hotspots.py.

## T352 Why s4 and s6 have no frames: what they share, and LP1 as template (2026-10-20 04:30)
Sources: SECTION_TABLE_2026-10-20.md, T317, T319, T346, transform graph N2/N3. LP1 side-margin ink was measured on the iddqd images (outer 20 % of the width; bottom 15 % band).

s4 and s6 share:
- no frames;
- the only drawing-free pages (33-38, 45-48);
- one picture on the first page and one on the last;
- the same last-page layout (6 lines, a centred upright picture, R12);
- grey ink on the last page (39 corpse band, 49 tree);
- about 238-239 runes per page;
- step 12 inside the section (+0.161, +0.121);
- a closing picture that is a transform of a picture elsewhere (39 = LP1 img 14-16 lying man, mirrored; 49's tree is redrawn on img 72).

They differ in:
- kind: s4 is marked, s6 plain;
- group: G1 vs hinge;
- first line: y 730 vs 974;
- s4 has the 4x4 block, a comma and 5 quote ticks; s6 has none;
- median sentence: 16 vs 10 words;
- length: 8 vs 6 pages;
- opening picture: s4's loop sits between the heading and the text; s6's wing sits above the title.

LP1 side-margin ink by page:
- side frames on img 1, 3, 4, 10-13;
- none on 0 (cover), 2 (Chapter 1 title), 5, 6-9 and 14-16.
- KOAN (6-9) is enclosed by a tablet drawing (bottom band 80k px), so it is framed in another way.
- The only frameless text pages in LP1 are img 5 (SOME WISDOM, cicada, 1033 square) and 14-16 (KOAN 2 and INSTRUCTION over the lying man, 3301 square on 16).

So in LP1 both magic squares stand on frameless pages, and the lying man runs along the bottom of the frameless pages 14-16. LP2's s4 repeats that set: frameless, a square number block (img 32, the 4x4) and the lying man as its closing picture (img 39, LP1's figure mirrored, N3). LP1's numbered list (img 10-11) and LP2's list (53-55) and base-60 block (66-68) sit on framed pages. Square blocks on frameless pages: 3 of 3 across both books. Lists and data on framed pages: 3 of 3. Exception: the hex block on AN END, where no end page has a frame.

s6 has no numbers. It takes s4's frameless layout (same last-page template, R12) and closes on the tree that s9 redraws.

Reading, inferred: s4 is unframed because it copies LP1's frameless square-and-lying-man pages, and s6 is unframed because it copies s4's layout. One instance per book, so this is not a test.

## T353 Exact deviations of img 17, 31 and 56 (2026-10-20 04:30)
Line y from atomic/lines.csv. Closing-picture centroids from the originals (ink < 200).
- img 17 (s1 opening; R3: plain sections start lower): the first line is at y 730 where a plain opening under a title band starts at 974. That is one 244 step higher. It equals img 71's opening moved up 244 (T324). LP1 starts every page at 730 (T321).
- img 31 (s3 last page; R11: closing picture centred): the mayfly's ink centroid is x 1427 (box 1041-1817). Other closing pictures: img 19 1221, 39 1209, 49 1191, 70 1201. The offset is +206 to +236 px, sideways, not a 244 step (8-38 px short of it), and the drawing is not flipped.
- img 56 (s7 last page; R11): it has no closing picture because s8 opens on its line 6. The gap before s8's opening is 243 px, one 244 step. That is the same as the other mid-page section opening (img 24 line 9, 244 px). Mid-page second titles inside a section take two steps (img 20 l6 487, img 23 l4 487, img 50 l5 488). So the spacing on 56 follows the opening rule. Its only deviation is two sections on one page.
- Shared operation: none across all three. 17 is a vertical shift of one 244 step; 31 is a sideways move of about 230 px; 56 is a merge of two sections on one page. Half A has 17 and 31, half B has 56.
- New rule detail for R4: a section that opens mid-page gets one 244 step (24 l9, 56 l6); a second title inside a section gets two (20, 23, 50). The R4 row is updated.

## T354 Is the in-word lag-5 echo tied to the real word boundaries? (2026-10-29 17:07)
Method: keep LP2's cipher stream fixed, move every word boundary by d runes (d = -40..-1, 1..40; same word lengths), recount equal pairs at lag k inside the (shifted) words. Script tests/T354/shift.py.

Measured:
- All: lag 5 real 104, shifted median 78 (range 59-99), 0 of 80 shifts reach 104. Lag 6 real 32, shifted median 42 (26-54), 1 of 80 as low. Lags 2, 3, 4, 7, 8: real 252/181/131/30/10 vs medians 243/164/115/24/12, reached by 18/6/6/15/66 shifts.
- Half A: lag 5 60 vs median 42 (29-57), 0/80 reach; lag 6 14 vs 21, 6/80 as low.
- Half B: lag 5 44 vs median 35 (24-54), 8/80 reach; lag 6 18 vs 21, 17/80 as low.
- By start position in the word (0, 1, 2, 3+): real 36/27/18/23, shifted medians 30/21/13/14. The surplus is spread over all positions.
- Spans holding a cipher doublet: real 3 pairs, shifted median 2. The echo does not come from doublets.
- Rune value: the largest single value is 15 (ᛋ) with 11 pairs, shifted median 3. Some shift also reaches 11 for that value, and the largest single value across shifts has median 7 (maximum 11). So no one rune drives it. Examples: img 68 ᛋᛞᛝᚷᛚᛋᛞᛝ (3-rune echo), img 72 ᛖᛋᛇᚦᚦᛖᛋ.

Inference, kept apart from the measurements:
- The surplus at lag 5 and the shortfall at lag 6 belong to the actual word positions. The same stream cut into same-length windows elsewhere does not show them (clear in half A, weaker in half B).
- A key that ignores word boundaries cannot produce a word-bound pattern. So either something in the enciphering knows where words are, or the plaintext's in-word structure leaks through a key that repeats at lag 5 inside words.
- The word-key families already tested do not produce it: T171 (per-word algebraic keys), T222 (restart per word), T37 (per-word period 5), T41 (position-locked word keys) and T327's four operations.
- So the cause is word-bound but still unidentified. Caveat: lag 5 was first picked out of lags 2-12 (T36-math), and the shift test looks at 7 lags.
- Searching further word-bound key forms would be key search, so this lane stops here.

## T355 LP1 control for T354: boundary shift per LP1 method (2026-10-29 17:12)
Same test as T354 on the solved pages: real words vs 80 shifts of every boundary (±1..40). Equal pairs inside words, raw counts as real / slots, the shifted median, and how many shifts reach the real count. Ciphertext as printed = runes.csv value; plaintext = plain_value. Script tests/T355/lp1shift.py.

Ciphertext:
- Atbash and Atbash+3 (WARNING, KOAN; 962 runes, 253 words): lag 5 8/105, median 6, 21 of 80 reach; lag 6 7/57, median 4, 10 of 80 reach; lag 2 16/470, median 24, 2 of 80 as low.
- Vigenère (WELCOME with DIVINITY, KOAN 2 with CIRCUMFERENCE; 834 runes, 211 words): lag 5 5/119, median 5, 51 of 80 reach; lag 6 1/72, median 2; lag 2 14/424, median 15.
- Unenciphered (SOME WISDOM, LOSS, INSTRUCTION, PARABLE; 1,096 runes, 250 words): lag 5 10/178, median 9, 32 of 80 reach; lag 6 4/105, median 5; lag 2 33/596, median 38, 6 of 80 as low.
- Totient (AN END; 85 runes, 25 words): lag 5 0/4; nothing measurable.

Plaintext of the Vigenère sections: lag 5 13/119, median 7, 4 of 80 reach; lag 2 9/424, median 15, 2 of 80 as low.

Measured:
- No LP1 method leaves a word-bound lag-5 surplus or lag-6 shortfall in its ciphertext.
- Atbash keeps the plaintext's in-word equalities exactly (its counts match the plaintext's). Vigenère removes them: the plaintext's lag-5 surplus, 13 against a median of 7, falls to 5 against 5 in the ciphertext.
- The samples are small: 105-178 lag-5 slots per method, against 2,105 in LP2.

Inference:
- Only a method that keeps letter equalities inside a word (single-alphabet, like Atbash) passes word-bound in-word structure from plaintext to ciphertext.
- LP2's ciphertext keeps such structure at lag 5 and lag 6 while its stream as a whole looks keyed. So LP2's cipher has a component that behaves like a single alphabet over 5-6 rune spans inside words.
- That component is none of the per-word key forms tested before (T171, T222, T37, T41).
- Unlike the plaintext, LP2 shows no lag-2 drop (252 vs 243).
- No key search follows; the lane stops here.

## T356 Where the escaped doublets sit (2026-11-10 01:43)
Data: all 86 equal neighbour pairs in LP2's cipher stream (12,955 neighbour slots), listed in tests/T356/doublets.json. Script tests/T356/doublets.py. Earlier related records: M-A3 (filter rate in words 0.18 and across dividers 0.24), M-A4 (start/middle/end flat), T166/T207 (line breaks), T232 (sections), T328 (in-word vs across gaps).

Measured, by place (doublets / slots; share if doublets were avoided equally everywhere; half A, half B):
- inside a word, same line: 60 / 9,640 (64.0); A 36/5,044, B 24/4,596
- inside a word over a line break: 3 / 388 (2.6); A 0/193, B 3/195
- across a word dot: 21 / 2,589 (17.2); A 9/1,340, B 12/1,249
- across a sentence mark: 1 / 133 (0.9); A 0, B 1
- across a line break between words: 1 / 151 (1.0); A 0, B 1
- across a page break: 0 / 54 (0.4)

Other measurements:
- By section: s1 4, s2 6, s3 9, s4 10, s5 11, s6 13, s7 12, s8 18, s9 3.
- In-word doublets by pair position (0 = runes 1-2 of the word): 12, 21, 7, 8, 6, 5, then 1, 2, 1. By word length: 3-rune words 10, 4: 12, 5: 6, 6: 8, 7: 7, 8: 10, 9+: 10; one 2-rune word.
- Boundary-shift control (as T354, 80 shifts): in-word doublets real 63, shifted median 67 (58-75), 18 of 80 as low. Half A 36 vs 35 (62 of 80 as low); half B 27 vs 32 (4 of 80 as low).
- Overlap with the 93 lag-5 echo words (823 runes): 4 doublets touch them (img 44 word dot ᛚ, img 56 word dot ᚹ, img 60 in-word over a line break ᛠ, img 72 in-word ᚦ). Even spread over runes would give 5.5.

Inference:
- The escaped doublets follow the slots almost exactly: inside words 63 vs 66.6, word dots 21 vs 17.2, other breaks 2 vs 2.3.
- The skip rule leaks about evenly everywhere; it does not know where words are. The boundary shift agrees: the real words hold no more or fewer doublets than shifted windows. Half B's 27 vs 32 (4 of 80) is the only lean, and it is mild.
- The escapes do not gather in the lag-5 echo words (4 vs 5.5).
- So the two unexplained choices are not linked through word position: the echo is word-bound (T354) and the doublet leaks are not.
- Small note: within words, the second pair position holds 21 escapes against 12 at the first, though it has fewer slots (2,365 vs 2,813 words long enough). Logged only.

## T357 Doublet leak condition sweep (2026-11-10 14:09)
Already settled in the registry: no counting rule (T150: gaps fit a coin, 184 rules excluded); no block boundary (T95); no information in values or gaps (T29); no page or section rate change (T232); no key or plaintext class (T94, M-A4).

New here: residues in 5 frames, line and page position, and primes. The 86 leaks (T356 list) are set against all 12,955 neighbour slots. Null: 200 to 2,000 of LP2's own shuffles of the 86 positions over those slots. Script tests/T357/leaks.py.

Measured:
- Best residue condition over 5 frames (book, sentence, section, line, page) x mod 2-40, 195 tests: page index mod 30, score 3.84. Shuffles: median best 3.36, maximum 7.6, and 63 of 200 reach 3.84.
- Mod 5, leaks against the even share: book 21 16 11 20 18 (17.2 each); sentence 17 17 25 15 12; section 18 19 13 20 16; line 23 14 15 18 16 (18.9 down to 15.4); page 20 22 15 11 18.
- Doubled rune: 0-7 leaks per value (expected 2.6-3.3). The largest is value 25 (ᚫ) with 7, and 1,239 of 2,000 shuffles reach 7.
- Place on the line, in bins of 5 runes: 20 12 27 16 11. Line on the page, 0-11: 5 5 8 9 12 6 10 4 6 10 6 5.
- Prime book positions: 7, against 10.2 expected.
- Gaps between leaks: mean 150.8 (12,955/86), median 113, range 6-712; gap mod 5: 18 23 18 11 15.
- Halves: A 45, B 41 (A's slot share would give 44.9).

Inference:
- Nothing separates leaks from the other slots. Position in any frame, the rune doubled, place on the line or page, primes and gaps all look like LP2's own shuffles.
- "One in five" has no step-5 form: residues mod 5 are flat in all five frames, and the gaps carry no 5.
- As far as anything countable in the printed text goes, the leak decision behaves like a coin with about 0.2 chance. Whatever decides it is not visible in position, value or layout.

## T358 Lag-5 anatomy: the full in-word difference table (2026-11-10 14:11)
For each rune pair inside one word, k = 1-9 apart, I counted the difference (later minus earlier, mod 29). That gives 261 cells (k x difference). Real words were compared with the 80 boundary shifts of T354; a cell counts as an outlier when it lies outside all 80 shifts. As a null, each shift in turn was treated as "real" against the other 79, to see how many outlier cells chance gives. Script tests/T358/anatomy.py.

Measured:
- All: 5 outlier cells; the shift-vs-shift null gives median 5 (maximum 11). The cells:
  - k 2, difference 3: 283 vs 255
  - k 5, difference 0: 104 vs 78
  - k 5, difference 19: 47 vs 66, low
  - k 8, difference 4: 21 vs 12
  - k 9, difference 12: 12 vs 6
- Half A: 7 cells (null median 5, maximum 9): k 2 difference 3 (152 vs 132), k 5 difference 0 (60 vs 42), k 5 difference 19 low (20 vs 33), k 6 difference 22 low (12 vs 24), k 6 difference 25 (31 vs 22), k 8 difference 4 (16 vs 7), k 9 difference 12 (9 vs 4).
- Half B: 2 cells (null median 4): k 4 difference 19 low (34 vs 50), k 6 difference 14 low (12 vs 20).
- Difference 0 by k, real vs shift median: 63/67, 252/243, 181/164, 131/115, 104/78, 32/42, 30/24, 10/12, 5/7.
- Where the lag-5 equal pairs start, real vs shift median:
  - index from the word start (0, 1, 2, 3+): 36 27 18 23 vs 30 21 13 14
  - sentence index mod 5: 20 14 25 20 25 vs 15 16 14 15 18
  - absolute index mod 5: 21 22 23 20 18 vs 15 17 15 17 14

Inference:
- Taken as a whole, the difference table is no more unusual than one shift against the others: 5 outlier cells against a median of 5.
- Within it, "equal at distance 5" is the cell that stood out before (T354). Its partner is a shortfall at difference 19 at the same distance: about +26 and -19.
- No other difference at distance 5 stands out, and there is no family of cells that a fixed step would make. So it is not a key that repeats or steps by a fixed amount inside words; that would move whole rows.
- The surplus is spread over every index from the word start, every sentence index mod 5 and every absolute index mod 5. It counts from none of these.
- The pattern is "equal runes five apart inside words" and little else, which fits plaintext letters showing through over short spans better than a stepping key. This is inferred.
- It is one cell found after looking, so it stays a lead.

## T359 Reach of the word scramble (2026-11-10 14:12)
Already settled in the registry:
- T255: word order is not ordered prose.
- T265: book-wide shuffle favoured weakly over within-sentence.
- T271: not within red-opening runs.
- T277: no sentence-first or quoted anchors left in place.
- T278: sentence order undecided.

New here: quote spans, comma pieces, list items and red titles, with sentences, paragraphs and sections run again under one statistic. Units were built from marks.csv: 14 double ticks give 7 quote spans of 4, 5, 2, 14, 13, 34 and 14 words; 4 of the 5 commas could be placed in the word stream; list items are the sentences on img 53-55. Statistics: (a) the mean product of adjacent word lengths for pairs inside a unit minus pairs across a unit edge; (b) the spread of unit mean word lengths. Null: 2,000 book-wide shuffles of the 2,896 word lengths with all frames fixed. Scripts tests/T359/units.py, reach.py; marks.json.

Measured (inside minus edge; shuffles at or above / at or below; spread, shuffles at or above):
- sentences: +0.099 (226 / 1,774); spread 5.754 (471). Half A +0.092, spread 109 shuffles at or above; half B +0.100, spread 1,411.
- paragraphs: -0.001 (1,051 / 949); spread 1,617. Half A +0.252; half B -0.341 (316 at or below).
- sections: -0.064 (1,178 / 822); spread 1,833. Half B -0.607 from 4 edge pairs (175 at or below).
- red titles: -0.229 (1,622 / 378); spread 1,613.
- quote spans: -0.142 (1,374 / 626); spread 1,555. Half B -0.496 (163 at or below).
- comma pieces: -0.048 (1,122 / 878); spread 260. Half A spread 89 at or above, from 4 pieces.
- list items: +0.058 (865 / 1,135); spread 1,108.

Inference:
- No unit at any scale keeps its words together. Inside a quote, a comma piece, a list item, a title, a sentence, a paragraph or a section, neighbouring words look like neighbours drawn from the whole book.
- Of about 20 comparisons, the most extreme are reached by 89-175 of 2,000 shuffles, about what 20 tries give by chance.
- So the scramble reaches the whole book. Even the units whose frames survived (quote marks, commas, list numbers, red titles) were refilled from the book-wide pool.
- This adds the small units to T265/T271/T277. It cannot say whether the sentence frames themselves were reordered (T278 stays open).

## T360 - Do the distance-5 "equal" excess and "difference 19" shortfall come from the same words or sections?

Question: T358 found two cells that move at distance 5 inside words: difference 0 above the shifted median and difference 19 below it. Are both carried by the same words or the same sections? Control: the 80 boundary shifts of T354 (d = -40..-1, 1..40), per section. Script tests/T360/traces.py.

Measured (real / shift median), difference 0 then difference 19:
- s1 7/5, 2/4; s2 5/6, 3/6; s3 18/11, 7/8; s4 18/13, 3/6; s5 8/6, 4/5; s6 9/8, 7/9; s7 13/9, 6/9; s8 23/19, 14/17; s9 3/2, 1/1.
- Half A (s1-s5): 56/41 and 19/30. Half B (s6-s9): 48/38 and 28/36.
- Words holding a difference-0 pair: 93. Holding a difference-19 pair: 44. Holding both: 5, against 5.0 if the two were independent (815 words of 6+ runes).

Inference:
- The two effects do not share words (5 against 5.0).
- Both are spread over the book and lean the same way in both halves; the difference-0 excess is largest in s3 and s4, but no section carries it alone.
- So they are two separate small signals, not one mechanism seen twice. Nothing ties them to a section.

## T361 - How often does a rune equal the one two places back, book-wide and at the 86 doublet leaks?

Question: if the cipher's doublet-skip rule looked one place back, a leak or a nearby skip might leave a mark two places back. Control: LP2's own other lags (3-10) for the book count; 2,000 sets of 86 random positions for the leak count. Script tests/T360/t361.py.

Measured:
- Equal pairs by lag, book-wide: lag 1 86, lag 2 441, lags 3-10 438-479. Half A lag 2 226 (lags 3-10 229-255); half B 215 (191-230).
- At the 86 leaks: no triple (0 back, 0 forward); the rune two before the leak equals the leak rune 2 times, the rune two after the pair equals the second leak rune 1 time; the runes either side of the pair are equal once. Half A 2/0/1, half B 0/1/0.
- Random 86-position sets give a median of 6 for the before+after count; 317 of 2,000 are at or below the real 3.

Inference:
- Lag 2 is an ordinary lag in LP2: it sits inside the range of lags 3-10 in both halves. The skip rule leaves no mark two places away.
- The leaks have no special neighbours. No triples is forced, since a triple would be two leaks in a row.
- Null.

## T362 - Doublet leaks by place in the word, against LP1 plaintext doubling

Question: are the 86 leaks plaintext doubles showing through? If so they should sit where plaintext doubles sit. Template: all LP1 solved plaintext (plain_value, img 0-16 and 73-74), adjacent pairs classed as word-first pair, middle, word-last pair, across a word dot. Script tests/T360/t362.py.

Measured (first / middle / last / across):
- LP1 plaintext pair slots 712 / 992 / 534 / 730; doubles 0 / 32 / 21 / 24 (77).
- LP2 pair slots 2,813 / 4,882 / 2,365 / 2,887; leaks 12 / 33 / 18 / 23 (86). Half A 3 / 22 / 11 / 9; half B 9 / 11 / 7 / 14.
- Leaks expected if shaped like LP1 plaintext: 0 / 39.2 / 23.2 / 23.6. If even over LP2 slots: 18.7 / 32.4 / 15.7 / 19.2.
- Doubled letters in LP1 plaintext: L 21, S 13, E 10, R 7, T 6, O 5, others 1-4. LP2 leak runes: AE 7, X 6, W 6, G 5, then 28 runes at 1-4; L 3, S 3, E 4.

Inference:
- Plaintext never doubles on a word's first pair (0 of 712 in LP1). LP2 has 12 leaks there (3 in half A, 9 in half B). Those cannot be plaintext doubles.
- The leak runes do not follow plaintext doubling either: X and W lead, L and S are ordinary.
- The leaks sit roughly as evenly over slots as T356 found, not where plaintext doubles sit. They come from the cipher side (key and plaintext happening to cancel), which supports the coin-like reading of T357.
- Null for "plaintext showing through".

## T363 - Do the lag-5 echo pairs share a word length, a place in the word or a place on the line?

Question: the 104 in-word equal pairs at distance 5 (T354). Section was answered in T360 (spread). Here: word length, place of the pair in the word, column third on the line, and whether the pair straddles a line break. Control: the 80 boundary shifts (word lengths kept). Script tests/T360/t363.py.

Measured (real / shift median; shifts at or above):
- Word length 6: 9 / 10 (50). 7: 19 / 16 (23). 8: 22 / 18 (12). 9+: 54 / 35 (1).
- Pair at word start 36 / 30 (10); inner 40 / 27.5 (1); ending on the last rune 28 / 21 (4).
- First rune in column third 1: 26 / 23 (18); third 2: 37 / 25 (0); third 3: 41 / 30 (0).
- Pair on one line 72 / 60 (1); pair across a line break 32 / 19 (0). Share across a line 0.308 against a shift median of 0.25 (5 of 80 at or above).
- Half A across a line 17 / 11 (2), same line 43 / 31. Half B across a line 15 / 8 (3), same line 29 / 27.

Inference:
- Most of the excess sits in long words (9+ runes: +19 of the +26), where most pairs are, and in no single place in the word.
- One thing repeats in both halves: echo pairs that straddle a line break run high. In half B nearly all the excess is there (15 against 8, while the same-line count is 29 against 27).
- This is one of about 14 cells, so it is a weak lead, not a finding. A mechanism that could make it: the line layout and the cipher's word handling interact at line ends. Not tested here.
- PARTIAL: length and word place are covered; the line-break lean is open.

## T364 - Are img 43 and img 56 filled to the brim compared with other full pages?

Question: img 43 (s5 end) and img 56 (s7 end) are the only section-last pages with no closing picture (R11). The ledger called this forced by space. Were these pages squeezed to fit, or are they ordinary full pages? Data: atomic/lines.csv (line counts, chars, baseline y, line-end x). Script tests/T360/t364.py.

Measured:
- Lines per page across img 17-72: 12 lines on 36 pages, 13 on 3 (66-68), 11 on 8, 10 or fewer on 9.
- Section-last pages: 19 has 9 lines, 24 10, 31 7, 39 6, 49 6, 70 9, 72 4, all with a picture below. 43 and 56 have 12 lines each, the only last pages that do.
- Lowest text baseline: 43 at y 2,802, 56 at 2,856; the 12-line pages range 2,802-2,922. The closing pictures on other last pages stand at about y 2,779-3,170.
- Characters on the page: 43 has 324, 56 has 295; the 36 twelve-line pages have 271-347, median 328.5. 43 ranks 10th from the bottom, 56 2nd from the bottom (half A 271-341, half B 295-347).
- Last line ends at x 1,674 (43) and 1,579 (56), against page medians of 1,784 and 1,752: the section ends mid-line.

Inference:
- Both pages are ordinary full pages: 12 lines, the house standard, with a text block no taller than any other (43's is the shortest of the 36) and fewer characters than most. Nothing was squeezed.
- A 12-line page has no room below for a picture. So the missing pictures follow from the section text running into a 12th line, not from a separate choice.
- This confirms the ledger's "forced by space". It does not explain why the s5 and s7 texts are the lengths they are.

## T365 - 541 and 19 as LP2 positions (fixed list)

Question: the 541 skip (image sizes) and 19 skip (2014 spaces) are real (skip census, 20 Oct). Do positions 19 and 541 in LP2 land on anything? Numerology risk, so the list and the hit rule were written down before any lookup: tests/T360/t365_prereg.md. Units counted 1-based in reading order: rune, word, line, clause. Hit = red ink, first or last on a page, first of a section, holds or touches a leak, first of a clause. Script tests/T360/t365.py. Digits and dot figures are not runes, so that feature could not apply and was dropped.

Measured (unit: how many of all units carry a feature; position 19; position 541):
- Rune: 627 of 12,956; rune 19 (img 17 line 0) none; rune 541 (img 19 line 0) none.
- Word: 331 of 2,896; word 19 (img 17 line 3) none; word 541 (img 27 line 3) none.
- Line: 206 of 594; line 19 (img 18 line 6) none; line 541 (img 65 line 1) none.
- Clause: every clause is "first of a clause" by definition, so clause 19 (img 22 line 10) carries nothing beyond that.

Inference:
- Neither number marks anything in LP2 under the fixed list. The skips stay facts about the files they were found in, with no echo in the book's own positions.
- Null. No further number readings will be tried on 541 or 19, to stay out of numerology.

## T366 - Echo pairs across a line break: tied to the real breaks? Where do the breaks fall?

Question: T363 found in-word equal pairs at distance 5 that straddle a line break running high in both halves. Is that tied to the real line breaks, and do the breaks sit at fixed places? Control: words kept, line breaks moved along the stream by s = -12..-1, 1..12 runes (24 shifts). Scripts tests/T366/t366.py, t366b.py.

Measured:
- In-word distance-5 pairs across a line: 32 equal of 460. On one line: 72 of 1,645. Half A 17/216 across, 43/907 same line; half B 15/244, 29/738.
- Line breaks moved: 14-30 equal across a line, median 24; 0 of 24 shifts reach 32. Moves of 5 or more runes, which share no crossing pairs with the real breaks, give 14-30.
- The same count at other distances (real, shift median, shifts at or above real): lag 2 22 (22, 17); lag 3 29 (25, 5); lag 4 21 (23, 19); lag 5 32 (24, 0); lag 6 7 (8, 24); lag 7 13 (9, 2); lag 8 0 (4, 24).
- Lag 5 across a line by difference (real against the median of 6 shifts): difference 0 32 against 22; difference 28 24 against 17; 12, 20 and 25 low (9-11 against 18-19). Other cells within 6 of the median.
- Where the break falls inside the pair (after rune 1..5 of the 6-rune span): echo 6, 7, 5, 5, 9; all crossing pairs 94, 105, 86, 85, 90. Even.
- By line number the break follows: 0: 5 of 30, 1: 6 of 55, others 1-3 each. Pages: 20 different pages, 9 in half A, 11 in half B; none has more than 3.

Inference:
- The lean is tied to the real line breaks: moving the breaks loses it in all 24 shifts. It shows at distance 5 and at difference 0, not at other distances (lag 7 is next, at 2 of 24).
- It has no fixed place: the break can be anywhere in the pair, on any line of any page, in both halves.
- Mechanism not known. One candidate (inference only): a rune removed near a line end when lines were fitted. That would tie the echo to line breaks and links to the deletion idea tested next (T367).
- PARTIAL: real and line-bound, mechanism open. Of about 29 difference cells, five move by 6 or more, which is near what chance gives; only "equal" stands out.

## T367 - Can deleting one rune per word turn a plaintext lag profile into LP2's (lag-5 surplus, lag-6 shortfall)?

Question: the candidate in ROOT_CAUSES was that one rune was deleted inside words before enciphering. Assumption, stated: LP1's solved plaintext (2,977 runes, 739 words, img 0-16 and 73-74) stands in for LP2's unknown plaintext. Rules, fixed in advance, applied to words of 4+ runes: none; delete the middle rune; delete the second rune; delete the second-last rune; delete one rune at random (seed 7). Measure: in-word equal pairs at lags 2-8, real / median of 80 word-boundary shifts (T354 control). Script tests/T367/t367.py.

Measured (lag 5 and lag 6 first, then lags 2, 3, 4, 7, 8):
- LP2 ciphertext for reference (T354): lag 5 104/78, lag 6 32/42.
- LP1 plaintext, no deletion: lag 5 31/23, lag 6 13/13; lag 2 62/82, 3 52/55, 4 36/35, 7 11/8, 8 10/4.
- Middle deleted: lag 5 14/12, lag 6 11/9; lag 4 30/22.
- Second deleted: lag 5 18/12, lag 6 9/7.
- Second-last deleted: lag 5 10/12, lag 6 12/8; lag 4 43/21.
- Random deleted: lag 5 8/14, lag 6 11/7; lag 4 45/25.

Inference:
- No deletion rule gives LP2's shape. Deletions push surplus down one lag, so lag 6 rises and lag 5 falls or stays flat; none produces a lag-6 shortfall.
- LP1 plaintext without any deletion already has a lag-5 in-word surplus (31 against 23) of about LP2's size relative to its shift median, and no lag-6 shortfall. So the lag-5 surplus on its own needs no deletion; it may just be English word structure (inference, on a small count).
- The deletion candidate is set aside. The lag-6 shortfall in LP2 (32 against 42) and the line-break tie (T366) stay unexplained.
- NULL for deletion.

## T368 - The odd-section exceptions: what each one is, and do 17, 31, 40, 71 share a property?

Question: the six layout exceptions (LAYOUT_RULES) all fall on odd sections. img 43 and 56 are explained by space (T364). Do the other four share a measurable property that the matching even-section pages lack? Matching pages: even-section openings 20, 32, 44, 57 and even-section last pages 24, 39, 49, 70. Properties, all from pages.csv and runes.csv: plain or marked, half, lines, runes, prime rune count, words, red runes, section page count, section rune count, prime section count, ink fraction, page gematria sum and whether it is prime. Script tests/T368/t368.py.

What each exception is (from LAYOUT_RULES):
- img 17 (s1 opening, P, A): text starts at y 730 like a marked section, not lowered.
- img 40 (s5 opening, P, A): the five dots stand where the frame run should start; insect frames begin on img 41.
- img 71 (s9 opening, P, B): no new frame run; s8's vines continue.
- img 31 (s3 last page, M, A): the closing mayfly is off-centre (x 1,429).
- img 43 (s5 last, P, A) and img 56 (s7 last, M, B): no closing picture, forced by a 12-line page (T364).

Measured:
- The four: plain/marked P, P, P, M; halves A, A, B, A; lines 12, 10, 11, 7; runes 262, 213, 232, 137; section pages 3, 4, 2, 7; section runes 729, 1,021, 308, 1,729; prime section count only s5. No property in the list is shared by all four and absent from all eight matching pages.
- The three opening exceptions (17, 40, 71) are all plain, but the even opening 44 (s6) is plain too and keeps every rule. So "plain" does not separate them.
- Placement: opening exceptions are on s1, s5, s9; last-page exceptions on s3, s5, s7. Both sets are mirror images about s5 (1 and 9, 3 and 7, with 5 in the middle). Of the 10 ways to pick 3 of the 5 odd sections, 2 are mirror-symmetric.

Inference:
- No measurable page property ties the four together. They are four different kinds of break (a start height, a delayed frame run, a missing frame run, an off-centre picture).
- What they share is placement: odd sections only, with the openings at the first, middle and last sections and the closings at the inner odd sections, mirrored about s5. This pattern was found after looking, so it carries numerology risk; 43 and 56 are in it although space forces them. Recorded as an observation for the ledger, not a finding.
- NULL for a shared page property.

## T369 - Anatomy of the T366 line-break tie

Question: (a) is the surplus of equal pairs 5 apart across a line break only inside words, or for any two runes? (b) do the 32 pairs sit at fixed columns or on lines of a fixed length? (c) is the tie to the page's 2D grid (rune below, below-left, below-right) instead of the reading stream? Control: line breaks moved by 5-12 runes either way (16 shifts that share no crossing pairs with the real breaks; T366 also used moves of 1-4), both halves. Script tests/T369/t369.py.

Measured:
- (a) Equal pairs 5 apart across a break (real/pairs, shift median, shifts at or above real):
  - In-word: all 32/460, median 24, 0 of 16. Half A 17/216, median 15, 4 of 16. Half B 15/244, median 9, 0 of 16.
  - Not in one word: all 86/2,502, median 83.5, 7. Half A 46 (45, 8); half B 40 (39.5, 8).
  - All pairs: 118/2,962, median 107.5, 5.
- (b) The 32 pairs: first rune 0-4 runes from its line's end 6, 7, 5, 5, 9 (all 460 crossing in-word pairs 94, 105, 86, 85, 90); second rune 0-4 from the next line's start 9, 5, 5, 7, 6. The two always sum to 4 (forced by distance 5). Line lengths 19-26 runes, mostly 21-24, the usual range.
- (c) Grid, equal pairs between a rune and the rune on the next line at column offset -5..5 (rune index on the line): 306-391 of 9,019-11,244 at each offset. The same 2 and 3 lines down: 277-349 of 8,064-10,069 and 238-309 of 7,142-8,924. Nearest rune below by x: 397/11,817 one line down, 356/10,588 two down, 284/9,376 three down. The rate per pair is about the same at every offset and every gap.

Inference:
- The tie lives only inside words. Pairs 5 apart across a break that are not in one word show nothing (86 against 83.5).
- No fixed column, no fixed line length, no grid link. It is a reading-stream effect, not a page-grid one.
- Under the stricter control it holds in half B only (15 against 9, 0 of 16). Half A drops to 17 against 15 (4 of 16). So T366's lean is mostly a half-B effect and weaker than T366 read it.
- PARTIAL, downgraded: half B only, in-word only, no fixed place, mechanism unknown.

## T370 - Does the pairing across the s5/s6 line share more columns than other pairings?

Question: ledger section 13 noticed (after looking) that s4-s7, s3-s8, s2-s9 and s5-s6 look alike. Count column agreements in the section table and rank this pairing among all others. Data: the 12 columns of the ledger's section table for s1-s9 (tests/T370/section_table.json, copied from the ledger). Coding, fixed before scoring: kind P/M; prime count yes/no; frame move half turn / mirror / copy (s7's row pieces count as copy) / unframed; top-bottom flip yes/no; ornament counts exact; number block none / black / red; grey yes/no; layout exception none / opening / last / both; step 12 yes / not yes (s1 "borderline" counts as not yes); middle rune yes/no; LP1 figure on the last page present/absent; text start y exact. Pools: (i) all 105 perfect pairings of s2-s9; (ii) all 945 pairings of s1-s9 with one section left out. Script tests/T370/pairing.py.

Measured:
- s5/s6-line pairing: s4-s7 6, s3-s8 6, s2-s9 5, s5-s6 6; total 23 of 48.
- Pool (i), 105 pairings: 28 score higher, 8 score 23 (itself included), 69 lower; median 21, max 27.
- Pool (ii), 945 pairings: 237 higher, 103 equal, 605 lower; median 21, max 31.
- The top of pool (ii) is the s5-centred mirror (s1-s9, s2-s8, s3-s7, s4-s6, s5 left out) at 31, tied only with one other pairing (s5-s6 in place of s4-s6). Without the layout-exception column, which T368 already read as mirrored about s5 and so is partly circular, it scores 27, with 6 higher and 16 equal of 945. The s5/s6-line pairing then scores 23, with 145 higher.

Inference:
- The s5/s6-line pairing is unremarkable: around rank 240 of 945 and around 30 of 105. The black-red | red-black number-block symmetry around s5/s6 is what chance pairings give.
- The pairing about s5 itself scores higher: at the top with every column, still in the top 22 of 945 without the exception column. It was set aside earlier (ledger section 13). This coding was chosen after the table was seen, so this is a hint to reopen, not a finding.
- NULL for the s5/s6 pairing.

## T371 - s9's vines: a copy of s8's run, or an operation of its own?

Question: ledger section 13's cheap contradiction check. If img 71-72 carry s8's vine frames unchanged, s9 has no frame move of its own. Source: archives/2014.tar extracted with tools/extract.sh to a scratch folder (287 files, 0 sha256 mismatches), pages liber-primus-complete/57-72.jpg (all 3,600 x 2,400). Comparison on decoded greyscale pixels: left frame strip x 0-579 and right strip x 1,820-2,399, each against img 57; a pixel counts as different if it is off by more than 40. Script tests/T371/vines.py.

Measured:
- Left strip: all 16 pages (57-72) identical to img 57, 0 differing pixels; all 120 page pairs identical.
- Right strip: 57-71 identical to img 57. img 72 differs in 57 pixels at y 2,810-2,822, x 1,820-1,825: the edge of its closing tree reaching into the strip, not the vine.
- Right strip against the left strip flipped left-right, same page: best at zero offset, with 3,586 pixels differing at y 812-2,803, x 1,936-2,263, the same on every page. So the right frame is the left one mirrored, apart from a few spots in the drawing.
- Column ink profiles of 57, 64, 71 and 72 match pixel for pixel in both margins.

Inference:
- s9 carries s8's vine frames unchanged: the same stamp, the same left-right mirror, at the same position, down to the pixel. s9 has no frame operation of its own.
- In the one-instruction-per-section reading (ledger section 13) that reading fails at s9, unless s8 and s9 count as one step. Either way, the frame layer does not split the book into nine moves.
- FACT.

## T372 - Fair test of the mirror about s5 (s1-s9, s2-s8, s3-s7, s4-s6)

Question: T370 found the s5 mirror at the top, but on a coding chosen after looking. Here the coding was written down first (tests/T372/prereg.md). Strict uses only independent columns: frame move, top-bottom flip, ornament counts, number block, grey ink, step 12, LP1 figure on the last page, prime rune count. Loose uses all 12 columns as in T370. Numbers not in the table: runes, words, pages and lines per section, scored by the spread of the four pair sums and the four pair differences. Pool: the 945 pairings of s1-s9 with one section left out. Script tests/T372/mirror.py.

Measured:
- Strict (8 columns): s5 mirror 18; 5 pairings higher, 22 equal (itself included), of 945. Pair agreements: s1-s9 flip, ornaments, number block, step 12, LP1 figure, prime; s2-s8 frame, flip, grey, prime; s3-s7 frame, flip, LP1 figure, prime; s4-s6 frame, flip, grey, step 12.
- Dropping one strict column at a time: without frame move, 90 higher; without any other column, 0-24 higher.
- Loose (12 columns): 31; 0 higher, 2 equal.
- Section numbers (s1-s9): runes 729, 1,145, 1,729, 1,903, 1,021, 1,433, 1,680, 3,008, 308; words 158, 255, 383, 437, 224, 326, 378, 669, 66; pages 3, 5, 7, 8, 4, 6, 7, 13, 2; lines 33, 55, 79, 86, 46, 65, 80, 135, 15.
- Mirror pair sums: runes 1,037 / 4,153 / 3,409 / 3,336; differences 421 / 1,863 / 49 / 470. The sum and difference spreads rank in the bottom part for every quantity: 647-768 of 945 pairings are more regular.
- One pair is close on every count: s3 and s7 (runes 1,729 / 1,680, words 383 / 378, pages 7 / 7, lines 79 / 80). Noticed in the output, not pre-registered.

Inference:
- With the coding fixed first, the s5 mirror still ranks high: 6th-27th of 945 on strict columns, top on loose.
- It rests mostly on one column. The frame moves pair up (s2 and s8 both mirror, s3 and s7 both copy, s4 and s6 both unframed); without that column 90 pairings beat it. s1-s9 is the pair that does not match on frames, and T371 showed s9 has no frame of its own.
- The section sizes show no mirror regularity. s3 and s7 being nearly the same size is one pair, found after looking.
- PARTIAL: the drawing layer is mirrored about s5, the text sizes are not.

## T373 - Step-12 fingerprint: which word-dealing procedures make a single word-length peak?

Question: LP2 s1-s6 shows one word-length peak at a step of 12 words (T339-T342: 0.103, with 0.021 at 24 and -0.032 at 36). Which simple dealing procedures on an ordered English text leave a single peak like that? Assumption, stated: LP1's solved plaintext (739 words) stands in for an English text by the same authors. Procedures, for k = 2..30: deal into k piles and concatenate; k-way riffle of k blocks; take every k-th word (cyclic, k coprime to 739); reverse each block of k words. Statistic as T339: mean product of standardised word lengths at lags 1-40. A single peak means the top lag is above the 95th percentile of 200 own-shuffle maxima (0.111) and the values at 2x and 3x that lag are under half of it. Scripts tests/T373/deal.py, lp1prof.py, lp1mech.py, segcheck.py.

Measured:
- LP1 plaintext unscrambled: top lag 12 at 0.161; lag 24 0.027, lag 36 -0.041; lag 1 -0.092, lag 2 0.071. At lag 12, 0 of 200 shuffles reach 0.161.
- By LP1 segment (lag 12; its rank among lags 1-40; shuffles at or above out of 300): seg 0 (45 words) 0.262, rank 5, 13; seg 1 (124) 0.099, rank 5, 45; seg 3 (208) 0.197, rank 1, 0; seg 4 (181) 0.184, rank 1, 2; seg 5 (87) -0.036, rank 24, 192.
- What carries it in LP1: long words 12 apart (top products INSTRUCTIAN-CIRCUMFERENCE, ULTIMATELY-PILGRIMAGE, PRESERUATIAN-DIUINITY, UNREASONABLE-BEHAUIARS). No repeated phrase: no 3-word run recurs 12 words later. Identical words 12 apart: 10 (lag 11: 20, lag 13: 12).
- Dealing (single peaks out of 29 values of k): piles 6 (k = 2, 3, 4, 6, 12 move the peak to lag 12/k; k = 24 gives lag 27); riffle 2 (lags 24 and 36); every-k-th 5 (the same as piles); block reversal 15, of which k = 2, 3, 4, 6 and 12 keep the peak at lag 12.
- LP2 s1-s6 for reference: lag 1 0.005, lag 12 0.103, lag 24 0.021, lag 36 -0.032.

Inference:
- The fingerprint does not need a dealing procedure. LP1's own unscrambled plaintext already has it: a single word-length peak at 12 words, no echo at 24 or 36, carried by long words recurring about 12 words apart, as in LP2 (T342). The two longest LP1 segments show it most (seg 3 and seg 4, top lag in both).
- Dealing moves the peak (piles divide the lag, a riffle multiplies it). Block reversal leaves it in place only when the block size divides 12.
- Reading (inference): step 12 looks like a trait of the authors' prose that survived in s1-s6. That clashes with a fully random book-wide word scramble (T359), unless the scramble kept words 12 apart together. One kind of reordering does exactly that: a fixed reordering inside each block of 12 words. It would keep every 12-apart pair and break neighbours (LP2 lag 1 0.005, LP1 -0.092). That is tested in T374.
- STRUCTURE (in LP1 plaintext) / PARTIAL for the LP2 reading.

## T374 - Does a fixed reordering inside 12-word blocks turn ordered text into LP2's s1-s6 profile?

Question: T373 found LP1's unscrambled plaintext already has the step-12 peak. LP2 s1-s6 has the peak but no neighbour structure. Is there a reordering that keeps one and kills the other? Candidate fixed before running: cut the text into blocks of p words and reorder every block the same way. Compared with a new order in each block and a full shuffle, for p = 10, 11, 12, 13, 24, 100 random orders each. Assumption, stated: LP1 plaintext (739 words) stands in for LP2's. Checks on LP2 itself: lag 12 by phase (word index mod 12) in s1-s6, against 500 shuffles; lag 1 in s1-s6 and s7-s9. Scripts tests/T374/blockperm.py, phase.py, lag1.py.

Measured (medians over 100 orders: lag 1, lag 12, lag 24, lag 36; runs where lag 12 is the top lag):
- LP1 as is: -0.092, 0.161, 0.027, -0.041.
- Same order in every 12-word block: 0.004, 0.156, 0.033, -0.043; lag 12 top in 100 of 100.
- New order in each 12-word block: 0.008, 0.004; top in 2 of 100. Same order in blocks of 10, 11, 13: lag 12 -0.003 to 0.017; top in 1-7 of 100. Same order in blocks of 24: lag 12 0.002, lag 24 0.038. Full shuffle: 0.001, 0.009; top in 3.
- LP2 s1-s6 (for comparison): lag 1 0.005, lag 12 0.103, lag 24 0.021, lag 36 -0.032.
- LP2 s1-s6, lag 12 by phase: all 12 phases positive (0.040-0.280; the top three carry 51% of the sum). Shuffles: median 6 positive phases; 0 of 500 reach 12.
- Lag 1 (shuffles at or below): LP1 plaintext -0.092 (3 of 500); LP1 segments 1: 0.007, 3: -0.232, 4: -0.056, 5: -0.181. LP2 s1-s6 0.005 (185 of 300). LP2 s7-s9 -0.049 (11 of 300), with lag 12 0.011.

Inference:
- Of the reorderings tried, only one gives LP2's s1-s6 profile from LP1's plaintext: the same order applied to every 12-word block. It keeps every pair 12 apart (lag 12 0.156) and wipes out neighbours (lag 1 0.004). A new order per block, other block sizes and a full shuffle all lose the peak.
- LP2 s1-s6 fits that: the peak is spread over all 12 phases, not a few chains, and neighbours carry nothing (lag 1 0.005).
- LP2 s7-s9 is the other way round: no step 12, but a negative lag 1 like English prose (-0.049, 11 of 300). Its neighbours look less disturbed than s1-s6's.
- If this holds, the two drawing groups were reordered differently, and s1-s6 by a period-12 rule. That cuts against T359's "random book-wide scramble", which measured unit edges, not lags. Inference on one stand-in text. Checks it would need: s1-s6's word lengths should split into 12 columns that each keep LP1-like order (no key search needed), and T359's unit test rerun with a 12-block reorder as the null.
- PARTIAL. The strongest structural lead of this block of tests.

## T375 - Power: can a planted fixed 12-block reorder be recovered from word lengths?

Question: before looking for the T374 rule in LP2, check whether word lengths alone can find (a) where the 12-word grid starts and (b) the block order. Planted case: LP1 plaintext (739 words; assumption as T374; LP2 s1-s6 has 1,783), each 12-word block reordered by one random fixed order, grid start drawn at random. Method: for each grid start, the 12 x 12 table of mean word-length products between block positions (same block, and last position to the next block); the best 12-step path through the most negative cells (LP1 neighbours are negative, lag 1 -0.092), found exactly by dynamic programming. 6 planted trials. Script tests/T375/power.py.

Measured:
- True grid start ranked 3, 12, 6, 11, 11, 9 of 12 starts. Never first.
- Correct neighbour links found at the true start: 4, 3, 3, 4, 4, 4 of 11. A random path gets about 1.8 on average.

Inference:
- Not recoverable at this size. The grid start is not found at all, and the order only weakly (3-4 links of 11). LP1's neighbour signal (-0.092) is too faint per cell (about 61 blocks).
- LP2 s1-s6 is 2.4 times larger. That should help, but probably not enough (inference). Step 2 of the check (run it on LP2) is skipped, as agreed. The T374 rule stays a hint that word lengths cannot confirm or refute.
- NOT RECOVERABLE (power null).

## T376 - Sentence ends and commas counted in words mod 12, s1-s6 against s7-s9

Question: if s1-s6 was reordered in fixed 12-word blocks (T374 hint), do the sentence marks sit at particular positions in the 12-word grid? Sentence ends = last word of each clause (4-dot marks and section ends); commas from T359's placement (4 of 5 placed). Word index counted from the start of LP2 and, as a repeat, from the start of each group. Control: 1,000 random sets of the same number of end positions. Script tests/T376/marks12.py. (The LP2 run of T375's recovery method was skipped for lack of power, so this takes the next number.)

Measured (counts for residues 0-11):
- s1-s6, 104 sentence ends: 10, 12, 11, 7, 9, 4, 11, 4, 8, 6, 12, 10 (the group starts at word 0, so both counts are the same). Largest 12; random sets give a largest count of median 13, 95th percentile 16. Commas 2, both at residue 11.
- s7-s9, 64 sentence ends, from the LP2 start: 4, 4, 5, 7, 6, 8, 4, 6, 3, 7, 2, 8; from the group start: 6, 3, 7, 2, 8, 4, 4, 5, 7, 6, 8, 4. Largest 8; random median 9, 95th 12. Commas at 0 and 2 (5 and 7 from the group start).

Inference:
- Sentence ends are spread evenly over the 12 positions in both groups. Two commas at the same residue is too few to read.
- That fits sentence marks kept where the frames are (T359), with no tie to a 12-word grid. It neither supports nor rules out the T374 hint.
- NULL.

## T377 - The scramble evidence split by group (s1-s6 against s7-s9)

Question: is the evidence that word order was destroyed (T359) equally strong in s1-s6 and s7-s9? Repeats T359's two statistics per group, with 2,000 shuffles of word lengths inside the group (frames fixed): inside-unit minus across-edge adjacent length product, and the spread of unit mean lengths. LP1 plaintext as the prose reference (assumption). Scripts tests/T377/split.py, lp1.py.

Measured (value; shuffles at or above out of 2,000):
- LP1 plaintext, 94 clauses: inside-minus-edge -0.159 (1,861 at or above, so low); spread 1.385 (53).
- s1-s6, 104 sentences: +0.145 (144); spread 0.892 (755). 9 paragraphs: +0.286 (384); spread 0.320 (1,396). Lag 1 +0.005.
- s7-s9, 64 sentences: +0.025 (855); spread 0.692 (1,757). 6 paragraphs: -0.433 (1,726); spread 0.242 (1,016). Lag 1 -0.049.

Inference:
- Prose keeps sentences apart: LP1's sentences differ in mean word length (spread 1.385, only 53 of 2,000 shuffles reach it). Neither LP2 group shows that (755 and 1,757 shuffles at or above). So the scramble evidence holds in both groups, and is if anything plainer in s7-s9, whose sentence spread is below most shuffles.
- s7-s9's negative lag 1 (-0.049, 11 of 300 shuffles at or below in T374) is a weak single number. It sits alongside no sentence structure, so it does not show prose order in s7-s9. A scramble there is compatible with it.
- So the groups do not differ in the scramble evidence. They differ only in step 12 (s1-s6). NULL for a group difference.

## T378 - Words per sentence: LP2 groups against LP1, as is and after a fixed 12-block reorder

Question: a fixed 12-word block reorder with the sentence marks carried along should smear sentence lengths. Which does each LP2 group look like? LP1 plaintext stand-in (assumption). The fixed reorder was applied 200 times with random orders. Script tests/T378/sentlen.py.

Measured (sentences, mean, sd, quartiles, max, sentences of 1-3 words):
- LP2 s1-s6: 104, 17.1, 17.8, 5 / 12 / 24, 129, 15.
- LP2 s7-s9: 64, 17.4, 13.6, 7 / 14.5 / 26, 64, 8.
- LP1 plaintext as is: 94, 7.9, 5.5, 3.25 / 6 / 11, 22, 24.
- LP1 after a fixed 12-block reorder (medians of 200): 94, 7.9, sd 6.3, median 6; 1-3 words 28 (range 20-36).

Inference:
- No answer. LP1's units are clauses of about 8 words, not LP2's 4-dot sentences of about 17, so the scales do not match. A 12-block reorder moves an end by at most 11 words and barely smears lengths (sd 5.5 to 6.3).
- Between the LP2 groups: s1-s6 has a longer tail (sd 17.8, max 129) and slightly more 1-3 word sentences (15 of 104 against 8 of 64). That is too small a difference to tie to a reorder.
- NULL (no power).

## T379 - Where step 12 lives in LP1's plaintext, and what kind of text carries it

Question: which solved pages carry LP1's lag-12 word-length peak (T373), and are they lists, formula lines or running prose? Leave one page out at a time, then the strongest ones together. Script tests/T379/where.py.

Measured:
- All LP1 plaintext (739 words): lag 12 0.161.
- Leaving out one page: 0.115-0.182. The biggest drops: img 10 (LOSS OF DIUINITY opening, 40 words) 0.115; img 9 (end of the first koan, 36 words) 0.123; img 13 (end of LOSS, 37 words) 0.139; img 1 (WARNING, 45 words) 0.149.
- Sum of lag-12 products by starting page: img 9 23.8, 10 22.1, 8 14.9, 1 14.2, 3 10.5, 7 9.5, 4 8.3, 13 7.1, 12 5.0, 14 3.4, 6 2.9, 5 2.6, 74 2.2, 11 2.1, 73 -0.1, 16 -2.8, 15 -8.7. 14 of 17 pages positive.
- Leaving out img 9 and 10: lag 12 0.113, still the top lag. Also leaving out 1 and 8: 0.081, top lag 20 (0.102). Leaving out the list-like pages 5, 10, 13, 16 (SOME WISDOM lists, LOSS lists, INSTRUCTION): 0.097, top lag 31 (0.118).
- Kind of text: the carrying pages are the koan dialogue (img 7-9), the warning (1), the welcome (3-4) and the LOSS OF DIUINITY essay with its short list (10). No phrase repeats 12 words later (T373), and no page has fixed-length lines or a repeating unit.

LP2, reading only from earlier results (T342, T345, T348): the step-12 chains sit at img 19-20 and 24-25 (across the s1/s2 and s2/s3 openings), 37-38 (s4) and 42-43 (s5), and the step is strongest across red-title breaks, counting the title words. Red titles also stand in s5 and s7-s9, which lack step 12. No list items, commas or number blocks mark the chain spots.

Inference:
- Step 12 in LP1 is not one formula or list. It is spread over most of the running prose and needs four of the strongest pages removed before it drops below other lags. It looks like a habit of the authors' prose rhythm (long words recurring about 12 words apart), not a passage type.
- In LP2 no visible feature separates the step-12 spots from s5 and s7-s9.
- So step 12 needs no reorder to exist: ordered prose by these authors makes it. What is still unexplained is why it survives in s1-s6 when sentence structure does not (T377), and why s7-s9 lack it. The fixed 12-block reorder (T374) is one rule that would do both; plain chance in two groups of this size is the other. Undecided.
- PARTIAL.

## T380 - Is a 12-word step a habit of Cicada's writing in general?

Question: T373/T379 read step 12 as a habit of the authors' prose. Check it on Cicada's other plain English, and see whether LP1's clause starts fall 12 words apart. Part (a) of the request, outside control texts (Emerson, Blake and others), was not run: the user's standing rule is no outside or English baselines, so only Cicada's own texts are used. (b) Text: the distinct PGP-signed plain messages in archives 2012, 2013 and 2014 (via tools/extract.sh, 0 mismatches). Left out: the 2014 fifth-onion page (mostly hex), the troll message (not Cicada), the RSA email (ciphertext) and a duplicate 2013 invitation. That leaves 10 messages, 1,396 words. Pairs never cross a message; control is 300 shuffles inside each message. (c) LP1 clause starts (clause_gid). Script tests/T380/cicada.py.

Measured:
- Cicada messages: lag 1 0.068, lag 12 0.026 (24th of 40 lags), lag 24 0.065, lag 36 0.017. Top lag 27 at 0.098. Shuffle maxima median 0.091, 95th 0.117; no lag above it. At lag 12, 134 of 300 shuffles at or above.
- LP1 clause starts (94 in 739 words), pairs d words apart for d = 8..16: 12, 7, 18, 11, 17, 12, 12, 11, 14; about 11.6 each if starts were placed at random.

Inference:
- Cicada's other messages show no step 12 and no standout lag at all. So step 12 is not a general habit of their writing. It appears in LP1's plaintext (T373, 0 of 200 shuffles) and in LP2 s1-s6, not in their messages or in s7-s9.
- LP1's clause starts are not paced at 12: d = 12 has 17, but d = 10 has 18; no clause cadence explains it.
- So T379's "authorial habit" is too broad: step 12 is a Liber Primus trait, found in LP1 and in LP2's first group. Whether LP1's is designed or chance (one text, 739 words) cannot be decided from LP1 alone. That LP2 s1-s6 shows the same step at the same lag keeps it worth a ledger line, labelled open.
- PARTIAL; T379 reading narrowed.

## T381 - LP1's step 12 up close: the pairs, the grid phase, every 12th word, the page layout

Question: in LP1's carrying texts (seg 0 WARNING, 1 WELCOME, 3 KOAN, 4 LOSS OF DIUINITY): (a) which word pairs 12 apart carry the peak; (b) whether long words (8+ runes) pile up at one residue mod 12 and whether that residue is the same across texts; (c) every 12th word written as a row, each row against the other 11; (d) whether 12 words matches the page layout. Script tests/T381/rows.py.

Measured:
- Lag 12 within each text: seg 0 0.218 (45 words), seg 1 0.107 (124), seg 3 0.183 (208), seg 4 0.202 (181).
- (a) Top pairs: seg 0 EXPERIENCE-MESSAGE, MESSAGE-SACRED; seg 1 ULTIMATELY-PILGRIMAGE, STRUGGLE-ULTIMATELY, NECESSARY-STRUGGLE, YOURSELF-INSTRUCTIAN; seg 3 REPLIED-UNREASONABLE, PROFESSOR-MERELY, MOMENT-ARBITRARY, PROFESSOR-MASTER; seg 4 PRESERUATIAN-DIUINITY, CIRCUMFERENCE-CONSUME, DIUINITY-CONSUMPTIAN, PRIMALITY-ATTACHED. No pair is the same word, and nothing repeats as a refrain.
- (b) 8+ rune words by residue from text start: seg 0 [0,0,0,0,1,0,0,0,1,1,0,0]; seg 1 [1,2,1,0,0,1,4,0,0,1,2,2]; seg 3 [1,1,0,1,0,0,1,0,1,2,1,2]; seg 4 [0,0,1,2,1,5,2,2,2,3,1,2]. After dropping the title words (2, 1, 2, 4), the fullest residue is 5 for seg 1 and 1 for seg 4, and seg 3 is flat. The texts share no residue.
- (c) Row mean word length, the highest against the other 11: seg 0 row 8 6.75 (others 2.0-5.75); seg 1 row 6 6.2 (3.09-4.82); seg 3 row 4 4.88 (2.76-4.65); seg 4 row 5 5.4 (3.4-4.53). Words with a prime gematria sum per row: 0-3, 0-3, 2-8, 0-6; no row stands out. The highest rows, as words:
  - seg 1 row 6: JOURNEY TRIP NECESSARY STRUGGLE ULTIMATELY PILGRIMAGE YOU WITHIN YOU THAT
  - seg 4 row 5: CIRCUMFERENCE CONSUME DECEPTIAN HAUE STRONG WORTH IF THEM ADHERENCE OR IS THE PRIMALITY ATTACHED OWN
  - seg 3 row 4: DECIDED DOOR ASCED NOT ARE THOUGHT WHAT YOU FINALLY SPECIES HERE REPLIED WHAT TO BUT TRAILED WELCOME
- (d) LP1 lines hold a median of 19-23 runes; pages 9-13 lines. Mean plaintext word length is 4.03 runes, so 12 words is about 48 runes, about 2.4 lines. Not a whole number of lines or a page fraction.

Inference:
- The peak is carried by unrelated long words that happen to sit 12 apart, with no fixed residue shared across texts and no layout tie.
- Reading only: in two texts the strongest row reads as a theme chain. WELCOME's row 6 opens JOURNEY, TRIP, NECESSARY, STRUGGLE, ULTIMATELY, PILGRIMAGE. LOSS's row 5 holds CIRCUMFERENCE, CONSUME, DECEPTIAN, ADHERENCE, PRIMALITY, ATTACHED, its key terms. Each is the top of 12 rows, picked after looking, and key terms are long words, so a long-word row will tend to collect them. Counted against the other 11 rows, nothing but mean length marks them.
- No sign of a designed 12-word grid in LP1. Step 12 there looks like long key words recurring at roughly a sentence-and-a-half spacing, on one 739-word text. It remains undecided whether that is design or chance.
- NULL for a grid; reading noted.

## T382 - Apostrophes and quote spans: distance in words

Question (ledger section 14): how far, in words, is each single tick (apostrophe) from the nearest quote span? Pairing and placement as in T359 (marks.csv, word after the mark). Control: 200 random word positions in the same section. Script tests/T382/apos.py.

Measured (word index; distance to the nearest quote span; random words in the section: median distance, draws within 11 words):
- img 21 line 7 (s2): word 242; 120; median 76.5, 19 of 200.
- img 38 line 1 (s4): word 1,159; 62; median 206.5, 6 of 200.
- img 52 line 3 (s7): word 1,912; 266; median 211, 0 of 200.
- img 58 line 9 (s8): word 2,265; 26; median 61, 60 of 200.
- Quote spans (word index): 362-366, 1,221-1,226, 2,178-2,180, 2,201-2,215, 2,291-2,304, 2,304-2,338, 2,802-2,816.

Inference:
- Neither s1-s6 apostrophe is within 11 words of a quote (120 and 62). So this does not point toward a local reorder. Four cases, so it does not point against it strongly either.
- The test also assumes the apostrophes started next to quotes in the plaintext, which is unknown. An apostrophe can sit in any word ("it's", "don't").
- NULL (not pointing).

## T383 - Do hermetic/esoteric texts carry LP's step 12? (2026-11-28 01:45 local)

Question (user, 27 Nov): do hermetic texts show LP's single word-length peak at 12 words? Structure only; no text used as key, pad or known plaintext. Texts (public domain, GitHub raw mirrors; Gutenberg/sacred-texts blocked): Kybalion 1908 (34,313 words), Corpus Hermeticum tr. Mead 1906 (31,566), Divine Pymander tr. Everard 1657 EEBO-TCP (46,326), Book of the Law (5,959; LP1's Crowley link is community-known), Emerald Tablet tr. Newton (230). Word length in runes (greedy Gematria Primus digraphs), letters as side check. Stat as T339/T373; 200 own-shuffles per text; consecutive windows of s1-s6 size (1,783) and LP1 size (739). Scripts tests/T383/hermetic.py, reach.py; log tests/T383/t383.log. Outside texts were asked for by the user, so the no-outside-baseline rule is set aside for this test only; each text is judged against its own shuffles.

Measured (runes):
- Whole texts, lag 12 / rank of 40 / top lag: Kybalion 0.021 / 2 / lag 3 (0.044); Mead 0.017 / 25 / lag 3 (0.047); Everard 0.014 / 12 / lag 3 (0.033); Book of the Law 0.009 / 14 / lag 3 (0.039), 45 of 200 shuffles reach its lag 12; Emerald Tablet 0.118 / 1 / lag 12, 11 of 200 shuffles reach it, below the shuffle-max 95th (0.207), and on letters lag 12 is 2nd (top lag 19).
- Long texts: every lag of ordered prose sits slightly above its shuffles (0.01-0.05); lag 3 is the top lag in all four, lag 12 is not.
- Windows of 1,783 words reaching s1-s6's 0.103: 0 of 19, 0 of 17, 0 of 25, 0 of 3 (maxima 0.067, 0.039, 0.066, 0.059). Windows of 739 words reaching LP1's 0.161: 0 of 46, 0 of 42, 0 of 62, 0 of 8 (maxima 0.152, 0.058, 0.108, 0.102). Lag 12 top lag in a 1,783 window: 2 of 19, 0, 0, 1 of 3, never above that window's shuffle-max 95th.

Inference:
- None of the hermetic texts has LP's step 12. Their lag-12 values are a tenth to a fifth of LP's, and no window of LP size reaches LP's values. The Emerald Tablet's lag-12 top is one 230-word text that its own shuffles reach 11 times in 200; too short to count.
- So step 12 is not a trait of hermetic prose in general (nor of Crowley's Book of the Law). It stays a Liber Primus trait (LP1 plaintext, LP2 s2-s4, s6). NULL.

## T388 - LP2 as a woven fabric (word-level weave orders in 12-word blocks)
Full report fabric-check/REPORT_T388_fabric_2026-12-04.md. 59 weave orders (plain, twill, satin, column, serpentine; blocks 2-12; all 12 starts) undone on s1-s6, scored by word-length lag 1. Planted weave in LP1 tiled to s1-s6 size: found 12 of 12 (-0.091, 0/300 random). LP2 s1-s6 best -0.037, 103 of 1,000 random orders reach it; halves pick different weaves. NULL; closed lane.
