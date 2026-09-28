# Overlaying the Liber Primus pages (2026-09-28)
All 75 images downloaded fresh from GitHub (no C2PA). Scripts ov1-ov9.py, pictures *.png in this folder.

## Pixel overlays (ov1): nothing
- Stacks of all pages, LP1, LP2, unsolved LP2, red ink only, and the summed XOR of every consecutive pair; plus each 2014 release batch stacked ({00,01,02}, {05,03,04}, {06-09}, {10-13}, {14-16}).
- They show only the fixed layout: the same 12 text bands, the same drop-cap slot, the frames. No shape, figure or letter forms where pages overlap. Expected, since the text pages are pure renders of fixed-advance runes.

## Rune positions on the grid (ov2-ov8), shuffle nulls
| Overlay | Result |
|---|---|
| Rune value vs cell (line x 40-px column), unsolved LP2 | chi2 z 0.8, p 0.23: nothing |
| Rune value vs line | p 0.95: nothing |
| Rune value vs 40-px column | p 0.001 under a plain shuffle, but p 0.012-0.033 once the null re-typesets the text with the real glyph widths and greedy wrap; the excess sits in the last two columns. Typesetting artifact (wide/narrow runes near line ends), as the earlier wide-rune finding. |
| Doublets (86) vs cell | p 0.74: nothing |
| Red runes vs cell | p 0.001, trivially: red headings sit at page tops |
| Commas (5 in unsolved LP2) | too few to test; they fall at two line ends, one line start and two mid-line |
| **Cardan-grille agreement**: same line and same character slot across the 56 unsolved pages, how often one rune value repeats | 1421 vs 1380 +/- 15; p 0.005 plain shuffle, 0.003 within-page shuffle, 0.006 circular-shift null with simulated layout, 0.005 with the real layout; z 2.5; stays z 1.9-3.2 when any one page is dropped (diffuse, no single page) |

The grille result passes P<0.01 on its own, but it is one of ~8 overlays run post hoc here, so after correction it is about p 0.04: **logged as a residue, not a finding.** No slot or page pair stands out (the strongest pairs share under 20 slots).

## Drawings over drawings and over text (ov9, cicada/dot matching)
- Repeated and mirrored drawings coincide exactly (catalogue §0: one cicada bitmap 5x, mirrored frames). Overlaying them produces the same drawing, nothing new.
- Every drawing that sits inside the text column (41 pages) was used as a grille over every solved page. The runes it covers are just the contiguous stretch of a line it lies on (e.g. CONFUSED), never scattered letters that read.
- The three five-dot figures (images 24, 40, 73) are one figure in three orientations: as printed, top-bottom mirror, left-right mirror. Laid over each other on a common centre they make 15 dots on an oval ring; the fourth orientation (turned 180 degrees) is absent, and adding it would close a 20-dot ring (`dots_union.png`). Lead only; reading orders from these axes were tested before (research map H1, R15).

## Rotated overlays (rot1-rot4), asked 21:04
- Pages turned 0/90/180/270 degrees and stacked (`rot_stack_0_90_180_270.png`, `rot_stack_0_180.png`): a mandala-like figure, but any page stacked in four turns makes one; it only shows the shared layout. Nothing else.
- Angle sweep -45..+45 degrees in 1-degree steps, every consecutive page pair (LP1 and LP2): correlation has one smooth peak at 0 (0.401) and falls steadily both ways; no second peak at any angle.
- 180-degree point symmetry of runes inside each unsolved page (about the text-block centre, 11,295 slot pairs): 386 matches vs 389.8 +/- 24.7 null, p 0.57. About the page centre: p 0.40. Left-right mirror: 714 vs 695 +/- 25, p 0.22. Top-bottom mirror: 44 vs 44.4, p 0.50.
- The five-dot figures (24, 40, 73) and the three-dot row (50) turned 0/90/180/270 as a turning grille over every solved page: the letters under the holes never read (e.g. RSTHWB, OGAD, THSEDN).
Result: null. No rotation or angle brings anything into alignment.
