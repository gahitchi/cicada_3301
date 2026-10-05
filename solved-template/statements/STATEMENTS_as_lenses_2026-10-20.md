# The solved text's own statements as lenses on LP2 (overnight 19-20 Oct 2026)

Thread "What the solved pages teach". User's night mandate: research until 09:00 local, no brute force. Coordinator brief:
catalogue every statement in the solved text (LP1, AN END, PARABLE) that names a method, number, operation or way of
reading; under each, what LP2's known structure shows, and the cheapest observation that would settle it; run those.
Statements are treated as structure to observe, never as key material. Raw LP2 counts and positions, halves A (img 17-44)
and B (img 45-72); no percentages or outside yardsticks. **Interpretation is marked as such.**

Checked first: memory, registry, `../lens-matrix/` (methods the solved pages demonstrate), `../chains/`, `../pictures/`,
connected/ (rounds 1-12 and the overnight LP1-as-template batches), lab-architecture/OPERATIONS_catalogue and LAYOUT_RULES.
This file covers what the text SAYS; the lens matrix covered what the text DOES.

Scripts: `scripts/lib.py` (LP2 words with img, line, sentence, section, half: 2,896 words, 12,956 runes, 168 sentences,
matching the bench), `scripts/batch1.py` ... Results: `batch*.json`.

Community note: the readings "the primes are sacred / totient" (-> AN END), "DIVINITY", "CIRCUMFERENCE" and "the I" as
key words, and "shed our circumferences" as "remove the outer layer" are all community-known. Their key uses are closed
(T60, T92, T131, M-J19). Below they are used only as statements about structure.

## Catalogue

| # | statement (normal spelling) | where | kind | what LP2's known structure shows | cheapest observation | status |
|---|---|---|---|---|---|---|
| S1 | "BELIEVE NOTHING FROM THIS BOOK, EXCEPT WHAT YOU KNOW TO BE TRUE. TEST THE KNOWLEDGE." | WARNING | method of reading | (interpretation) a rule for the reader, matches the lab's own doctrine | none | no structure to observe |
| S2 | "DO NOT EDIT OR CHANGE THIS BOOK OR THE MESSAGE CONTAINED WITHIN, EITHER THE WORDS OR THEIR NUMBERS." | WARNING | words have numbers; a message within | word lengths are the only word numbers visible through the key; studied T170-T177 (lengths carry no message found). Rune counts per section: see S6 | none new | covered |
| S3 | "FOR ALL IS SACRED." (red closing line) | WARNING | layout | same form as LP2's red closing line img 70 (T290) | none | covered (T290) |
| S4 | "JOURNEY DEEP WITHIN AND YOU WILL ARRIVE OUTSIDE." / "IT IS ONLY THROUGH GOING WITHIN THAT WE MAY EMERGE." | WELCOME | way of reading: inside -> outside | (1) word order read from the centre outward or from the ends inward; (2) a layout mirror about the book's centre; (3) what sits at the middle | batch 1 a, b, c | **run, see below** |
| S5 | "THE PRIMES ARE SACRED. THE TOTIENT FUNCTION IS SACRED." | SOME WISDOM | numbers | AN END is keyed by them; LP2 prime operations only on img 32 (PRIMES_map) | which LP2 section counts are prime (batch 1 d) | **run** |
| S6 | "ALL THINGS SHOULD BE ENCRYPTED." | SOME WISDOM | method | LP2's runes are all enciphered; its numbers (7, img 32 block, list 1-5, base-60), ornaments and pictures are not. LP1 itself leaves 4 of 7 sections and PARABLE unenciphered | inventory (batch 2) | run (batch 2) |
| S7 | "KNOW THIS" + 1033 square of words and numbers (each word = its prime sum) | p3 | words <-> numbers | LP2's only block mixing words and numerals is the list 1-5 (img 53-55); img 32 and base-60 are numbers only | none | covered (connected round 10) |
| S8 | "WHO ARE YOU, WHO WISHES TO STUDY HERE?" asked 6 times | KOAN | repetition (refrain) | the word shuffle destroys any repeated sentence; quote spans in s8 form one dialogue run A B C A (connected round 9) | none | covered |
| S9 | "DO FOUR UNREASONABLE THINGS EACH DAY." | KOAN end | number 4 "each day" | (interpretation) s5's insect frames: four three-tailed insects on each page 41-43 (T310); a mayfly's adult life is about a day | none (reading only) | logged as interpretation |
| S10 | "THE CIRCUMFERENCE PRACTICES THREE BEHAVIORS"; "THE FOLLOWING TWO ERRORS" numbered 1, 2 | LOSS | lists, numbering | LP2 list numbered 1-5 (img 53-55), one sentence each, framed by 10-dot ornaments (connected round 6, R6) | none | covered |
| S11 | "LOSE OUR PRIMALITY, AND THUS OUR DIVINITY" | LOSS | primality | see S5 | - | with S5 |
| S12 | "PROGRAM YOUR MIND. PROGRAM REALITY." / "COMMAND YOUR OWN SELF." | instructions | method (interpretation) | the operations framing (catalogue) | none | interpretation |
| S13 | "THE I IS THE VOICE OF THE CIRCUMFERENCE." | KOAN 2 | the rune I, the outer ring | the one-rune words (83 in LP2, all A or I where solved); the outer ring of a page = its frame | one-rune words at line edges; frames by page (batch 2) | run (batch 2) |
| S14 | "QUESTION ALL THINGS. DISCOVER TRUTH INSIDE YOURSELF." | INSTRUCTION | method | (interpretation) as S1 and S4 | - | with S4 |
| S15 | "WITHIN THE DEEP WEB THERE EXISTS A PAGE THAT HASHES TO: ..." | AN END | hash | hex block after a 10-dot, as base-60 after img 66's (catalogue 14); preimage search T184 | none | covered |
| S16 | "LIKE THE INSTAR TUNNELING TO THE SURFACE" | PARABLE | stages; upward movement | insect pictures in order (T310); their heights on the page | raw positions (batch 2) | run (batch 2) |
| S17 | "WE MUST SHED OUR OWN CIRCUMFERENCES." | PARABLE | remove the outer layer | frames present / absent by page, LP1 and LP2 | raw (batch 2) | run (batch 2) |
| S18 | "FIND THE DIVINITY WITHIN AND EMERGE." | PARABLE | inside -> out | as S4 | - | with S4 |
| S19 | "WELCOME PILGRIM TO THE GREAT JOURNEY TOWARD THE END OF ALL THINGS" / "EXPERIENCE YOUR DEATH" | WELCOME, WARNING | a path with an end | LP2 runs s1 -> s9, then AN END (s10) and PARABLE (s11); corpse under a fallen cross closes s4 | none | interpretation (user's "journey through death") |

## Batch 1 (00:20-00:45 local): "within -> outside", the middle, the primes

**a. Word order read from the centre outward, or from the ends inward (S4, S18).** Each half's words reordered
centre-out (two directions), outside-in, and each inverse, at book, section, page and sentence level. Read by the
adjacent word-length dependence (MI) that any restored order would raise, against 200 random reorders of LP2's own
words at the same level. All 48 reorders sit inside LP2's own random range on both halves
(e.g. half A book level: printed 0.0286, reorders 0.0280-0.0311, random 0.0137-0.0392; half B 0.0315, 0.0257-0.0299,
0.0216-0.0456). **Nothing.** No centre-out or ends-in order undoes the shuffle.

**b. A layout mirror about the book's centre (img 44.5).** Thirteen kinds of page events (openings, last pages, commas,
number blocks, mid-page red headings, red page ends, dot figures, bare pages, tick/digit lines) counted in mirror pairs
(e, 89 - e). At the book's centre: 2 pairs (openings 32 / 57, last pages 19 / 70). 46 of the other 60 centres give as
many or more; the most is 10 at img 41, carried by the bare pages of s4 and s6 (34/48, 35/47, 36/46, 37/45), the s4/s6
mirror about s5 already logged (connected round 12, L3). **No mirror about the book's centre.**

**c. What sits at the middle (S4 "within").** The middle runes (6,478 / 6,479 of 12,956) are on img 43 line 9, the last
page of s5, 49 runes before s6's red opening (rune 6,527). The middle word (1,448 / 1,449) is on img 43 lines 9-10. Img 43
is one of the six pages the layout rules do not predict (no closing picture, LAYOUT_RULES). The middle sentence (84 of
168) is the fourth sentence of s6 (img 44). Section middles: s1 img 18, s2 22, s3 28, s4 35, s5 42, s6 46, s7 53, s8 62,
s9 71. Of these, img 22 and img 28 also carry a comma, and img 53 the list. Raw only; nothing follows from one middle.

**d. Prime counts (S5).** Per section (runes / words / sentences / lines / pages), primes marked *:
s1 729 / 158 / 9 / 33 / 3* · s2 1145 / 255 / 17* / 54 / 5* · s3 1729 / 383* / 26 / 79* / 7* · s4 1903 / 437 / 20 / 86 / 8 ·
s5 **1021*** / 224 / 9 / 46 / 4 · s6 **1433*** / 326 / 23* / 65 / 6 · s7 1680 / 378 / 21 / 79* / 7* · s8 3008 / 669 / 41* / 135 / 14 ·
s9 308 / 66 / 2* / 15 / 2*.
The only prime rune counts are s5 and s6, the two middle plain sections, which hold the book's middle (c). Every
other count type has primes scattered over both halves. One instance, logged, not followed (numerology lane T40-T42 is
closed and gave nothing on page counts).

## Batch 2 (00:50-01:10 local): circumference, the I, the instar, "all things should be encrypted"

**a. Side frames by page ("shed our own circumferences", S17).** Pieces in the left/right margins (drawings.json):
17-31 framed (s1-s3) | 32-38 bare | 39 (fallen cross reaches the margin) | 40 bare | 41-43 framed (s5 insects) |
44-56 no side frames (s6 bare; s7's rows run along top and bottom) | 57-72 framed (vines, s8-s9) | 73-74 none.
Half A: 19 framed / 9 bare pages; half B: 16 / 12. LP1 (catalogue): frames on img 1, 3-4, 6-9, 10-13; none on 5, 14-16;
none on the two end pages. So in both books the last pages carry no side frame (LP1 img 14-16, after "THE I IS THE VOICE
OF THE CIRCUMFERENCE"; the book's end img 73-74, the page that says "SHED OUR OWN CIRCUMFERENCES").
(Interpretation: the frame drops away where the text speaks of the circumference.) Raw fact only; one instance per book.

**b. Does the text widen where the frame is shed?** No. Median line start x: framed pages 601-761, bare pages 601-841;
widest line end x: framed 1779-1835, bare 1788-1796. The text block does not change with the frame.

**c. "The I is the voice of the circumference" (S13): the one-rune words (A or I wherever solved) at line and page edges.**
Line first word / inner / last word (all words in brackets): half A 12 (309) / 30 (891) / 6 (309); half B 8 (283) /
24 (823) / 3 (281). Fewer at line ends on both halves; mechanism: a word broken over a line end counts as that line's
last word and is never one rune long. Page edges: 5 of 110 first/last words (A 3, B 2). Nothing at the edges.

**d. "Like the instar tunneling to the surface" (S16): the insect pictures' heights in reading order** (y = top of the
drawing, page height 3,600):
- half A: s1 cicada img 19 y 2641 -> s3 mayfly img 31 y 2108 -> s5 insect frames img 41-43 y 1276-2251 -> s6 lone wing
  img 44 y 510 (above the title). Each of the four sits higher than the one before: from the page bottom to the top.
- half B: s8 cicada img 70 y 2706, s9 cicada img 72 y 2779: both back at the bottom. End: PARABLE's insect below its text.
- So the rise holds in half A only (4 of 4 steps); half B has two insects, both at the bottom.
- **EXPLAINED by placement** (mechanism check, connected/OVERNIGHT_2026-10-20.md batch 7): closing pictures sit
  250-750 px under the last text line, so they rise when the last page is short (img 19 has 9 lines, img 31 has 7);
  s5's insects are side frames, and s6's wing is an opening picture above the first line (as the five dots on img 40,
  y 473). Not a held result.

**e. "All things should be encrypted" (S6): what in LP2 is not enciphered.** Digits: the 7 (img 27), the 4x4 block (img 32),
the list numerals 1-5 (img 53-55), the base-60 block (img 66-68); 28 13-dot, 4 10-dot, 1 23-dot ornaments; the
separators; 47 drawings. Each number block is itself an operation's output (3301 - p spiral; numbering; base 60)
(catalogue 9-13). LP1 leaves four sections and PARABLE unenciphered, so the statement is not LP1's own practice either.
(Interpretation: the numbers are "encrypted" by being encoded, not enciphered.) Nothing to test without a reading.

## Batch 3 (01:15-01:35 local): where the solved text names its methods, and what the end pages echo
Solved text only (sections.json; script `scripts/batch3.py`). Sections: WARNING (Atbash), WELCOME (DIVINITY), SOME WISDOM
(plain), KOAN (Atbash + 3), LOSS OF DIVINITY (plain), KOAN 2 (CIRCUMFERENCE), INSTRUCTION (plain), AN END (totient), PARABLE (plain).

**a. Every keyed method is named in clear; the reflections and shifts never are.**
| method | used in | named in (times) |
|---|---|---|
| DIVINITY (key) | WELCOME, enciphered | LOSS 3, PARABLE 1: both plain, both after its use |
| CIRCUMFERENCE (key) | KOAN 2, enciphered | LOSS 1 (plain, before use), KOAN 2 1 (inside the section it keys), PARABLE 1 (plain, after) |
| PRIMES / TOTIENT (key) | AN END, enciphered | SOME WISDOM 1 + 1 (plain), LOSS 1 "PRIMALITY" (plain): long before use |
| Atbash, +3 shift, the bare-F rule | WARNING, KOAN; all keyed sections | never |
| "ENCRYPTED" | - | SOME WISDOM (plain) |
| "NUMBERS" | - | WARNING (enciphered): "EITHER THE WORDS OR THEIR NUMBERS" |
- Of 6 namings of the three keys, 5 stand in unenciphered sections; the one exception names CIRCUMFERENCE inside the very
  section it keys. The keyed methods are named; the alphabet operations (reflection, shift) are shown, never named.
- (Community-known in part: "LP1's keys are printed in the book" is old knowledge; the plain-section placement and the
  never-named reflections are our own tally.)
- **LP2 counterpart (observation + interpretation).** LP2 prints no runes in clear; its only material in clear is numbers
  and drawings. The one method LP2 *shows* in clear is the img 32 chain (n -> Fibonacci -> +1 -> prime -> 3301 minus it ->
  spiral), in s4, half A. If LP1's habit carried over, that chain would be LP2's "named method" (interpretation). As
  structure: it gives 16 printed values and grows too fast to continue far, so it cannot by itself cover the 12,956-rune
  stream (rule 2 of `../chains/`). Registry T44 (that grid as key) stays NOT_RUN; not run here (no key search).

**b. The end pages echo WELCOME.** Content words of AN END and PARABLE, and the other sections that hold them:
- AN END: END, DEEP, PILGRIM: WELCOME only; WITHIN: WARNING, WELCOME, LOSS, PARABLE; WEB, EXISTS, PAGE, HASHES, DUTY,
  EVERY, SEEK, OUT: nowhere else.
- PARABLE: LIKE, INSTAR, EMERGE: WELCOME only ("LIKE THE INSTAR" word for word in both); FIND: WARNING, WELCOME;
  DIVINITY: LOSS (and WELCOME's key); OWN: WELCOME, LOSS; CIRCUMFERENCE(S): LOSS, KOAN 2; TUNNELING, SURFACE, MUST, SHED: nowhere else.
- So every end-page word that occurs earlier occurs in WELCOME, LOSS or WARNING, and the shared phrases (PILGRIM, DEEP,
  END, LIKE THE INSTAR, EMERGE) come from WELCOME. The book closes on the vocabulary it opened with; LP2 stands between.
  (Likely community-known: "LIKE THE INSTAR" in both places is easy to see.) LP2's own bookends match at layout level
  (s1 and s9 plain, both close on a cicada; img 19 ~ 70, LAYOUT_RULES R12).

## Batch 4 (20 Oct, 00:30-04:15 local): sentence-size primes; centred lines

**a. Prime sentence sizes: no habit.** Sentences whose word count or rune count is prime, against the counts n-1 and
n+1 as neighbours. LP1 words 38 (n-1: 30, n+1: 43), runes 28 (21 / 21). LP2 half A words 36 (22 / 32), runes 20
(19 / 17); half B words 27 (27 / 29), runes 19 (23 / 17). Half A and half B disagree; nothing to follow. NULL.

**b. Centred lines (T290 already pairs img 32 l0 with LP1 KNOW THIS and img 24 with img 4, and notes the grid on both
sides; the centring and LP1's one centred line are our addition).** From atomic/lines.csv x positions, checked on the page images:
- LP2 has exactly two centred text lines, both red, both centred on x ~ 1198 (page centre 1200): img 24 l9 (closing
  red line of s2, x 723-1673, word lengths 2 4 . 3 2 3, above the five big dots) and img 32 l0 (red heading of s4,
  x 917-1479, words 4 5, above the 4x4 number block). Both in half A, both at number pair A (s2/s3 end and s4 start).
  Half B has none (img 70's red closing line is left-aligned).
- Both carry a red 13-dot grid on **both** sides (T290). Template-matched against every line start in both books: the only
  other line-opening grids are 10-dots (LP1 img 10 l4, 11 l6, 12 l2 at CONSUMPTION / PRESERVATION / ADHERENCE; LP2 img 55
  l9 after the list, which is the 'small unexplained indent' below). Those are already known (R16, T290, connected/OVERNIGHT 2a).
- LP1 template: img 4 l12 (small red line under the frame, ~x 860-1560) is the one centred line in LP1 and it too has
  a grid on both sides. It reads AN INSTRUCTION: COMMAND YOUR OWN SELF (S12; enciphered under DIVINITY; community-known text). LP1's two KNOW THIS headings (img 5 l4, img 16 l4) are left-aligned at x 600 with the
  mark only after. So LP2 img 32 l0 copies KNOW THIS in place (red heading over a number square) but takes img 4's
  centred, double-marked form.
- Lists: LP1's numbered list lines are indented ~x 800 (img 10 l8-9, img 11 l0-3); LP2's list numerals start at
  x 601-620, not indented. img 55 l9 starts at x 645 because a red 10-dot grid opens it (explained, known).
- Reading (interpretation): a centred, double-marked red line occurs once in LP1 and twice in LP2, always at a page
  bottom or top next to a picture-like block (frame, five dots, number square). As structure it is one more half-A-only
  feature, alongside primes and copies (OPERATIONS catalogue).

## Batch 5 (20 Oct, ~04:20 local): "AN INSTRUCTION" as a lens on sentence lengths
LP1 heads its short imperative passages AN INSTRUCTION (img 4 l12 centred, img 13 l7, img 16 l0), and the other thread's
batch 1b found LP1's short sentences sit in aphorism / instruction sections. Does LP2 have instruction-like sections?
Non-red sentences per section (words): medians s1 20, s2 21.5, s3 **12**, s4 16, s5 27, s6 **10**, s7 20.5, s8 15, s9 64
(one sentence); sentences of 6 words or fewer: 1, 3, **8**, 3, 0, **8**, 4, 7, 0. Runs of consecutive short sentences:
img 29 (2), 29-30 (2), 39 (2), 47 lines 8-10 (3, the only run of three, s6).
- s3 (half A, marked) and s6 (img 44-49, plain) are the two short-sentence sections, one per half.
- Against LP2's own shuffles (sentence lengths dealt back into the sections at their sizes, 1,000 times): 699 give a
  second-lowest median of 12 or less, 177 give two sections with 8 or more short sentences. **NULL**: LP2's sentence
  lengths spread over sections the way its own shuffles do. No instruction-like section stands out.
