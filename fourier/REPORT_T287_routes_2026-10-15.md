# T287: frequency view of LP2 along reading routes (15 Oct 2026)

Idea (user, 15 Oct): trace LP2 in different orders and look for periodic structure that shows on one route and not the others.

Data: atomic/chars.csv, pages 15-70 (unsolved LP2), 12,956 runes. Halves: images 17-44 (pages 15-42) and 45-72 (pages 43-70).
Grid per page: transcription line x character column (separators included), and a rune-only grid.
Routes per page, joined in page order: reading, reversed, boustrophedon, column-wise, column boustrophedon, diagonal, anti-diagonal, spiral. Plus the full 2D offset map (every straight route at once).
Scripts: scripts/routes.py, t287.py (runes), t287_check12.py, t287c.py / t287e.py (separators, word lengths), t287d.py (decomposition).

Assumptions named: the transcription column is the page grid (glyphs have different widths, so columns are approximate); for separators the comparison is LP2 itself with its words shuffled inside each page and cut back into the page's own line lengths (character wrap).

Note on method: the power spectrum of a sequence and of its reverse are identical, so "reversed" can only differ through page joins. Rune spectra were taken as summed spectra of the 29 rune-identity channels, which is the same as counting equal runes at each lag.

## Result 1: rune values (key-masked)
- Only one feature on any route: fewer equal runes between neighbours in normal reading order (the known skip rule).
  - reading: lag 1, 86 equal pairs of 12,944 (flat count would be about 448). Same on reversed (86), boustrophedon (95), spiral (138).
  - column-wise, diagonal, anti-diagonal: the gap moves to lag 12 (230, 326, 329). At lag 12 these routes land on reading-order neighbours (8,006 / 4,026 / 4,049 pairs). Those pairs hold 51 / 23 / 29 equal runes; the remaining pairs hold 179 / 303 / 300, level with the flat count (170 / 308 / 307). Column boustrophedon has no fixed lag for reading neighbours and shows nothing.
  - 2D offset map (rows 0-8 down, columns -12..12): only (0, +1) stands out, 82 equal pairs of 12,362. Vertical and diagonal neighbours are level. Both halves alike.
- Structure found: the normal reading order is the only route the cipher marks. No other route carries rune structure up to lag 400. Repeats on both halves.

## Result 2: word breaks on the page (key-free)
- First pass showed two layout facts, both on both halves:
  - lines almost never start with a separator: 32 lines (19 / 13 by half) where shuffled re-wrapped pages give 81-143. Typesetting rule.
  - separators stack vertically far more than in shuffles: 651 vs 433-542. Driven by the number tables (pages 64-66 base-60 block, page 30 number block), whose columns are separated by dots.
- With table lines removed, all 8 routes are level with the shuffles at every lag 1-60 and in every period band 2-2000 on both halves.
- Structure found: none beyond the typesetting rule and the tables.

## Result 3: word-length sequence (whole book, reading order)
- Against 200 whole-book word shuffles, lags 1-60: lag 12 stands outside all shuffles on the whole book and on half A (also lags 49, 52 on A); half B shows nothing. Does not repeat on both halves; logged as a one-half curiosity only.

## Closed by this test
Route-dependent periodicity in rune values, word breaks and word lengths for reading, reversed, boustrophedon, column, diagonal and spiral routes per page.

## Not done (open)
The drawings and page images themselves (2D Fourier of the pictures, outlines traced in different orders, as in the dragonfly animation).
