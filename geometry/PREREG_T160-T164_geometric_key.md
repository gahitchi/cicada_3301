# PREREG T160-T164: is the LP2 key tied to the geometry of the page? (2026-10-01, written before any run)

Thread "Geometry behind Liber Primus". Question (user, 16:40 local): "could there be a geometrical structure driving everything?"

## Why these tests are new (checked against research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md)
Closed already: key = any f(column) restarting every line/page (B1), affine in line/column/index (T102), ciphertext autokey at the same
spot on earlier pages (B10), stream key reuse at any lag (T111), four whole-book reading orders (H1), squares as ring/spiral keys (T63),
p15 grid, dots, artwork, numerology. Never tested: a key that is a function of WHERE a rune sits on the page (2-D), shared across pages or
tiled, built from rows and columns, mirrored, laid in rings/diagonals, or a known number stream laid along a geometric path.

Important property: if the key is indexed by position on the page (not by a running counter), the skip rule does not cause drift; a redraw
only changes the key at that one rune (~3% of runes). All statistics below are order-free (equal-pair counts / IoC), so they are robust to that.

Data: atomic/runes.csv, the 12,956 unsolved runes on pages 15-70. Coordinates: page, line (line_in_page), c = rune index in its line,
c' = index from line end, x,y pixels (2400x3600 images; line pitch ~188 px, rune pitch ~54 px).

## Tests (statistic = rate of equal values among pairs that the hypothesis says share a key; under H it is the plaintext repeat rate, ~0.06-0.07, else 1/29 = 0.0345)
- T160 Same spot, same key ("page template"): pairs of runes on different pages at the same (line, c); (line, c'); (line, x-bin 54 px).
  Mirror variants (same page): left-right in a line (c with c'), top-bottom (line with L-1-line, same c), point symmetry; facing pages
  p, p+1 with left-right mirror.
- T161 Key = f(row) + g(column), f and g arbitrary: for every pair of lines, d = difference at aligned columns; repeat rate of d.
  Variants: all line pairs / same-page pairs only; columns from start / from end.
- T162 Tiled 2-D key: classes (c mod a, line mod b), a 1-32, b 1-12, line = line_in_page and global line index. Class IoC.
- T164 Geometric figures as key classes: rings around the page centre and around the golden-section point (ring widths 54, 94, 188 px),
  angular sectors (8, 12, 13, 29 around centre), diagonals (line+c, line-c) per page and shared across pages.
- T163 Known streams along geometric paths: key = S[rank of the rune on a path + s], decode c - key and c + key, statistic = IoC of the decode.
  Streams: primes, phi(primes)=p-1, n, n^2, triangular, Fibonacci (all mod 29), primes reduced mod 1033 and 3301 then mod 29.
  Paths per page: column-major (down, left-to-right), column-major up, columns right-to-left, column snake, boustrophedon, anti-diagonals,
  diagonals, spiral inward clockwise on the page's bounding grid, reverse reading order, x-sorted columns. Modes: restart each page
  (s 0-300) and continuous over the book in page order (s 0-5000). Reading order included as a calibration (already closed by T92/T112).

## Null and gate
Null = the same statistic on the ciphertext with runes permuted at random over all of LP2 (keeps the unigram counts; doublet suppression is
lost, which only lowers the real value for in-line pairs, so conservative). T160/T161/T162/T164: 1,000 / 200 / 1,000 / 1,000 permutations.
T163: 20 permuted copies run through the full search (max over s, sign, stream, path) to give the family-wise null of the max.
Family-wise gate per test: the real max z must exceed the permutation max-z distribution with P < 0.01. Sub-threshold leads (P < 0.05) logged.

## Planted controls (must fire before a null is believed)
English plaintext (Pride and Prejudice words in LP2's exact word-length sequence, book spelling) on the real LP2 layout, skip rule with
q 0.81 and a fresh key value on redraw, keys: C1 random page template K(line,c); C2 f(row)+g(col); C3 tiled a=7, b=5; C4 rings around the
centre (width 94 px); C5 primes along column-major paths restarting per page; C6 phi(p) along spiral, continuous, s=1234; C7 in-line
left-right mirror key; C8 as C1 with in-word anagrammed plaintext; C9 as C1 with substituted plaintext. A pure random key must stay null.

## Run length and odds (stated up front)
Minutes on 4 cores. Odds of a real hit: low (~1%): T91 already shows the key looks random rune by rune, and a 2-D template would have had
to hide from every stream test; but none of those tests could see it, so it has to be checked.

## Amendment 1 (after the first control run, before any real-data run)
The pure random-key control C0 gave a false T161 signal (z 3.5): the skip rule makes adjacent in-line differences avoid 0 in both lines,
so their differences match at 1/28 instead of 1/29, and the permutation null destroys that. Fix: T161 drops adjacent-column pairs
(|c - c'| = 1) from both counts. All controls re-run after the fix.
