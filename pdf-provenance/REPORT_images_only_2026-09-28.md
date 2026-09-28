# Liber Primus page images: what the pixels and JPEG data hold (2026-09-28)

This builds on `REPORT_pdf_provenance_2026-09-28.md`, the encoder families and Ghostscript dating.
The images are rtkd/iddqd `liber-primus__images--full/NN.jpg`. The scripts are in this folder.

## 1. Bit-exact rebuild: most text is proven free of hidden data (checked)

Method (`rerender.py`, `rgbfit.py`): decode a page, snap every pixel to pure white, black or red,
re-encode it with libjpeg using the page's own quantization tables, then compare every DCT coefficient.
- **Images 33, 34, 35, 36, 37, 45, 46, 47 and 48 match exactly: all 135,000 luma blocks, every coefficient.**
  So each of these pages is a single, first-generation encode of a pure black-and-white raster, and no JPEG-domain
  stego of any kind (OutGuess, JSteg, F5, steghide) can be present. The later optimizer step was lossless
  (Huffman only), not an ImageMagick-style re-encode. It also gives back the exact raster Ghostscript drew.
- The same holds for red pages when the red is **#C00000 (192,0,0)**. #C00000 is the "Dark Red" in the
  Microsoft Office standard palette; that is an inference, since other tools can produce it too.
  Image 74 is exact except for 4 chroma blocks, and image 40 except for its artwork circles.
- Across LP2, the only blocks that don't reproduce are: raster artwork (vines, crosses, trees, cicadas),
  the black circles of the dot figures, a few red/black chroma-rounding blocks, Latin digits, and the quote marks
  in §3. List: `regions.json`. No text region holds anything else.

## 2. Glyph micro-spacing carries no signal (checked)

On the 9 exact pages, 1,538 glyph left edges were fitted with fixed advances, a per-rune side bearing and a
per-line origin (`micro.py`). RMS residual 0.38 px, max 1.13 px, one smooth hump: that is just pixel rounding.
No bimodal offsets, so there is no hidden spacing channel. Fitted advances are in the script output.

## 3. Quote marks: a layer the master transcription loses (checked)

Two glyph kinds render differently from the runes. The runes, word dots and clause marks are hard-edged
(no anti-aliasing), and so are the section dot marks. The apostrophe (11–12 × 39 px) and the double quote
(two apostrophes 20 px apart) are anti-aliased, as are the Latin digits on 27, 53–55 and 66–68. So they were
drawn by a different font or mechanism. The likely reading: the rune font had no quote glyphs and the typesetter
fell back to another font (inferred).

Found in LP2 (placement ±1 rune; `quote_marks.json`):

| Image | Line | Mark | Context (transcription, mark inserted) |
|---|---|---|---|
| 21 | 8 | ' | ᛏᛉᛚᛏ-ᛗᛉᛁ **'** ᚹ.ᛄᛋ |
| 38 | 2 | ' | ᛒᛇᚩᛁᛈ-ᚫᚩ **'** ᚣ-ᛡᚣ |
| 52 | 4 | ' | ᚪᚩᚷᚹᛚ.ᛈᛖ **'** ᛏ-ᛄᛉ |
| 58 | 10 | ' | ᛋᚣᛁᛝ-ᛉᛚᛄ **'** ᚳ-ᛖᚣ |
| 23 | ? | " | line not on the standard grid |
| 24 | 1 | " | ᛋᚳᚢᚳᚩᛡ **"** -ᛚᚳᛄ |
| 39 | 4 | " (open) | ᛗᛁᚾᚪᛞ- **"** ᛡᛖᚩ- |
| 39 | 5 | " (close) | ᛟᛠᛠᚪ **"** .ᛇᛉᚣ |
| 57 | 4 | " (open) | ᛝ. **"** ᛠᛈᛚ- |
| 57 | 5 | " (close) | ᛠᛝᛖᚱ **"** -ᚾᛈ |
| 57 | 9 | " (open) | ᚾᛏ- **"** ᚠᛞᚱ |
| 57 | ? | " | x 1558, y 2663 |
| 59 | 3 | " (open) | ᛈᛁ. **"** ᚠᚳᚦ |
| 59 | 6 | " ×2 | ᚾᚠᛁᛝ **"** .ᛏ **"** |
| 60 | 1 | " (close) | ᚷᛚᚣᚹᛟ **"** - |
| 70 | 3 | " (open) | ᛄᛟ. **"** ᛠᛉᚣ |
| 70 | 6 | " (close) | ᛇᚢᛒ **"** -ᛗᛏ |

- **Positive control (solved text):** LP1 images 14–15 (the Koan, which has dialogue) use the same glyph:
  7 double quotes and 1 apostrophe. The apostrophe sits in `ᛁ·ᚱᚹᚾ'ᛒ`, which is "I DON'T": three runes, the mark, one rune.
  So in solved text these marks are plaintext punctuation that the cipher left in place.
- **Cribs (inferred):** all four LP2 apostrophes are followed by exactly one rune and then a word break, the
  shape of English contractions ('T, 'S, 'D, 'M). Double quotes open right after a word or clause mark and close
  right before one, so they mark spans of quoted speech. Neither the master transcription nor the uploaded
  research files mention these marks.

## 4. Other checks

- **Colored pixels on "neutral" pages:** all are red section dot marks, red rune headings or red numerals. Three
  dot-mark variants: an 11-dot one (LP1 only), a 13-dot one (LP2) and a 10-dot one (LP1 10–12 and LP2 images 53, 66, 73).
- **Faint marks in white space:** no isolated non-white pixels away from ink on any text page. The only hits are
  artwork edges.
- **05.jpg trailer:** the 336,713 bytes after the end marker are, byte-reversed, a JPEG (the hidden 1033 square page,
  same pipeline as LP1) followed by **360 bytes of hex-encoded ASCII**, the square in numbers (`05_interstitial_square.txt`):
  ```
  272 138 341 131 151 / 366 199 130 320 18 / 226 245 91 245 226 / 18 320 130 199 366 / 151 131 341 138 272
  ```
  Every row sums to 1033. The hidden JPEG has no OutGuess payload (only the usual 58152 margin header) and nothing after it.
- **Gray vs RGB pages:** the gray pages come in runs, and image 18 is fully neutral yet RGB. That points to per-batch
  handling, not an automatic step (inferred).

## 5. Artwork copies (checked)

Repeated ornaments were compared DCT block by block (`regions.json` art blocks):
- Vine borders on 57–72: byte-identical on all 16 pages, apart from blocks where text or numbers touch them (66–68, 70, 71 at 98.6–99.7%).
- Crosses 18 = 19; scroll borders 21 = 22 = 23 = 24; left tree 27 = 29 = 31; right tree 26 = 28 = 30; mayflies 41 ≈ 43 (99.3%): all identical.
- The copy on the first page of each run differs: 17 vs 18, 20 vs 21, 25 vs 27, 42 vs 43. The pixel differences
  trace only the outlines of the same drawing, the signature of a sub-pixel shift or a re-placed image, not new
  content. Page 17 also has a small extra top ornament.
So only the first-of-run art copies and the one-off drawings (the tree on 49, the cicadas, the dot circles) can't be
compared to a twin. Any hidden data in the artwork would have to live there.
