# Every page of Liber Primus, read twice (30 Dec 2026)

Asked by the owner: "read each page of LP and read it both as interested reader and as book analyst." All 75 images (img 0-74) were looked at again for this, with close-ups where something drew the eye.

- **R** = interested reader: what the page says or evokes. For LP1 and the two end pages this rests on the solved text. For LP2 the words are unknown, so R is a reading of what is visible and is **interpretation throughout**.
- **A** = book analyst: design choices, structure, what stands out. Counts are raw and come from the `atomic/` dataset (`page_facts.txt` here, made by `scripts/page_facts.py`) or were measured on the image; items marked *(known)* were already in earlier project reports.
- Numbering: img n is the image file. LP2 page n (community) = img n+17. "Stops" are four-dot sentence marks.
- No key was tried and nothing here decrypts LP2.

## What stood out

1. **The cuneiform on img 50-56 is two numbers: 1033 above, 3301 below.** Read as Babylonian base-60 numerals, the top row is one ten and seven ones, then one ten and three ones: 17, 13 = 17 x 60 + 13 = **1033**. The bottom row is five tens and five ones, then one: 55, 1 = 55 x 60 + 1 = **3301**. This reading was already public (a copied outside repository, Sovi11/kryptos-k4-cryptanalysis, states it, and it calls the pair a signature). Our own reports only ever said "cuneiform-like signs", so this corrects the project. Consequences:
   - LP2 *does* contain the 1033 / 3301 pair. `connected/PRIMES_map` (G4) and `cicada-official/ISO_PATTERNS` said it did not. Both looked only at digits.
   - LP1 gives the same two numbers in the same order: the img 5 square sums to 1033, the img 16 square to 3301.
   - It bears on the open ledger question "why base-60 and not hex". Section 7 writes Cicada's own numbers in the old base-60 script on 7 pages; section 8, straight after, prints a 256-value block in base 60. As a reader I take the first as the legend for the second: *numbers here are counted in sixties* (interpretation). It explains the notation; it says nothing about what the 256 values are for.
2. **The bare trees of section 3 change sides on every page.** Left on img 25, 27, 29, 31, right on img 26, 28, 30, with no ink on the other side (measured). Every other frame in the book is the same on each page of its run. That is what a designer does for facing pages. If img 0 is a right-hand page, as a book's first page is, the trees stand on the outer margins, and AN END and PARABLE face each other. Inferred from one section only: LP2 was also released with its own numbering from 0, which would put the trees on the inner margins. A plain left-right alternation without spreads fits too.
3. **The same figures lose substance as the book goes on.** The tree is a blurred black mass on img 49 and only a pale outline on img 72. The three-tailed insect is grey and soft on img 41-43 and only scattered dots on img 74. The shared drawings are *(known)*; read in order, both go from body to trace. The last words of the book are "shed our own circumferences ... and emerge" (interpretation).
4. **LP1 teaches the page types that LP2 uses.** Closing red words: img 1 ("for all is sacred") and img 70. A centred red line between ornaments: img 4 ("An instruction: command your own self") and img 24, 32. Numbered lists with small ornaments: img 10-11 and img 53-55. Dialogue in quotes: img 6-9 and img 57-60. A titled number square: img 5, 16 and img 32. A reader who has finished LP1 can say what *kind* of page nearly every special LP2 page is, without reading a word of it. The kinds are inferred from form.
5. **No long word ever comes back.** LP2 has 1,645 words of four runes or more and all 1,645 are different as written. In LP1 the 335 such words are only 255 different ones as written, and 194 in plaintext. This follows from the kind of cipher already established. For a reader it is the strongest difference between the halves: LP1 can be felt to repeat itself even before it is solved, LP2 never does. (Rechecked: no single word of four or more runes repeats. One **two-word phrase** does, ᛞᛄᚢ·ᛒᛖᛁ, "DJU BEI", 3 + 3 runes with a word dot between them on both pages: img 44, second line, and img 72, the last two words of the unsolved text; stream positions 6,555 and 12,950, 6,395 apart. It is the only repeated two-word phrase and the only repeated run of six runes *(known, T82: probably chance)*.)
6. **The book is quiet in the middle and speaks at the edges.** Sections 4 and 6 have 10 pages (img 33-38, 45-48) with no drawing, no red and no frame at all. Every other LP2 page carries at least one of these.

---

# LP1

**img 0, title "Liber Primus".** R: "First Book". It promises others that never came. A: Latin letters, black, no ornament, left at the text margin while the next title page is centred *(known)*. The author names the book and nothing else: no signature, no date.

**img 1, A WARNING.** R: "Believe nothing from this book except what you know to be true ... Experience your death ... for all is sacred." A book that opens by disowning its own authority, and then forbids you to change a letter. Trust yourself, but do not touch the text. A: The page most fully framed; vines, two climbing cicadas, matching ornaments top and bottom. It has its own line spacing *(known)*. Title and last words are red, so the reader sees "A warning" and "for all is sacred" first. "The words or their numbers" is the first hint that words have numbers.

**img 2, "Chapter 1, Intus".** R: "Within." The direction of travel in one word. A: The only chapter heading in the book; there is no chapter 2 anywhere. "Chapter 1" either covers everything or marks the book as unfinished.

**img 3, WELCOME.** R: "Welcome, pilgrim, to the great journey toward the end of all things." The tone turns from stern to hospitable, then lists what you will lose: innocence, illusions, certainty, reality, at last the self. A: Two mirrored trees form an arch, so the page is drawn as a gate, and the text stands in the opening. Word shape and picture agree.

**img 4, end of WELCOME, WISDOM, an instruction.** R: "Journey deep within and you will arrive outside. Like the instar, it is only through going within that we may emerge." This is the sentence the last page answers. Then "you are a law unto yourself", and the small command "command your own self". A: Three texts on one page. The last is small, red, centred, with ornaments at both ends: a whisper set like a footnote. It is the model for the centred red lines in LP2. The heading is misspelt WIDSOM *(known)*.

**img 5, SOME WISDOM and KNOW THIS.** R: "The primes are sacred. The totient function is sacred. All things should be encrypted." A creed of three lines, then a square where words and numbers trade places: shadows, void, carnal, mournful, cabal. A: The first page with no frame. The winged cicada separates creed from square like a seal. The square sums to 1033 and reads the same turned upside down *(known)*. The totient sentence turned out to be a literal instruction, since AN END is solved with it.

**img 6-8, A KOAN.** R: A man asks to study; the master asks "who are you?" and rejects every answer: name, profession, species, even "a consciousness inhabiting an arbitrary body". It is slow and almost comic, and the repetition is the point. A: Carved tablet with an old bearded head, identical on each page. img 7 has the most quote marks of any page (18 strokes, 9 marks). Even in cipher the repeated question shows as repeated word shapes: on img 7 one three-rune word stands five times. The breaks from img 6 to 7 and 7 to 8 cut a word in two, so the text was poured in, not laid out page by page.

**img 9, end of the koan and an instruction.** R: He starts "I am" and cannot go on; that silence admits him. Then: "Do four unreasonable things each day." A joke with a rule in it. A: A resting cicada marks the turn from story to command. The word "day" is split so that its last rune sits alone on the last line, one of the few places where the typesetting looks careless.

**img 10, THE LOSS OF DIVINITY.** R: "The circumference practices three behaviors": consumption, preservation, adherence. A diagnosis, almost a sermon. A: Set in plain runes, no cipher. The longest argument in the book is also the least hidden. Two mirrored women hold the frame, with an almond shape between their feet. Red ornaments fence each of the three terms, and red digits number the errors: the model for img 53-55.

**img 11, second error and PRESERVATION.** R: "If we lose them we will not be strong enough to gain them again. This is the deception." The gentlest and most exact page of the three. A: Digit 2 opens the page. Only one rune of "consuming" falls onto its own line; nothing was adjusted by hand to avoid it.

**img 12, ADHERENCE.** R: "To belong is death." The hardest sentence in LP1, against belonging, in a book that recruits. A: Four of the small ornaments on one page, the most in the book. Dogma and reason get matching sentences: the parallel is deliberate.

**img 13, end of LOSS, SOME WISDOM, an instruction.** R: "... lose our primality, and thus our divinity." Primes and the divine are made one word apart. Then "Program your mind. Program reality." A: Three texts and two drop caps, the busiest page of LP1. The cicada again stands exactly between diagnosis and advice.

**img 14, A KOAN (the "I").** R: The master says the "I" is a voice in your head; the student thinks "I don't have a voice in my head". A: Frame gone; a man lies along the bottom edge, his feet running off the page. The text floats far above him. The only apostrophe in LP1 is in the student's denial.

**img 15, end of the koan.** R: "The voice that just said you have no voice in your head is the I." And they were enlightened: the only koan with a clean ending. A: Five lines and much white. Two upright cicadas face each other over the body, mirror images. The page about the self and its voice is drawn as a pair looking at itself (interpretation).

**img 16, an instruction and KNOW THIS.** R: "Question all things. Discover truth inside yourself ... Impose nothing on others." The book ends its first part by handing the authority back. A: Same plan as img 5: short creed, cicada, square. Now only digits, summing to 3301. LP1 closes on the maker's number where img 5 gave its reverse.

---

# LP2

## Section 1, img 17-19 (pages 0-2): the crosses

**img 17 (p0).** R: A graveyard gate, or a signpost. The right cross stands high, the left one low and upside down, and the text passes between them. After LP1's "impose nothing" the mood is suddenly heavy. A: 262 runes, 59 words, one stop. Red title of two words, 8 and 5 runes. Three-bar crosses, the left one the right one turned half round *(known)*. A thin loop, like a lying 8, sits above and below the text and returns large on img 32.

**img 18 (p1).** R: The same gate again; you are still walking through it. A: 266 runes, 63 words, five stops, against one each on img 17 and 19. Nothing red.

**img 19 (p2).** R: A resting cicada at the foot of the text: after the crosses, something alive, but folded shut. A: 201 runes, nine lines, closed by a red ornament. The cicada is LP1's own, with its head to the right *(known)*. First example of LP2's rule: a section ends with one picture under the text.

## Section 2, img 20-24 (pages 3-7): the scrolls

**img 20 (p3).** R: Unfurling fern heads: the first growing thing after the graves. A: Two titles on one page. The first text is only six lines long, a short saying; then a wide gap and a one-word title (3 runes). That is the shape of LP1's SOME WISDOM pages, short creed first (inferred from form). First title: 2, 11 and 3 runes. No stops on the page.

**img 21 (p4).** R: Even, unhurried prose. A: 261 runes, four stops, and an apostrophe in a word of 3+1 runes, the same shape as LP1's DON'T.

**img 22 (p5).** R: Calm, but the first comma of LP2 is here, at the end of line 5: someone is taking a breath mid-thought. A: 263 runes, two stops, no adjacent double rune.

**img 23 (p6).** R: The previous text ends, then a new red title and, at the bottom, somebody starts to speak. A: Title of 4, 1, 4 and 2 runes. A one-rune word in a title or sentence of clear English would be A or I. The quote opens on the last line, so the reader has to turn the page to hear it.

**img 24 (p7).** R: The speech ends in the first line. The page then closes on a centred red line, and under it five black dots, like stars or seeds. The most mysterious ending so far. A: The red line has two short sentences, 2 and 4 runes, then 3, 2 and 3, with ornaments at both ends, as on img 4 where the text is a command. It could close section 2 or announce section 3 *(known, undecided)*. The page also holds the only black 13-dot ornament.

## Section 3, img 25-31 (pages 8-14): the bare trees

**img 25 (p8).** R: Winter. A thin leafless tree with roots as wide as its crown: as much below as above. A: The drop cap is the rune that itself looks like a branching tree. Red title of 4 and 8 runes with **no** ornament after it, unlike nearly all others; only img 57 does the same. Tree on the left.

**img 26 (p9).** R: The tree has crossed to the other side. A: Tree right. 268 runes, two stops, one of them followed by an extra word dot *(known)*.

**img 27 (p10).** R: In the middle of the line stands a 7. Suddenly one word is legible, and it is a number. A: The only black digit set as a word in the book *(known)*. Section 3 has exactly seven pages. Four one-rune words. Tree left.

**img 28 (p11).** R: Short sentences, a comma, a more broken rhythm. A: 273 runes, five stops, comma at the end of line 11. Tree right.

**img 29 (p12).** R: The most clipped page so far, like maxims or orders. A: Six stops in 261 runes. Tree left.

**img 30 (p13).** R: Dense again. A: 272 runes, two stops, no doubles. Holds one of the three longest words of LP2, 14 runes. The other two are on img 42 and 60. Tree right.

**img 31 (p14).** R: A mayfly beside the dead tree: a creature whose adult life lasts about a day. A: Seven lines, then the drawing, set off-centre where all other closing pictures are centred *(known)*. Tree left.

## Section 4, img 32-39 (pages 15-22): the number square and the corpse

**img 32 (p15).** R: A tablet of numbers, a loop like infinity, and only then the words. It says: calculate first. A: Centred red heading of 4 and 5 runes between ornaments, above a 4 x 4 block. LP1's equivalent heading is KNOW THIS (4 and 3 runes). One number, 3299, is red: 3301 minus 2, the spiral's first step *(known)*. The fourth row stands slightly apart *(known)*.

**img 33 (p16).** R: Bare page; no picture to hold on to. A: 267 runes, 60 words. Starts with a 13-rune word, the longest page-opening word up to here. Last line begins with a stop pushed over from the line before.

**img 34 (p17).** R: Small quick words. A: 69 words for 273 runes. No word longer than 8, and five one-rune words, the most on an LP2 page.

**img 35 (p18).** R: Neutral, steady. A: 260 runes, two stops. The page opens with a word dot, so the page break fell between words and the dot was carried over: text poured automatically.

**img 36 (p19).** R: Nothing invites the eye. A: Five adjacent double runes, which img 41 and 44 match and no page exceeds. Three stops, 66 words.

**img 37 (p20).** R: One breath over the whole page. A: No stop at all in 269 runes, only one comma at the start of line 7. No one-rune word, none longer than 8.

**img 38 (p21).** R: A contraction in the second line: someone talks informally here. A: Apostrophe in a word of 2+1 runes. In English that is a shape like IT'S, HE'S or I'LL (guess from shape). One stop.

**img 39 (p22).** R: The darkest page. A few words are spoken, then a cross lies flat above a dead body, and the body is LP1's lying man turned round. The first death with a face. A: Six lines, a quote of five words. Cross and man run opposite to LP1's direction *(known)*. LP1's man and LP2's face each other across the book.

## Section 5, img 40-43 (pages 23-26): the insects in pairs

**img 40 (p23).** R: The five dots are back, but turned over and at the top: what lay under the text now hangs over it. A: Text starts lowest of all openings. Title of 2, 6, 3 and 5 runes, a phrase rather than a label. No stop on the page.

**img 41 (p24).** R: Pale insects, tail to tail, joined into a lozenge: mating, or a thing and its reflection. After the corpse this is the first tenderness in the book. A: Grey soft drawing, two pairs. 270 runes, five double runes.

**img 42 (p25).** R: Hovering, silent, ghostly. A: 273 runes, two stops, a 14-rune word.

**img 43 (p26).** R: The section stops without a closing image, as if cut off. This is the exact middle of the runes. A: Twelve full lines and the ornament on the last line; no room for a picture *(known)*. The book's middle rune is here *(known)*.

## Section 6, img 44-49 (pages 27-32): the wing and the tree

**img 44 (p27).** R: One wing, torn off or shed, lying above the title. Flight without the creature. A: Title of 3, 12 and 4 runes; the 12-rune word is the longest red word in LP2. In LP1 the words of 12 or 13 runes are INTELLIGENCE, CONSCIOUSNESS and CIRCUMFERENCE. Five double runes.

**img 45 (p28).** R: Bare again. A: 269 runes, four one-rune words, no doubles.

**img 46 (p29).** R: Busy, many small words. A: The fullest page of LP2: 277 runes and 71 words.

**img 47 (p30).** R: Sentences shorten. A: Five stops, 61 words.

**img 48 (p31).** R: Clipped, close to a list of maxims. A: Six stops, no doubles.

**img 49 (p32).** R: A tree out of focus, seen through fog or tears, or from very far. A: Six lines; the same layout as img 39 *(known)*. Few but long words: 22 words for 121 runes. The blur is deliberate, since every other LP2 line drawing is sharp or only lightly soft.

## Section 7, img 50-56 (pages 33-39): the clay tablet

**img 50 (p33).** R: The oldest writing in the world appears under runes. Two short texts, three dots between them like a rest in music. A: Two titled texts, the first five lines long: again the short-saying shape. The base-60 signs for 1033 and 3301 stand **below** the text here, and above it on all following pages.

**img 51 (p34).** R: The signs have become a letterhead: every page now carries the maker's seal. A: 261 runes, five stops.

**img 52 (p35).** R: Another contraction, another human voice. A: Apostrophe, 2+1 runes, in the first word after a stop. The signs are the same pixels on img 51-56 (measured).

**img 53 (p36).** R: "1". Rules begin. Under a cuneiform heading this looks like a law code or commandments (interpretation). A: The introducing sentence ends in the small 10-dot ornament, exactly as LP1 fences its three behaviours. Item 1 fills six lines.

**img 54 (p37).** R: 2, 3, 4: the steady pace of a list. A: Items 2 and 3 take four and five lines, one sentence each; item 4 runs on to img 55. Item 2 ends with no stop at all, the only list item that does (the master transcription wrongly prints one, *known*). No doubles.

**img 55 (p38).** R: 5, then a paragraph that comments on the list. A: Item 5 runs longest and has two stops. A 10-dot ornament opens the paragraph after the list. A comma in the second line *(known)*. LP1 instructs "four unreasonable things"; here there are five items.

**img 56 (p39).** R: The three dots return, smaller, and a new text starts at once, with no picture to say goodbye. A: Section 7 ends mid-page. The next heading is one word of three runes. The new text has one short paragraph, closed by an ornament on the same page.

## Section 8, img 57-70 (pages 40-53): the rooted vines

**img 57 (p40).** R: Life at last: vines with roots, tendrils and hanging fronds. And people are talking. A: Four quote marks, two speeches. The red opening words have no ornament, as on img 25. The left vine is the right one mirrored, but two of its five seed dots are left as faint rings *(known)*.

**img 58 (p41).** R: The talk pauses for narration. A: One apostrophe in a word of 3+1 runes, like DON'T. 273 runes.

**img 59 (p42).** R: A long speech, then the answer comes straight after it. A: One speech ends and another starts with only a stop between them, the pattern of "I am a professor." "That is what you do" on img 7. This is the best place in LP2 to expect a koan (inferred from form).

**img 60 (p43).** R: The answer ends in the first line; then comes a long telling. A: The second speech runs from the end of line 6 on img 59 to the end of line 1 here. Longest word 14 runes. Five stops.

**img 61 (p44).** R: Flowing, few pauses. A: Two stops, 273 runes.

**img 62 (p45).** R: Same garden, no landmark. A: 270 runes, three stops, three one-rune words.

**img 63 (p46).** R: A comma in the fifth line; a careful sentence. A: Last of LP2's five commas. Two stops.

**img 64 (p47).** R: Even. A: 274 runes, four stops, the first one closing line 1.

**img 65 (p48).** R: The most broken rhythm in the book, very short sentences just before the numbers. It reads like someone counting down (interpretation). A: Seven stops, the most on any LP2 page.

**img 66 (p49).** R: Words stop mid-page and a wall of codes begins. A: Three lines of runes, a red 10-dot ornament, then the base-60 block. AN END does the same: sentence, 10-dot ornament, hash. So the last sentence here probably announces the block (inferred).

**img 67 (p50).** R: No runes at all; the vines keep growing around pure data. A: The only page in LP2 without a single rune. Nothing explains the block here.

**img 68 (p51).** R: The words return under the block without comment. A: Four lines of runes, no red, no stop: the text simply goes on.

**img 69 (p52).** R: Back to normal prose. A: 263 runes, three stops, a 13-rune word.

**img 70 (p53).** R: A last speech, and then the text turns red and stays red to the end: a verdict or a blessing. The cicada opens its wings. A: 51 red runes, far more than on any other LP2 page. LP1 ends its first text the same way with "for all is sacred". The winged cicada is LP1's emblem from img 5, enlarged *(known)*.

## Section 9, img 71-72 (pages 54-55): the last unsolved text

**img 71 (p54).** R: The garden continues, but this is a new voice. A: The title is one rune and then 8 runes, the form of A WARNING and A KOAN (inferred). After the title there is not a single stop on this page or the next: one sentence of 64 words *(known)*.

**img 72 (p55).** R: A single sentence ends over an empty tree, drawn only in outline, with the cicada spread beneath. Everything the section showed is here at once: roots, tree, wings. A: Four lines of text; the picture has more room than the words. The tree is the blurred one from img 49, now hollow *(known)*. Its last two words, ᛞᛄᚢ·ᛒᛖᛁ, already stood together on img 44 *(known)*.

## End pages, img 73-74 (pages 56-57)

**img 73 (p56), AN END.** R: "Within the deep web there exists a page that hashes to ... It is the duty of every pilgrim to seek out this page." WELCOME promised an end; this is called *an* end, not *the* end. It sends the reader out of the book. A: Text, code, text, dots. The five dots return for the third time. "Pilgrim" is WELCOME's word. The page was never found.

**img 74 (p57), PARABLE.** R: "Like the instar, tunneling to the surface, we must shed our own circumferences. Find the divinity within and emerge." The answer to img 4, and the word "circumference", the villain of LP1, is finally something to take off. A: Readable without any cipher, after 57 pages that are not. The largest drop cap in the book and a unique 23-dot ornament *(known)*. The insect is made of loose dots: the frame insect of section 5 dissolving, or not yet formed.

---

# The book as a whole

**As a reader (interpretation).** LP1 argues; LP2 shows. LP1 is a teacher who warns, welcomes, tells two koans, diagnoses, commands. LP2 gives up explaining and stages a passage: crosses, first shoots, winter, reckoning and a corpse, pale insects, a lost wing, ancient law, a rooted garden with voices, a hollow tree. Then two readable pages say what it was: an end, and an emergence. The refrain is that what looks like loss is a skin coming off.

**As an analyst.** The layout is consistent enough that a reader can sort LP2 by genre before decryption:

| form | LP1 model | LP2 pages |
|---|---|---|
| short titled saying | img 4, 5, 13, 16 | img 20 (first text), 50 (first text), 56 (last text) |
| centred red line between ornaments | img 4 | img 24, 32 |
| titled number block | img 5, 16 | img 32 |
| numbered list with 10-dot ornaments | img 10-12 | img 53-55 |
| dialogue | img 6-9, 14-15 | img 57-60; single speeches on img 23-24, 39, 70 |
| closing words in red | img 1 | img 70 |
| "A ..." title | img 1, 6, 14 | img 71 |
| code block after a 10-dot ornament | (AN END, img 73) | img 66-68 |

What the table does not do: it gives no plaintext. It is a map of likely genres, inferred from form.

**What would be worth doing next.** The 1033 / 3301 reading is now in the decision ledger (section 17). It meets the deciding observation the ledger had already set for "why base-60". What the 256 values are for stays open.

## Limits
- The cuneiform reading rests on counting wedges in a freehand, partly blotted drawing. The counts 1-7-1-3 and 5-5-1 are clear except the group of five tens, whose strokes merge. The fact that both rows land exactly on Cicada's two numbers is what makes the reading safe.
- LP2 readings (R) are one reader's response. They were not tested and should not be used as evidence.
- Items not marked *(known)* were checked against this project's reports by text search only, so an earlier mention in other words is possible.
