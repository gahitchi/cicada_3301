# Liber Primus: the "original PDF" and how the pages were made (2026-09-28)

Source images: rtkd/iddqd `liber-primus__images--full/00.jpg … 74.jpg` (75 files, 2400×3600).
Tools used here: Pillow, Ghostscript 10.02 (for reference renders), OutGuess 0.4 (Ubuntu), the Ghostscript
source history on raw.githubusercontent.com/ArtifexSoftware/ghostpdl. Scripts and data are in this folder.

## 1. Is there an original PDF?

No PDF, source file or font was ever released, as far as can be found.
- The 2014 puzzle served the pages only as JPEGs, across seven onion services (LP1 in pieces in Jan 2014,
  LP2 as `0.jpg … 57.jpg` on ky2khlqdf7qdznac.onion). Source: scream314/cicada3301 `2014.md`.
- archive.org item `liber-primus` (2020) is a 9 MB zip of the same images, re-compressed (smaller than the 50 MB originals).
- "The Complete Liber Primus" (Kowatsch, CreateSpace, 2018, ISBN 9781987441260) is a third-party print made from the JPEGs.
- Scribd/InstaPDF "Liber Primus PDF" files are fan compilations of the JPEGs.
Not reachable from here: the fandom wiki (402), web.archive.org, github.com tree pages (robots). The iddqd `ttf/`
and `2014/05/` folders could not be listed; they are worth a look from a normal browser.

So the PDF can only be reconstructed from what the JPEGs still carry. That is what the rest of this report does.

## 2. Three encoder families (checked, all 75 files)

| Family | Files | JFIF density | Quality | Huffman | ICC | Meaning |
|---|---|---|---|---|---|---|
| A: OutGuess output | 00 01 02 13 (Q100), 03 08 10 11 12 (Q75) | 0 (1:1, no dpi) | 100 or 75 | standard tables | none | re-encoded by OutGuess |
| B: LP1 renders | 04 05 06 07 09 14 15 16, and the hidden image inside 05 | 400 dpi | 92 | optimized | none | render, then optimize |
| C: LP2 renders | 17–74 | 400 dpi | 92 | optimized | Artifex sRGB (2011) | render, then optimize |

- Family A is exactly the set of OutGuess carriers. `outguess -r` (no key) returns the known PGP-signed
  messages from all nine (00–02: 2899 B; 03: 31809 B "Let the text guide you"; 08: 140 B "For those who have
  fallen behind"; 10–13: 1234 B "Create one Tor hidden service"). A reference file pushed through OutGuess here
  gets exactly family A's fingerprint (density 0, standard tables, Q75 default or Q100 with `-p 100`).
  **Consequence:** no LP2 page went through OutGuess. This agrees with v7 addendum Part 4G (the "58152" header is a margin artifact).
- 05.jpg has 336,713 bytes after its end marker: a byte-reversed JPEG (the known hidden LP1 page with the
  272/138/131/151 square). It has family B's fingerprint, so it came out of the same pipeline and batch as LP1.

## 3. The renderer was Ghostscript 9.05 or later (checked)

- The ICC profile in every LP2 page (md5 e409cef1…, 2576 B, "Artifex Software sRGB ICC Profile", ©2011)
  is byte-identical to `default_rgb.icc` shipped in Ghostscript 9.04 through 9.2x.
  9.00–9.02 ship a different file (3144 B); 9.50+ ship another (md5 27d2435a).
- Ghostscript's JPEG device only started writing the ICC profile in 9.05 (`gdevjpeg.c`, "Add in ICC profile",
  absent in 9.04). So the LP2 pages were rendered by Ghostscript **9.05–9.2x**. With the January 2014 release,
  that means 9.05 (Feb 2012) to 9.10 (Aug 2013), the versions in Debian wheezy / Ubuntu 12.04–13.10 (inferred).
- 6×9 in at 400 dpi = 2400×3600, 2×2 chroma subsampling, JFIF 1.01 with 400 dpi: all match `gs -sDEVICE=jpeg -r400`.
- Quality 92 is not Ghostscript's default (75), so it was set on purpose (`-dJPEGQ=92`) or by a later re-encode.

## 4. A second tool touched every rendered page (checked facts, inferred tool)

- Ghostscript never writes optimized Huffman tables. Every family B and C file has them, so every page passed
  through an optimizer or re-encoder afterwards (jpegtran/jpegoptim `-optimize`, or ImageMagick, which optimizes by default).
- 23 LP2 pages are single-channel grayscale **but still carry the sRGB profile**. Ghostscript 9.x only embeds a
  profile whose channel count matches, so it cannot write this. A later step converted them to gray and kept
  the markers (for example `jpegtran -grayscale -copy all`, or ImageMagick).
  Gray pages: 33–38, 41, 42, 45–48, 58–65, 67–69. They come in runs, which looks like batch work.
  Page 18 is fully neutral (every pixel R=G=B) yet stored as RGB, so the gray step was not automatic per page (inferred).
- LP1 family B has no profile at all: either rendered with Ghostscript ≤ 9.04 (for example 8.71 on Debian squeeze)
  or stripped by the optimizer. Either way LP1 and LP2 were processed differently.

## 5. The page layout is mechanical (checked)

Measured on 29 LP2 pages whose text lines align 1:1 with the master transcription (325 lines):
- Every text page uses the same frame: left edge at x = 600 px = **1.50 in**, first line top at y = 673,
  baseline pitch **188.34 px = 33.90 pt**, identical to the pixel on all plain pages. Text width limit ≈ 1200 px = **3.00 in**.
- **Fixed advance widths.** One width per rune explains 307 of 325 line lengths with an RMS error of 1.6 px
  (0.3 pt). So there is no justification, no kerning and no letter-spacing. Widths (px at 400 dpi) run from ᛁ 15.5
  and the word dot 15.9, through ᚠ/ᚱ/ᚪ ≈ 38, up to ᛉ 67.9 and ᛠ 88.6 (`adv.json`).
- **Greedy character wrap.** Lines break in the middle of words and ignore the word dots as break points.
  For 476 of 498 line breaks that are not paragraph ends, the line fits in 1200 px and adding the next rune
  would overflow it. The other 22 are on pages with drop caps, artwork or number blocks.
  That is what a layout engine does with one long string that has no spaces, or what a simple script does.
  It also explains the earlier "line-start runes are wide" finding: a wide rune is the one most likely not to fit.
  That bias is a typesetting artifact, not part of the cipher.
- The 18 lines that don't fit are explained by marks missing from the master transcription: apostrophes and quotes
  inside lines (for example image 38 line 2, image 52 line 4, image 60 line 1), clause marks moved across line breaks,
  and one unmarked wide space (image 37 line 7). No rune misreadings were found this way.

## 6. What this says about "a script generated the runes"

- The layout is fully consistent with automated typesetting: a fixed template, fixed advances and a greedy wrap.
  The metadata can't tell a script (reportlab, PostScript or TeX output fed to Ghostscript) from a DTP program
  given unbreakable text. The PDF's producer string and font names were lost when it was rasterized.
- The rune font has apostrophe and quotation glyphs, which fits a Latin-keyed rune font typed as ordinary text (inferred).
- Nothing in the file structure carries key material. OutGuess only touches LP1 (family A), and the LP2 JPEGs
  are plain renders plus an optimize pass.

## 7. Leads that remain

1. List iddqd `ttf/` and `2014/05/` from a normal browser. If `ttf/` is a community rebuild, its advance widths
   can be checked against `adv.json`. If it is Cicada's own font, it would name the font.
2. The fandom "2014 CICADA 3301 DATA DUMP" page (blocked here) may list original file names, sizes and hashes.
3. Rune transcription check: `fit.py` residuals flag lines where the image and the transcription disagree by
   one glyph width. All flagged lines were punctuation, but running it on the decorated pages (with better line
   segmentation) would audit the rest.
