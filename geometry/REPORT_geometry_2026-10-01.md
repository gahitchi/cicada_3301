# Could a geometric structure drive Liber Primus? (2026-10-01)

Thread "Geometry behind Liber Primus". Pre-registration: PREREG_T160-T164_geometric_key.md (Amendment 1 before any real run).
Scripts: scripts/ (geolib.py, t160.py, t163.py, controls.py, wrap_sim.py). Results: results/.

## 1. Readings of the idea (interpretation, marked as such)
- *Sacred geometry.* In the traditions LP draws on, number is made visible as shape: the Pythagorean tetractys (1+2+3+4 = 10),
  the monad/dyad, the square and the circle, the golden section, the vesica. Plato's Timaeus builds the world from triangles; the
  Hermetic "as above, so below" is a mirror; the Kabbalist Tree of Life is a diagram of 10 points and 22 paths; Agrippa's planetary
  squares turn numbers into a grid. Read concretely, "geometry drives the book" can mean (a) the key is a function of where a rune sits
  on the page (a grid, a ring, a diagonal), (b) a known number stream is laid along a path (columns, a spiral) instead of the reading line,
  (c) a mirror or symmetry on the page.
- *Odd and even (interpretation, relevant to the result below).* The first pair in the Pythagorean Table of Opposites (Aristotle,
  Metaphysics A5) is limit/unlimited, then **odd/even**, one/many, **right/left**, male/female, rest/motion, straight/curved, light/dark,
  good/bad, square/oblong. Odd = limit, even = the unlimited. A book that cares about primes and mirrors could well alternate two
  principles along a line.
- *What LP itself shows.* Authored geometry is real: the five-dot figures sit on exact mirror axes (R15), the p15 square is
  |3301 - p(F(n))| (R14), the ornaments are 11/13/23 dots, the pages are 2:3. Those were all tested before as keys or reading orders
  (research map F, G, H, J10) and closed.

## 2. What was tested (all pre-registered, order-free statistics, so the skip rule cannot hide a position-indexed key)
| Test | Hypothesis | Variants | Result |
|---|---|---|---|
| T160 | Same spot on every page shares a key (page template); mirror keys | (line, column), (line, column from end), (line, x-bin); in-line left-right mirror, top-bottom, point symmetry, facing pages same spot and mirrored | **NULL** (best z 1.16, family P 0.65) |
| T161 | Key = f(row) + g(column), any f, g | all line pairs / same-page pairs, columns from start / end | **NULL** (best z 1.69, P 0.18) |
| T162 | Tiled 2-D key: classes (column mod a, line mod b), a 1-32, b 1-12, page and global lines | 755 tilings | **PASSES GATE: max z 4.75, family P 0.003** (best: column mod 2). See §3 |
| T164 | Rings around page centre and golden-section points, angular sectors 8/12/13/29, diagonals | 26 figures | **NULL** (best z 0.10, P 1.0) |
| T163 | Known streams laid along geometric paths | 8 streams x 12 paths (columns, snake, boustrophedon, diagonals, spiral, x-columns, reverse) x 2 signs x per-page (s 0-300) / continuous (s 0-5000) | **NULL**: best IoCx29 1.0038 vs null max 1.0037-1.0042 over 20 shuffled copies, family P 0.48 |

Planted controls (English with LP2's exact word lengths, real layout, skip rule q 0.81): page template z 83, f(row)+g(col) z 53,
tile 7x5 z 207, rings z 282, in-line mirror z 10, anagrammed and substituted plaintext z 72 / 83, all P 0.0099 (= 1/101, the floor);
streams on paths recovered at the planted offset (IoC x29 1.71 vs 1.00 random). Pure random key: null after Amendment 1.

## 3. The lead: rune frequencies differ between odd and even places in the line
What T162 found, taken apart:
- Classes by **column parity** counted from the left margin (first rune of the line = 0) have different rune frequencies:
  chi2 64.0 on 28 df, permutation P 0.0005. Odd places are uneven (chi2 vs uniform 56.3), even places look uniform (34.2), and the
  two cancel so the book-wide count stays flat (26.4).
- It is **only** the place in the line. Stream-index parity P 0.37, place in page P 0.05, place in word P 0.77, column counted from the line
  end P 0.54, character column including dots P 0.65, pixel x-position parity P 0.32-0.55. Column mod 4 adds nothing beyond parity;
  odd-place frequencies are similar early and late in the line (P 0.66), but see §6: the odd/even CONTRAST is concentrated at the line start. It holds whether the line starts at an even or odd stream index (P 0.003 / 0.035).
- It **replicates**: pages 15-42 P 0.0005, pages 43-70 P 0.02; odd pages P 0.035, even pages P 0.003; leave-one-page-out scoring is
  positive on 36 of 55 pages, combined z 4.6. Not driven by a few pages.
- It is **not typesetting**: 200 re-typesettings of random ciphertext (skip rule, real word lengths, real glyph widths, greedy wrap)
  give chi2 30.3 +- 8.1, max 56.9; real 64.0, P < 0.005. The old line-start bias (A14, wide glyphs at line starts) only explains the
  first and last column; dropping them leaves z 3.9.
- Drivers: ᚩ (O) 186 even vs 272 odd, ᛁ (I) 211/260 more often at odd places; ᚻ (H), ᛇ (EO), ᚫ (AE), ᛉ (X) more often at even places.
  It is not plaintext leaking through (correlation with the shifted English rune frequencies is inside chance, max |r| 0.40 vs 0.56).
- Lag-1/2/3 difference profiles do not change with parity, so it is a frequency effect, not a neighbour rule.

What it would mean if real: with a key that is uniform and independent of position, the ciphertext frequencies cannot depend on where a
rune sits. So **something in the encryption knows the rune's place in its printed line**, i.e. the cipher was applied to the laid-out
text, line by line, or the key generator restarts or alternates per line. That is a geometric property of the cipher and it is new.
It is weak (a few percent of runes) and no stream test could see it, which fits everything measured before.
Caveats: found by a pre-registered family test (P 0.003), then characterised post hoc. It is one statistic on one dataset; the effect size is
small. Logged as residue R29 until a sharper test confirms it.

## 4. Bearing on other threads
- The Sacred-numbers mirror lead (key mirrored around rune 3,162) is a mirror in the stream. The page-geometry mirrors here (in-line,
  top-bottom, point, facing pages) are all null, so that lead is not a page-symmetry effect.
- B1 (key restart at each line, z 2.56, attributed to the wrap artifact) saw part of this: the column effect beyond the line ends is parity.

## 5. Next sharp tests (proposed, not run)
1. Per-line generators: key = PRNG reseeded at each line (seed = line number, page/line, or a book number), with the skip rule; the parity
   frequency profile is a cheap first filter for any generator family (an LCG or a generator whose outputs alternate between two ranges
   would show exactly this).
2. Two key sources: odd places take their key from a slightly uneven source, even places from a flat one. Checked already: the odd-place
   unevenness is not English plaintext and not an English running key (correlation with P, P*P and the Beaufort form inside chance,
   P 0.49-0.92). Next: score the odd-place key profile from the short-word crib set (3,139 runes) against number streams mod 29.
3. Re-check on an independent transcription of LP2 (community master vs another source) to exclude a transcription convention.

## 6. Follow-up (2026-10-01 17:35-17:55 local): where the effect sits, transcription, line-reseeded generators
**Where it sits (corrects §3).** Odd-vs-even contrast by band of the line, real vs 300 greedy-wrap re-typesettings (wrap_sim2.py):
| Places in line | chi2 real | typesetting sim mean (95%) | P |
|---|---|---|---|
| 1st-2nd (cols 0-1) | 76.3 | 29.1 (42.2) | 0.003 |
| 3rd-8th | 45.0 | 30.4 (44.2) | 0.04 |
| 9th-16th | 32.1 | 29.0 (41.7) | 0.30 |
| 17th on | 35.6 | 28.9 (41.5) | 0.18 |
So R29 is mainly a **line-start** effect (first rune vs second rune, then fading by the 8th place), not an odd/even rhythm along the whole
line. Without ᚩ and ᛁ the whole-line contrast is P 0.13. It ties into the old A14 line-start bias, whose "greedy wrap" explanation the
simulation does not support (greedy wrap gives chi2 29 at cols 0-1, real 76). Reading: the first two places of a line are special.

**Transcription.** No independent transcription exists: external/community/transcriptions/REPORT-B shows every public LP2 text descends from one
2015 witness. The independent check available is the atomic image match: 12,940 of 12,956 LP2 glyphs are the best template match at their
image position (3 MISMATCH, 13 drop caps); restricted to those, chi2 63.1, P 0.0005. Untranscribed image tokens inside LP2 lines (52) are
ticks/marks (~40x11 px), not runes, so no line has a hidden extra rune shifting the count. Misread ᛁ/ᚩ would also have to depend on the
place in the line, which template matching rules out.

**T165 (PREREG_T165): key from a generator reseeded at every printed line. NULL.** 10 generators (Python 2/3, PHP 5/7, Ruby, Java, Perl
drand48, glibc, MSVC) x 35 per-line seed rules (line index, book line, page*100/1000+line, line start index, base+line for 13, 17, 29, 761,
1033, 1729, 3301, 2012-2016, ...) x key maps x 2 coin layouts x 3 modes = 3,780 hypotheses. Best real IoCx29 1.0024 (all runes) / 1.0072
(first 8 places) vs shuffled-within-line nulls 1.0023-1.0030 / 1.0063-1.0081 (z -1.1 / 0.1). Controls (Java/book line, Py3/3301+line
mode 1, glibc/page*100+line mode 2) recovered at 1.42-1.43 / 1.62-1.64.

**Status of R29:** a line-start rune-frequency anomaly (cols 0-1 P 0.003 vs typesetting, whole-line T162 P 0.003), image-verified, not
explained by greedy wrap, not by the per-line generators tested. Remaining explanations: a typesetting rule other than greedy wrap
(e.g. the author re-broke lines by hand), or a cipher step at line starts not modelled here.

## 7. R29 explained (2026-10-01 18:00-18:25 local, PREREG_T166 + Amendment 1)
- **Skip rule across line breaks:** doublets at line breaks 4/539 = 0.74%, same as across word breaks inside lines (0.81%) and inside
  words (0.62%); 1/29 would be 3.45% (P 4e-5). The repeat check runs continuously across lines, so the text was not enciphered line by line.
- **The layout is greedy character wrap**, not word wrap: 420 of 594 LP2 lines start in the middle of a word (atomic REPORT §4). My earlier
  typesetting simulations (§3, §6) wrapped whole words, which was the wrong model.
- **The first rune of each line is exactly what character wrap predicts.** It is the first glyph that did not fit, so wide glyphs are
  favoured in proportion to the gap left at the end of the previous line. Over the 499 wrap breaks: chi2 57.7 against the plain unigram, but
  20.0 against the truncation model (model sims 27.3, P 0.85; same for right limits 1799/1801/1803 px). ᛠ (88 px) starts 33 lines vs 17.7
  expected at random and 32.8 under the model; ᛁ (15 px) 9 vs 18.1 and 6.1. This also gives A14 its correct explanation.
- **With the first and last rune of each line removed, the pre-registered T162 family no longer passes:** max z 3.71, family P 0.07
  (null 95% 3.79). Column parity is still the top cell; logged as a sub-threshold residue only.
- Solved pages: cipher and key at line starts show nothing (P 0.22-0.77; low power); plaintext col 0 vs col 1 differs (P 0.002) as any text
  does. Test C (decoding the line-start runes) dropped, since col 0 is explained.

**Verdict:** R29 is a typesetting artifact (character wrap), not a property of the key. Downgraded to residue: in-line column parity,
artifact-cleaned family P 0.07. The geometry lane closes NULL: no page-position, mirror, tiling, ring, path or per-line key.
