# Decoded Liber Primus pages: catalogue, image by image (2026-09-28)

Scope: images 00–16 (LP1 plus the two title pages), 73 (AN END), 74 (PARABLE), and the hidden JPEG inside 05.
Source: rtkd/iddqd `liber-primus__images--full/NN.jpg`, 2400×3600 px, 400 dpi. Every image was looked at whole and in zoomed crops.
"Checked" = measured here (scripts in `scripts/`). "Inferred" = my reading. "Interpretation" = figurative reading, untestable as stated.
Earlier results are folded in with a pointer: forensics `../pdf-provenance/`, marks `../atomic/`, keys `../decryption-schema/`, dot geometry `../research-map/` (R15).

Transcription page p = image p+2 (page 0 = image 01). Text left margin x = 600 px (1.5 in) on every page.

---

## 0. Findings new in this pass (checked unless marked)

1. **The "hidden" JPEG in 05.jpg is the visible 05 page itself.** 05.jpg = J + reverse(J + H), where J is the visible JPEG (336,353 bytes) and H is 360 bytes of hex ASCII (the 1033 square in numbers). The reversed JPEG is byte-for-byte identical to J, so it decodes to the same pixels (max difference 0). The only new content is H. So the file is a mirror (palindrome) of itself with the numeric square in the middle.
2. **A three-dot mark is a comma.** Besides the word dot (1 dot) and the full stop (4 dots in a diamond), the pages carry a 3-dot mark (two dots stacked plus one dot beside them). The master transcription writes it as a word dot `-`, and the atomic dataset lists it as `cluster3` with no meaning. In solved text all 7 fall where English needs a comma: "BY LUCK, AND WE WILL" (11), "CONSUMPTION, PRESERVATION, AND ADHERENCE" (12, two), "PRIMALITY, AND THUS" (13), "WHAT THAT MEANT, THE MASTER SAID" (14), "NO VOICE IN YOUR HEAD, IS THE I" (15), "THE DEEP WEB, THERE EXISTS A PAGE" (73). **Unsolved LP2 has 5 more**: image 22 (page 20, line 4 end), 28 (page 26, line 10 end), 37 (page 35, line 6 start), 55 (page 53, line 1), 63 (page 61, line 4). These are clause boundaries: crib material for LP2. The two at line ends (22, 28) are the mirror variant (single dot on the left). This also corrects the atomic report: its "page 26 line 10 end is a clause mark" is a comma. Tile: `crops/commas.png`.
3. **Lines with fallback-font glyphs are taller.** Normal line pitch is 188 px (33.9 pt). Every line that carries a quote mark or a Latin digit is followed by a 224 px gap: 29 of 29 quote lines on images 06–09, 14, 15, plus the red list numerals on 10 and 11. Paragraph breaks add 56 px (244). So the typesetter grew the line box when it pulled a glyph from another font, which is what a word processor does (inferred). Run on all of LP2: every 224 px gap there is explained by a known quote mark or a digit, so **no unrecorded quote or digit hides in LP2** (checked negative).
4. **One cicada bitmap, used five times.** The side-view cicada (674×236 px, 39,304 black pixels) is the same bitmap on 09 (head left), 13 (mirrored, head right), 16 (head left), and on 15 twice, rotated 90° to head-up, one copy mirrored (IoU 0.999–1.000). The winged "logo" cicada on 05 looks like the same drawing as the large one on image 72 at 0.43× scale (by eye, not pixel-tested).
5. **The frames are digital mirror images.** Image 01's vine frame: left half = mirrored right half (IoU 0.982, no difference blob over 150 px). Images 10–13 (the two women): 0.953. Images 03–04 (tree arch): mirrored too (0.755 because of the soft sketch filter; the few difference blobs are line breaks). The tablet (06–09) and the lying man (14–16) are not symmetric.
6. **Repeated art is identical within each LP1 run:** 06 = 07 = 09 exactly (08 within JPEG noise), 14 = 15 = 16 exactly (the lying man), 03 ≈ 04, 11 ≈ 12 ≈ 13; 10 differs only by edge noise from its different encoder. So only one-off drawings could carry anything, as in LP2 (`../pdf-provenance/` §5).
7. **The Parable insect is a 96 dpi bitmap enlarged to 400 dpi without smoothing.** Its dots are 4×4, 4×5 and 5×5 px squares in the ratio a 400/96 = 4.167× nearest-neighbour enlargement predicts (observed 67/31/2 %, predicted 69/28/3 %). The source bitmap has about 2,030 black pixels (±2%). It is the only drawing in scope made this way.
8. **Corrections to the atomic dataset:** in the 05 square, "SHADOWS" is black, not red (only the titles SOME WISDOM and KNOW THIS are red there; no red pixel below y 2109). Drop caps on 09 (ᚹ), 10 (ᚦ) and the second one on 13 (ᚪ) are not flagged as drop caps in `runes.csv` (they are flagged red only). Image 12 line 4 starts with a full stop plus a word dot, `ᛏ⁘·ᚩᚱ` ("…BE RIGHT. OR WE FOLLOW REASON"), which the transcription records only as `-`; it is the only stop+dot pair in LP1 (one more in LP2, image 26 line 0).
9. **Environment artifact, not Cicada:** every JPEG saved in `/mnt/project-files` has gained a 5,771-byte C2PA "content credentials" segment (APP11, `urn:c2pa:…`) inserted by the project file store. The GitHub originals have none (05.jpg on GitHub = local file minus that segment, byte-exact). Any byte-level analysis must use fresh downloads or strip APP11 first.

---

## 1. Book-wide facts for these pages

- **Inks:** exactly three: white, black, and red #C00000 (192,0,0) (median of the red core on every page; stray coloured pixels are all within 6 px of red, i.e. JPEG fringe). The sketch artwork on 03–04, 06–16 adds greys. No other colour anywhere. Title pages 00, 02: pure black on white, anti-aliased.
- **Red is used for:** titles, the drop caps, section ornaments (most), the two list numerals "1" and "2" on 10–11, and the closing words FOR ALL IS SACRED on 01. Nothing else.
- **Drop caps (the cipher rune, not the plaintext):** 01 ᚱ (plain A, 550 px tall, the tallest), 03 ᚢ (W), 04 ᛒ (W, "WIDSOM"), 06 ᚹ (A), 09 ᚹ (A), 10 ᚦ (TH), 13 ᛋ (S) and ᚪ (A), 14 ᚪ (A), 16 ᚪ (A), 73 ᚫ (A), 74 ᛈ (P, 604×279 px, the largest). Standard size 148×495 px. Strip: `crops/dcs.png`.
- **Marks:** word dot (1 dot), comma (3 dots, new above), full stop (4-dot diamond), section ornaments: 11-dot (LP1: after titles and at segment ends), 10-dot (only around list items CONSUMPTION / PRESERVATION / ADHERENCE on 10–12 and before the hash on 73), 13-dot (LP2 style: on 73 and 74), and one unique **23-dot** ornament that closes the Parable, the last mark of the book. Quote marks and one apostrophe (I DON'T) in the koans come from a fallback font.
- **Ornament colour:** red after every title; at paragraph/segment ends mostly red, but **black** four times: 04 after EMERGE and after HOLY, 05 after ENCRYPTED, 09 after EACH DAY (lead: no rule found).
- **Line pitch:** 188.3 px on every page except **01 (A Warning), 216.7 px** (39.0 pt), a separate layout.
- **Numerals and hex** use a geometric sans (Futura-like, inferred) that is anti-aliased, unlike the hard-edged runes.
- **Encoders** (`../pdf-provenance/` §2): 00, 01, 02, 13 OutGuess at Q100 and 03, 08, 10, 11, 12 at Q75 (the OutGuess carriers); 04–07, 09, 14–16 and the 05 copy are the render+optimize family; 73–74 are LP2 renders with the Artifex sRGB profile.

---

## 2. Per image

### 00 — title "Liber Primus"
- Text: "Liber Primus", Latin script, one line, black, anti-aliased sans (Futura-like, inferred). Band y 643–772, x 612–1394: **left-aligned at the text margin** (x≈600), not centred. The two i-dots are its only round marks.
- Nothing else on the page. OutGuess carrier (Q100) of the 2,899-byte signed message (`../pdf-provenance/`).
- Lead: 00 is left-aligned while 02 is centred.

### 01 — A WARNING (page 0, Atbash)
- Decoded: "A WARNING. BELIEVE NOTHING FROM THIS BOOK, EXCEPT WHAT YOU KNOW TO BE TRUE. TEST THE KNOWLEDGE. FIND YOUR TRUTH. EXPERIENCE YOUR DEATH. DO NOT EDIT OR CHANGE THIS BOOK OR THE MESSAGE CONTAINED WITHIN, EITHER THE WORDS OR THEIR NUMBERS. FOR ALL IS SACRED." 184 runes, 9 lines, pitch 216.7 px (unique).
- Red: drop cap ᚱ, title A WARNING, and the last words FOR ALL IS SACRED (end of line 7 and line 8). Ornaments: red 11-dot after the title and at the end. 8 full stops, 33 word dots.
- Drawing: a vine frame, left half the exact mirror of the right. Each side: one stem with spiral tendrils; 2 four-petal "flowers" (4 diamond petals round an open centre); 2 bud clusters of small circles (upper ~5, lower ~6 circles); 1 pointed bud; 1 cicada climbing upward with its head toward the top, facing the text (the two cicadas are mirror images, 250×727 px, a different drawing from the later cicadas). Top and bottom centre: an ornament of two scrolls with a solid dot surrounded by 4 diamond petals (one up, one down, two sideways) on a small star-shaped knot; the bottom ornament is the top one turned upside down with changes (IoU 0.78).
- Interpretation: the four petals around a dot read as a cross/compass figure; the cicada climbs, as in "the instar emerges".

### 02 — title "Chapter 1 / Intus"
- Text: "Chapter 1" (y 643–811) and "Intus" (y 1099–1217), same sans, black, **centred** (x centres 1182 and 1202).
- "Intus" = Latin "within" (matches "journey deep within", "going within" in the Welcome). No other chapter title exists in the book. OutGuess carrier (Q100).

### 03 — WELCOME, first page (page 1, Vigenère DIVINITY)
- Decoded: "WELCOME. WELCOME PILGRIM TO THE GREAT JOURNEY TOWARD THE END OF ALL THINGS. IT IS NOT AN EASY TRIP, BUT FOR THOSE WHO FIND THEIR WAY HERE IT IS A NECESSARY ONE. ALONG THE WAY YOU WILL FIND AN END TO ALL STRUGGLE AND SUFFERING, YOUR INNOCENCE, YOUR ILLUSIONS, YOUR CERTAINTY, AND YOUR REALITY. ULTIMATELY, YOU WILL DISCOVER AN END TO SELF" (12 lines). Literal-F rule and key: `../decryption-schema/`.
- Red: drop cap ᚢ, title WELCOME; red 11-dot ornament after it. 3 full stops, 68 word dots.
- Drawing: two mirrored trees forming an arch. Crowns of lance-shaped leaves meet at top centre in an interlaced knot of leaves; trunks run down both sides with single leaves, a small knot on each trunk, and end at the bottom in closed, rounded loops that curl inward under the text. Soft grey halo lines: a sketch/edge filter over a drawing (inferred). A tick-like leaf tip at the top edge was read by the mark detector as an apostrophe; it is art.

### 04 — WELCOME end, SOME WISDOM, AN INSTRUCTION (page 2)
- Decoded: "…IT IS THROUGH THIS PILGRIMAGE THAT WE SHAPE OURSELVES AND OUR REALITIES. JOURNEY DEEP WITHIN AND YOU WILL ARRIVE OUTSIDE. LIKE THE INSTAR, IT IS ONLY THROUGH GOING WITHIN THAT WE MAY EMERGE." then "WISDOM" (spelt **WIDSOM**, a real typo in the plaintext) "YOU ARE A BEING UNTO YOURSELF. YOU ARE A LAW UNTO YOURSELF. EACH INTELLIGENCE IS HOLY. FOR ALL THAT LIVES IS HOLY." then one small red line: "AN INSTRUCTION: COMMAND YOUR OWN SELF".
- The last line is set in a **smaller font, all red, centred** below the text (x 820–1620, y ≈2950–3000), with 11-dot ornaments at both ends. It is the only small-type line in scope.
- Red: drop cap ᛒ, title WIDSOM, red ornament after it. Black 11-dot ornaments after EMERGE and after HOLY.
- Drawing: identical to 03.

### 05 — SOME WISDOM + KNOW THIS square (page 3, plaintext)
- Decoded: "SOME WISDOM. THE PRIMES ARE SACRED. THE TOTIENT FUNCTION IS SACRED. ALL THINGS SHOULD BE ENCRYPTED." then "KNOW THIS" and a 5×5 square.
- Red: title SOME WISDOM and its ornament; KNOW THIS and its ornament. Black ornament after ENCRYPTED. No drop cap (the only LP1 section opening without one).
- Drawing: the Cicada 3301 "logo" cicada, wings spread, seen from above, centred between text and square (480×169 px, y 1605–1773). One leg stroke hangs lower on the left.
- Square (black): 272 138 SHADOWS 131 151 / AETHEREAL BUFFERS VOID CARNAL 18 / 226 OBSCURA FORM 245 MOBIUS / 18 ANALOG VOID MOURNFUL AETHEREAL / 151 131 CABAL 138 272. Words are in a narrow rune font sized to the cell; each word's prime sum is the missing number, and the square sums to 1033 (`../decryption-schema/results/squares.txt`). The square is point-symmetric (row 5 = row 1 reversed, etc.).
- File: trailer = reverse(this JPEG + hex square); see finding 1. Hex text decodes to `272 138 341 131 151 / 366 199 130 320 18 / 226 245 91 245 226 / 18 320 130 199 366 / 151 131 341 138 272`.
- Lead: the file mirrors itself around the hex, and the square mirrors itself around its centre. Interpretation: "as within, so without" is shown twice.

### 06 — A KOAN, page 1 (page 4, Atbash+3)
- Decoded: "A KOAN. A MAN DECIDED TO GO AND STUDY WITH A MASTER. HE WENT TO THE DOOR OF THE MASTER. "WHO ARE YOU, WHO WISHES TO STUDY HERE?" ASKED THE MASTER. THE STUDENT TOLD THE MASTER HIS NAME. "THAT IS NOT WHO YOU ARE, THAT IS ONLY WHAT YOU ARE CALLED. WHO ARE YOU, WHO WISHES TO STUDY HERE?" HE ASKED AGAIN." (runes carry no ?, the punctuation is mine for reading).
- Red: drop cap ᚹ, title A KOAN, ornament. 4 pairs of quote marks (8 ticks), 5 full stops.
- Drawing: a stone stele/tablet. Top: the bust of a bearded old man with long hair and closed or shadowed eyes rises from a triangular pediment; on the pediment two spirals, one each side of him, and on the right a small zigzag of three peaks (like "ᴧᴧᴧ", a water or mountain sign, or the letter M). The text sits in the tablet's rectangular face; the tablet stands on a plinth with a wavy lower edge and a grey stone texture (one unreadable letter-like scratch in the texture, x≈1080 y≈3300, logged as texture). Sketch filter style.
- Interpretation: the sage is the koan's Master.

### 07 — A KOAN, page 2 (page 5)
- Decoded: "…THE MAN THOUGHT FOR A MOMENT AND REPLIED, "I AM A PROFESSOR." "THAT IS WHAT YOU DO, NOT WHO YOU ARE," REPLIED THE MASTER. "WHO ARE YOU, WHO WISHES TO STUDY HERE?" CONFUSED, THE MAN THOUGHT SOME MORE. FINALLY, HE ANSWERED, "I AM A HUMAN BEING." "THAT IS ONLY YOUR SPECIES, NOT WHO YOU ARE. WH…"
- No red. 18 quote ticks (the densest page), 7 full stops. Art identical to 06.

### 08 — A KOAN, page 3 (page 6)
- Decoded: "…O ARE YOU, WHO WISHES TO STUDY HERE?" ASKED THE MASTER AGAIN. AFTER A MOMENT OF THOUGHT, THE PROFESSOR REPLIED, "I AM A CONSCIOUSNESS INHABITING AN ARBITRARY BODY." "THAT IS MERELY WHAT YOU ARE, NOT WHO YOU ARE. WHO ARE YOU, WHO WISHES TO STUDY HERE?" THE MAN WAS GETTING IRRITATED. "I AM," HE STARTED…"
- No red. 14 ticks, 5 full stops. Art identical to 06 (within JPEG noise; this page is an OutGuess Q75 carrier, "For those who have fallen behind").

### 09 — A KOAN end + AN INSTRUCTION (page 7)
- Decoded: "…BUT HE COULD NOT THINK OF ANYTHING ELSE TO SAY, SO HE TRAILED OFF. AFTER A LONG PAUSE, THE MASTER REPLIED, "THEN YOU ARE WELCOME TO COME STUDY."" then "AN INSTRUCTION: DO FOUR UNREASONABLE THINGS EACH DAY."
- Red: the ornament right after the closing quote (end of the koan), drop cap ᚹ, title AN INSTRUCTION and its ornament. Black ornament at the end (EACH DAY).
- Drawing: tablet as 06, plus the side-view cicada, head to the left, between the two texts (finding 4).

### 10 — THE LOSS OF DIVINITY, page 1 (page 8, plaintext)
- Decoded: "THE LOSS OF DIVINITY. THE CIRCUMFERENCE PRACTICES THREE BEHAVIORS WHICH CAUSE THE LOSS OF DIVINITY." "CONSUMPTION. WE CONSUME TOO MUCH BECAUSE WE BELIEVE (spelt BELEIUE, a plaintext typo) THE FOLLOWING TWO ERRORS WITHIN THE DECEPTION: 1 WE DO NOT HAVE ENOUGH, OR THERE IS NOT ENOUGH."
- Red: drop cap ᚦ, title THE LOSS OF DIVINITY and 11-dot ornament, CONSUMPTION framed by red **10-dot** ornaments on both sides, and a red numeral "1" (fallback-font digit; its line is 36 px taller).
- Layout: list item lines indented to x≈800–820.
- Drawing: two tall standing nude women seen side-on, mirror images of each other, forming the left and right frame; long hair sweeps up over their heads and curls toward the centre top like two horns or a lyre; eyes closed; the body shading is soft. Bottom centre, between their feet, a pointed oval (vesica/almond or flame shape) with crossed tips, cradled by curved lines. A rectangular black frame holds the text.
- Interpretation: the oval between two mirrored women reads as a yonic or vesica piscis sign, and the whole as a birth/threshold image; the pair may stand for the mirrored "circumference" the text criticises. These are readings, not tests.

### 11 — THE LOSS OF DIVINITY, page 2 (page 9)
- Decoded: "2 WE HAVE WHAT WE HAVE NOW BY LUCK, AND WE WILL NOT BE STRONG ENOUGH LATER TO OBTAIN WHAT WE NEED. MOST THINGS ARE NOT WORTH CONSUMING." "PRESERVATION. WE PRESERVE THINGS BECAUSE WE BELIEVE WE ARE WEAK. IF WE LOSE THEM WE WILL NOT BE STRONG ENOUGH TO GAIN THEM AGAIN. THIS IS THE DECEPTION."
- Red: numeral "2", 10-dot ornament after CONSUMING, PRESERVATION between two 10-dot ornaments. One **comma** (BY LUCK,). Art identical to 10. OutGuess carrier.

### 12 — THE LOSS OF DIVINITY, page 3 (page 10)
- Decoded: "MOST THINGS ARE NOT WORTH PRESERVING." "ADHERENCE. WE FOLLOW DOGMA SO THAT WE CAN BELONG AND BE RIGHT. OR WE FOLLOW REASON SO WE CAN BELONG AND BE RIGHT. THERE IS NOTHING TO BE RIGHT ABOUT. TO BELONG IS DEATH. IT IS THE BEHAVIORS OF CONSUMPTION, PRESERVATION, AND ADHEREN…"
- Red: 10-dot after PRESERVING, ADHERENCE between two 10-dot, 10-dot after DEATH. Two **commas**. The full stop + word dot at the start of line 4 (finding 8) and the full stop after ABOUT (already in `../atomic/`) are both missing from the transcription. Art identical to 10.

### 13 — LOSS OF DIVINITY end, SOME WISDOM, AN INSTRUCTION (page 11)
- Decoded: "…CE THAT HAVE US LOSE OUR PRIMALITY, AND THUS OUR DIVINITY." "SOME WISDOM. AMASS GREAT WEALTH. NEVER BECOME ATTACHED TO WHAT YOU OWN. BE PREPARED TO DESTROY ALL THAT YOU OWN." "AN INSTRUCTION: PROGRAM YOUR MIND. PROGRAM REALITY."
- Red: 11-dot after DIVINITY, drop cap ᛋ + SOME WISDOM + ornament, ornament after YOU OWN, drop cap ᚪ + AN INSTRUCTION + ornament, ornament at the end. The only page with two drop caps. One comma.
- Drawing: frame as 10, plus the side-view cicada mirrored (head right) under the first paragraph. OutGuess carrier (Q100).

### 14 — A KOAN (the I), page 1 (page 12, Vigenère FIRFUMFERENFE)
- Decoded: "A KOAN. DURING A LESSON, THE MASTER EXPLAINED THE I. "THE I IS THE VOICE OF THE CIRCUMFERENCE," HE SAID. WHEN ASKED BY A STUDENT TO EXPLAIN WHAT THAT MEANT, THE MASTER SAID, "IT IS A VOICE INSIDE YOUR HEAD." "I DON'T HAVE A VOICE IN MY HEAD," THOUGHT THE STUDENT, AND HE RAISED HIS HAND TO TELL THE MASTER. THE MASTER STOP…"
- Red: drop cap ᚪ, title, ornament. 12 quote ticks plus the one apostrophe of LP1 (DON'T, `ᛁ·ᚱᚹᚾ'ᛒ`). One comma.
- Drawing: along the bottom edge, a man lying on his back, head to the left, face up, arms along his body, legs straight; his feet are cut off by the right edge of the page. Sketch filter style.
- Interpretation: a corpse or a sleeper; ties to "EXPERIENCE YOUR DEATH" (01) and to lying meditation.

### 15 — A KOAN (the I), page 2 (page 13)
- Decoded: "…PED THE STUDENT AND SAID, "THE VOICE THAT JUST SAID YOU HAVE NO VOICE IN YOUR HEAD, IS THE I." AND THE STUDENTS WERE ENLIGHTENED."
- Red: one ornament at the end (the only red on the page). 4 text ticks, one comma.
- Drawing: the lying man (identical to 14) and two upright cicadas side by side, heads up, mirror images: the side-view bitmap turned 90° (finding 4). Their antennae were read as ticks by the mark detector.
- Interpretation: two mirror cicadas over the body, after "the voice … is the I": the self and its reflection.

### 16 — AN INSTRUCTION + KNOW THIS square (page 14, plaintext)
- Decoded: "AN INSTRUCTION: QUESTION ALL THINGS. DISCOVER TRUTH INSIDE YOURSELF. FOLLOW YOUR TRUTH. IMPOSE NOTHING ON OTHERS." "KNOW THIS:" and a 5×5 square of numbers: 434 1311 312 278 966 / 204 812 934 280 1071 / 626 620 809 620 626 / 1071 280 934 812 204 / 966 278 312 1311 434 (every row, column and diagonal = 3301; point-symmetric; centre 809).
- Red: drop cap ᚪ, title and ornament, ornament after OTHERS, KNOW THIS and ornament. Numbers black, all digits (no words, unlike 05).
- Drawing: side-view cicada (head left) between text and square; the lying man at the bottom (identical to 14).
- Lead: 05 and 16 are the two KNOW THIS pages; both place a cicada between text and square; 05 uses the winged logo, 16 the side view.

### 73 — AN END (page 71, totient stream)
- Decoded: "AN END. WITHIN THE DEEP WEB, THERE EXISTS A PAGE THAT HASHES TO:" + 128 hex digits in 5 lines (26, 25, 25, 27, 25 characters) + "IT IS THE DUTY OF EVERY PILGRIM TO SEEK OUT THIS PAGE."
- Hex: 36367763ab73783c7af284446c59466b4cd653239a311cb7116d4618dee09a8425893dc7500b464fdaf1672d7bef5e891c6e2274568926a49fb4f45132c2a8b4 (black, the numeral sans font).
- Red: drop cap ᚫ, title AN END, 13-dot ornament, **10-dot** ornament before the hash (the list/data ornament), 13-dot at the end. One comma (DEEP WEB,).
- Drawing: five solid black dots, 69–70 px across, below the text: centres (1104,2448), (874,2518), (922,2709), (1409,2748), (1605,2687). They are not on a circle (residuals up to 97 px); they form two close pairs (197 and 205 px apart) and a lone top dot. They are the **left–right mirror of the five dots on image 24** (LP2 page 7), mirror axis x = 1201 (page centre), moved up 419 px; image 40 has the top–bottom mirror (`../research-map/` R15). The literal F sits at index 56 of this page, which is LP2 page 56 (`../decryption-schema/`).

### 74 — PARABLE (page 72, plaintext)
- Decoded: "PARABLE. LIKE THE INSTAR TUNNELING TO THE SURFACE, WE MUST SHED OUR OWN CIRCUMFERENCES. FIND THE DIVINITY WITHIN AND EMERGE."
- Layout: text starts lower than every other page (first baseline y 974 instead of 730); the drop cap ᛈ is the largest in the book (604×279 px) and spans three lines; lines 1–3 indented to x 890.
- Red: drop cap, title PARABLE and 13-dot ornament; the closing ornament is the **unique 23-dot grid** (5 columns × 9 rows, rows of 3 and 2 dots alternating), the last mark in the book.
- Drawing: a winged insect drawn only in scattered dots (stipple): four spread wings, two long antennae or front legs raised in a V, a dense vertical body, and three long tail filaments hanging down. Three tails suggest a mayfly (inferred; LP2 has mayflies on images 41/43). No colour. Made from a 96 dpi bitmap (finding 7).
- Interpretation: the insect dissolving into dots fits "shed our own circumferences … and emerge"; a mayfly lives one day as an adult after a long larval life, like the cicada.

### 72 (context only; unsolved LP2 page 70)
- Its art sits next to AN END: vine stems on both sides with seed-dot clusters, a pale grey tree in the centre, and the winged logo cicada at the bottom (the same drawing as 05, 2.3× larger).

---

## 3. Leads logged (none tested; the user's standing view is that everything is intended)

- L1 LP2 commas at images 22, 28, 37, 55, 63: clause boundaries for crib tests (hand to Mathematical analysis).
- L2 05.jpg is self-mirrored around a numeric core; the squares are point-symmetric; the frames are mirror images; the five dots are mirrored across pages. Mirror/reversal is the book's most repeated visual operation.
- L3 black vs red ornaments (04 ×2, 05, 09) have no rule found.
- L4 title page 00 left-aligned, 02 centred.
- L5 01 has its own line pitch (216.7 px) and a taller drop cap.
- L6 the Parable insect is ~2,030 source pixels; the only low-resolution bitmap in scope.
- L7 plaintext typos WIDSOM (04) and BELEIUE (10) are in the runes themselves.
- L8 counts on 01's frame: 2 cicadas, 4 flowers of 4 petals, 4 bud clusters, 2 end ornaments with a centre dot and 4 petals.

## 4. Files

- `lines_by_image.json`: every line of every image in scope with rune count, baseline y, x start, transcription, plaintext, red words, drop cap.
- `scripts/`: crop.py (crops), sym.py and mir.py (mirror tests), rep.py (repeat-art diffs), cic.py (cicada matching). The dot, stipple, comma and line-gap measurements are inline in this session and summarised above.
- `crops/`: drop caps, the comma tiles, 01 top, 06 sage, 10 figure, 14 lying man, 73 dots, 74 insect, 05 cicada.
