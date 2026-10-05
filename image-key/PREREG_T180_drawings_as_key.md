# T180 The LP2 drawings as the key source (pre-registered 2026-10-02 00:55 local, before any real-data decode)

Idea (user, 2026-10-02 00:31 local): the key is not in the word layout but in the drawings on the pages.

## What earlier work already covered (checked before this test)
- Stego/forensics: OutGuess (920 passphrases), JPEG-domain stego, LSB/EXIF/carving (research map G1-G4; Dukotah stego verdict). Text regions rebuild bit-exactly; only artwork, digits and quote marks do not.
- Repeated art is the same bitmap on every page of a run (pdf-provenance REPORT_images_only §5): vines 57-72, crosses 18=19, scrolls 21-24, trees 26/28/30 and 27/29/31, insects 41-43. So the frames carry no page-by-page information.
- Five dots (24, 40, 73): mirror geometry (R15) used as reading orders (H1). Three-dot figures 50/56: T75 null. Drop caps: Dukotah R22-D null; our T41. p15 grid / p32 numbers: R14 facts, keys tested (J1). Tree raster as convolution kernel (F18). Cuneiform headings: state-machine lane (F10). Border circles (F17). Artist attribution: Dukotah R30-C1 (cicada = Distant 1889 Dundubia splendida photo).
- NOT covered by anyone: the figural motifs (crosses, trees, insects, corpse, wing, lemniscate) coded as data (Dukotah R22-D names this gap); the artwork rasters read as a literal pad; drawing names/counts as generator or cipher seeds.

## Information bound (why a direct reading cannot be the whole key)
A drawing-derived number list is short (tens to a few hundred values). Used directly and repeated, it is a periodic key; periods <= 97 (research map A/B) and reuse at every lag 100-6,500 with drift (T111) are closed. So the drawings can be the key only as (a) a seed or password expanded by a generator, (b) a long raster read pixel by pixel, or (c) a selector of where keys restart. (c) is already inside every sweep: all 61 page, segment and red-heading starts include every motif boundary.

## T180a Drawing words and numbers as seeds
Seeds: motif vocabulary (cross, tree, mayfly, mosquito, cicada, wing, corpse, shroud, vine, spiral, infinity/lemniscate, cuneiform, dots...) and the motif sequence in page order, in the T120 casings plus runes; numbers: element counts, GP sums of these words, dot coordinates in px and pt and their concatenations. Engines unchanged: T120 (10 standard PRNGs, 4 coin models, 61 starts, 3 signs) and T130 (11 crypto streams, 6 byte maps, 3 coin models). Only seeds not already in the T120 list count as new.
Pass: T120 score > 0.00 or T130 score > 0.00 / IoC >= 1.40 (the unchanged T120/T130 bars), then English check.

## T180b Artwork rasters as a literal pad
Distinct drawings (first copy of each run plus every one-off). Binarised (grey < 128), at render scale and downsampled to 72, 96, 150 and 300 dpi. Streams: packed bits row-major and column-major (bytes, MSB first), and per-row / per-column ink counts; forward and reversed. Pad starts at its first unit at each of the 61 starts. Decoded by the T130 engine (same byte maps, coin models, signs, order-free score, IoC stage).
Pass bar: 0.00 score or IoC >= 1.40, and above the maximum of the same search on 20 surrogate ciphertexts (P < 0.05 per family; family P < 0.01 needs the real max above all 20 surrogates plus margin, so any pass goes to English check before claims).
Controls: 6 plants (pads and maps chosen at random, incl. one anagrammed and one substituted plaintext) must come out on top.
