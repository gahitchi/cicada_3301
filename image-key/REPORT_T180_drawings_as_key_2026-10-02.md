# T180 The LP2 drawings as the key source: NULL (2026-10-02 00:46 local)

Pre-registration: PREREG_T180_drawings_as_key.md. Scripts: scripts/ (extract.py, t180b.py, t180a.py). Results: results/. Crops: crops/ (47 distinct drawings).

## What the unsolved pages actually show
Crosses (17-19, a fallen one on 39 over a lying corpse), spiral scroll frames (20-24), bare trees left/right (25-31), cicadas (19, 70, 72),
mayfly (31), lemniscate under the p32 grid, five dots (24, 40), mosquito/crane-fly frames (41-43), a cicada wing (44), a blurred tree (49),
cuneiform headings (50-56), three-dot rows (50, 56), rooted vine frames with small dot clusters (57-72). Frames are one bitmap repeated across each run
(pdf-provenance §5), so only 47 distinct pieces exist and the frames carry no page-by-page information.

## Results
| Test | What | Result | Bar / null | Controls |
|---|---|---|---|---|
| Bound | Any direct number list from the drawings is short, so as a key it repeats | Already excluded: periods <= 97 and reuse at every lag 100-6,500 with drift (T111) | - | - |
| T180b | 47 drawings x 5 resolutions (400/300/150/96/72 dpi) x packed bits row/col-major + per-row/col ink counts x fwd/rev = 2,000 pads, literal pad from each of 61 starts, exact collision rule, 3 coin models, 6 maps, 3 signs | best -0.501, IoC 1.261 | bar 0.00 / 1.40; 20 surrogates -0.413..-0.512, IoC 1.196..1.264 (real IoC 2nd of 21, P ~0.10) | 6/6 incl. anagram and substitution |
| T180b fact | Key-value flatness of the raster pads | most common key value takes 14.5% (best pad) to 72% (median) of the stream; a flat key gives 3.4% | LP2's key is flat (T91), so no drawing can be the pad read directly | - |
| T180a | 595 drawing words/phrases (cross, tree, mayfly, corpse, Dundubia splendida, lemniscate...), the motif sequence in page order, motif page lists, counts, dot coordinates (px and pt) and GP sums: 170 numbers (14 new), 582 new strings | T120 engine (10 PRNGs, 4 coin models): best -0.418, 3.6M candidates; T130 engine (11 crypto streams): best -0.383, IoC 1.293 | bar 0.00 / 1.40 (T120 real -0.336, T130 real -0.270 on the full book lists) | 3/3 + 3/3 |

## What this closes and what stays open
Closed: the drawings as a literal pad at any of the tested resolutions and read orders; drawing names, motif sequence, counts and dot positions as seeds
of the 10 standard PRNGs and 11 crypto streams; drawings as a restart selector (every motif boundary is a page start, already in all sweeps).
Open (not testable without new material): a drawing as input to an unmodelled derivation (custom hash, salt, iteration count); the author's original
vector/bitmap files (we only have the Ghostscript renders, so exact original pixels are gone); an interpretation that turns a drawing into a word we did not list.

## Addendum 01:05 local: why a picture sits on a given page (user: "think why they put one exact image on one specific page")
Checked on the solved pages (decoded-pages-inventory catalogue + atomic/pages.csv methods):
- Every LP1 picture illustrates its own section: stone sage = the Koan's Master (06-09); lying man = "experience your death" / the I koan (14-16);
  tree arch = WELCOME pilgrim journey (03-04); mayfly-like stipple insect = PARABLE "like the instar" (74); five dots = AN END (73).
- A picture run is a cipher run: 03-04 trees = Vigenere DIVINITY; 06-09 tablet = Atbash+3 on all four pages; 10-13 women = plaintext; 14-15 lying man =
  Vigenere FIRFUMFERENFE. The one break (16, plaintext) carries an added cicada. The side-view or logo cicada sits on 05, 09, 13, 16: every one is a
  SOME WISDOM / AN INSTRUCTION / KNOW THIS page (04 is the one such page without it).
- LP2 follows the same layout rule: 8 of the 13 picture-run starts (17, 20, 25, 32, 40, 44, 50, 57) open with a drop cap (2.6 expected, P 1e-4, post hoc).
So the pictures mark where a section (and in LP1 its key) begins and what it is about. Our sweeps already restart keys at every page start, so this adds
no untested key start. What it gives is the topic of each section, i.e. cribs, which a random-looking key cannot confirm on its own.
T181 (scripts/t181.py): each picture's name and synonyms as a Vigenere key (every offset, both signs) and the LP1 Atbash/shift family on the 17 red
headings of picture pages, scored by dictionary words: NULL (min P 0.62 vs 300 random-word key sets per heading; controls 10/10).

## Addendum 01:15 local: T182 a phrase tied to each stage
Repeated as a keyword, any phrase up to 6,500 runes is already excluded (periods <= 97; T111 reuse at every lag 100-6,500 with drift).
So a stage phrase can only work as a password expanded by a generator or hash. T182 (scripts/t182.py): 2,179 new strings = ~150 hand-written
death/burial/rebirth phrases (Golgotha, INRI, VITRIOL, Book of the Dead, Bardo, Ecclesiastes, 1 Cor 15, John 12:24, Odin's tree, Inanna's descent,
alchemical stages, memento mori, the Parable and 2016 phrases...) in 6 casings + runes, plus every sentence with a death/rebirth keyword from the
Gospel of Thomas, Liber AL, Emerald Tablet, Kybalion, Blake MHH, Principia Discordia, Emerson, Mabinogion. Reseeded at every one of the 61 starts.
T120 engine (py3/py2): best -0.385 (6.4M candidates); T130 engine (11 crypto streams): best -0.333, IoC 1.302; bars 0.00 / 1.40; random-key nulls for
2,000 keys -0.335..-0.345. NULL. Engines and controls as T180a (3/3 + 3/3).

## Addendum 01:36 local: T183 headings as titles / picture topics -> generator state recovery
9 red headings with >= 11 runes (stream 0, 729, 1541, 1860, 1874, 3612, 5506, 6527, 12597). Cribs (31,823): LP1 section titles in any word order,
every combination of a vocabulary (solved-LP words + ~250 stage/picture-topic words) when the product was <= 100k, and every n-gram of the
solved text, 8 sacred sources and the T182 phrases whose word lengths fit, in every word order (T170). First 11-13 runes used as crib.
T142 lattice (Perl/C drand48, Java nextDouble; any seed, any start; 3 signs; all coin models; 0-2 redraws inside the crib), survivor decoded 300 runes.
Pass = score > 0.00 and crib reproduced (<= 2 misses). Controls 14/14 (11-13-rune cribs, all heading positions). Real: 0 passed (best -0.44).
Script scripts/t183.py, results t183/. Not covered: Mersenne Twister languages (Python, PHP, Ruby), Java nextInt(29), glibc random().
