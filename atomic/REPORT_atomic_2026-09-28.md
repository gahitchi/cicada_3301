# Liber Primus, atom by atom (2026-09-28)

Method: first list every smallest element of the book, then check each one against the page images,
then describe the whole, and only then look for patterns. Data and schema: `README.md` in this folder. Page numbers are transcription pages (0–72); LP2 page = page − 15; image file = page + 2 (page 0 is image 01).
"Checked" means measured here; "inferred" means a reading of the measurements.

## 1. The atoms

| Atom | Count | Where it comes from |
|---|---|---|
| Rune (29 letters of the Gematria Primus) | 15,933 (LP1 2,797, LP2 13,136, of which 12,956 unsolved) | transcription, each one located in the images |
| Word dot | 3,644 in the transcription, 3,526 found in the images | `-` |
| Clause mark (four dots in a diamond) | 198 found in the images | `.` |
| Section ornament (dot grid, mostly red) | 70 | **also written `.`** in the transcription |
| Quotation mark (pair of ticks) | 43 (LP1 29, LP2 14) | **not in the transcription** |
| Apostrophe (single tick) | 7 (LP1 3, LP2 4) | **not in the transcription** |
| Red rune (titles and emphasis) | see `derived/lp2_red_spans.json` | colour, not in the transcription |
| Drop cap (large red initial) | 22 | colour and size, not in the transcription |
| Digit / Latin letter | 572 / 252 | the number squares, the base-60 block, the hex lines |
| Artwork dots (20–30 px round) | 144 | the known five-dot groups |
| Line, page, paragraph, segment | 797 lines, 73 pages (+2 untranscribed title pages), 33 `&`, 18 `$` | layout |

## 2. How faithful the transcription is (checked)

- Each glyph was located by forced alignment: the rune font has fixed advances, measured here to 0.44 px RMS
  (`glyph_metrics.json`). A template for every rune was averaged from 425 lines that match exactly.
- **19,381 of 19,464 located characters match their template best.**
- **Every one of the 13,136 LP2 runes was located, and no LP2 rune misreading was found.** The 41 mismatches, all checked by eye:
  31 are ornaments that the transcription writes as `.`; 3 are lost sync next to an apostrophe (e.g. page 36 `ᚫᚩ'ᚣ`);
  4 are LP1 frame or drop-cap edges; and **3 are real punctuation errors in the transcription**:
  - page 26 (LP2 p11), end of line 10: the image has a clause mark, the transcription a word dot (`ᛟᚾᛚ-` should be `ᛟᚾᛚ.`);
  - page 52 (LP2 p37), end of line 3: the transcription has `.` after `ᚠᛒ`, the image has no mark (end of list item 2);
  - page 10 (LP1), end of line 6: clause mark in the image, word dot in the transcription ("RIGHT ABOUT." in the plaintext).
- 111 LP1 runes were not located: the "Some Wisdom" number square (page 3) and some framed lines use a smaller font. They are all in solved text.
- **Glyph shapes carry nothing hidden:** every instance of a rune matches the same template (99th percentile distance ≤ 0.12,
  and the few outliers sit next to ornaments, apostrophes or red text). Spacing carries nothing either: 99% of glyph-to-glyph
  gaps equal the fixed advance within ±1 px, which is just subpixel rounding.

## 3. What the transcription drops (checked)

1. **The `.` symbol hides two different atoms:** the small four-dot clause mark, and a large dot-grid ornament. There are three
   ornament types, and they are used by function:
   - 11-dot ornament (LP1): after titles ("A WARNING", "WELCOME", "SOME WISDOM", "A KOAN", "AN INSTRUCTION") and at paragraph and segment ends.
   - 13-dot ornament (LP2): the same jobs in LP2 (after red headings, at `&` and `$`).
   - 10-dot ornament: **only in enumerations and data blocks.** In LP1 it marks the list "consumption / preservation / adherence"
     on pages 8–10. In LP2 it appears before the numbered list "1-" on page 51 (LP2 p36), on page 53 (LP2 p38),
     before the base-60 number block (page 64) and before the hex lines of AN END (page 71).
2. **Apostrophes and quotation marks.** LP2 has 4 apostrophes and 14 quotation marks (7 quoted passages). The transcription has none of them.
   - Apostrophe words (rune shapes, X = one rune): `ᛗᛉᛁ'ᚹ` (XXX'X, p19), `ᚫᚩ'ᚣ` (XX'X, p36), `ᛈᛖ'ᛏ` (XX'X, p50), `ᛉᛚᛄ'ᚳ` (XXX'X, p56).
   - Quoted passages (runes / words): p21→22 18/4, p37 19/5, p55 12/2, p55 58/14, p57 68/13, p57→58 160/34, p68 70/14.
     Where two quotes meet they read `…" ⁘ "…`: a close quote, a clause mark, an open quote, as in LP1's koan dialogue.
   - Positions and contexts: `derived/quotes.json`.
   - The image-forensics thread found the same 4 apostrophes and 14 quote marks independently (`../pdf-provenance/REPORT_images_only_2026-09-28.md`), so this count is confirmed twice.
3. **Colour.** Red runes mark titles and emphasis. In LP1 the red words are exactly the titles and key terms
   (A WARNING, WELCOME, SOME WISDOM, SHADOWS, A KOAN, AN INSTRUCTION, THE LOSS OF DIVINITY, CONSUMPTION, PRESERVATION, ADHERENCE, KNOW THIS, AN END, PARABLE).
   In unsolved LP2 there are 16 red headings; their word lengths are:
   p15 (8,5) · p18 (2,11,3) and (3) · p21 (4,1,4,2) · p22 (2,4,3,2,3) · p23 (4,8) · p30 (4,5) and (4,2,5) · p38 (2,6,3,5) · p42 (3,12,4) · p48 (2,8) and (3,5) · p54 (3) · p55 (3,5) · p68 (a 17-word red passage) · p69 (1,8).
   The first number of a heading is a word whose first rune is the red drop cap.

## 4. The whole book, from the atoms

- One typographic grammar runs through both books: red heading, ornament, body text with word dots and clause marks,
  ornament at paragraph and segment ends, drop caps opening sections, quotes around speech. LP2 follows LP1's grammar
  exactly, but with its own ornament glyph (13 dots instead of 11), which fits the separate LP1 and LP2 rendering batches found by the PDF-provenance thread.
- Layout: a fixed 1.5 in left margin, 12 lines of about 270 runes on a plain LP2 page, fixed advances, greedy wrap that breaks words across lines.
  Line starts and ends carry no choice by the author (already shown in `../pdf-provenance/`).
- Segments (runes): LP1 184, 515, 157, 778, 755, 319, 89; LP2 729, 1145, 1729, 9 (the page-15 number header), 1894, 1021, 1524, 1589, 3316, then 85 (AN END) and 95 (PARABLE).

## 5. Patterns that come out of the atoms

These are observations, not decryptions. None reopens a closed lane: no key, seed or statistic was tested here.

1. **LP2 is a structured document like LP1, not a uniform stream.** It has headings, a numbered list of five items (p51–53),
   dialogue or citations in quotes, contractions, and data blocks marked with the list ornament. (Checked.)
2. **The 10-dot ornament ties LP2's list to LP1's "Loss of Divinity" list.** In LP1 that ornament marks the three behaviours
   and the lines that follow start with "WE" (`ᚹᛖ`). In LP2 it opens the "1-…5-" list. (Checked position; the meaning is inferred.)
3. **Four contractions and seven quoted passages are fixed, key-free anchors in the unsolved text.** With LP2 spelled letter by letter
   (checkpoint v9, E3), the shapes XX'X and XXX'X admit only a short English list (for example IT'S, HE'S, WE'D; DON'T, CAN'T, WON'T, ISN'T, LET'S).
   This is crib material for the Mathematical analysis thread. (Shapes checked, word lists inferred.)
4. **Red headings in LP2 can be compared with LP1 titles by shape.** For example (1,8) on p69 has the shape of "A" + one word,
   as "A KOAN" and "A WARNING" do in LP1. (Inferred; untested.)
5. **No hidden channel in the glyphs or their spacing.** (Checked, section 2.)

## 6. Limits

- Ornament dot counts were read automatically; a few ornaments touch neighbouring glyphs and read one or two dots off.
  The three types were confirmed by eye on 17 examples.
- Quote pairing in LP1 is incomplete (some LP1 ticks sit inside the artwork frames); LP2 pairing is complete and checked by eye.
- The number blocks were counted, not template-checked.
