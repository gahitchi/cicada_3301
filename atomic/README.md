# Liber Primus atomic dataset (2026-09-28)

Every smallest element of the book, one row each, cross-checked against the page images.
Sources: rtkd/iddqd master transcription (`liber-primus__transcription--master.txt`) and the
75 page images `liber-primus__images--full/00.jpg … 74.jpg` (2400×3600, 400 dpi).
Solved plaintext comes from `solved_plaintext_runes.json` in the prior research zip.

## Page numbering

- `page` = transcription page (0–72, split on `%`). `img` = image file number.
- `img = 1` for page 0, `img = page + 2` for pages 1–72. Images 00 ("Liber Primus") and 02 ("Chapter 1 Intus") are title pages with no transcription.
- LP1 = pages 0–14 (images 01, 03–16), all solved. LP2 = pages 15–72 (images 17–74); `lp2_page = page − 15`. Pages 71 (AN END) and 72 (PARABLE) are solved.

## Files

| File | One row per | Key columns |
|---|---|---|
| `chars.csv` | transcription character (21,584), including separators, line/page/paragraph/segment ends, digits and Latin letters | `gid`, `page`, `img`, `line`, `col`, `ch`, `kind`, `segment`, `paragraph`, `x`, `y`, `verify`, `tpl_dist`, `tpl_margin`, `best_match` |
| `runes.csv` | rune (15,933) | all `chars` columns plus `rune_gid`, `rune_in_page`, `value` (0–28), `latin`, `prime`, `word_gid`, `pos_in_word`, `word_len`, `clause_gid`, `red` (share of red ink), `dropcap`, `solved`, `plain_value`, `plain_latin`, `key_diff` = (cipher − plain) mod 29 |
| `words.csv` | word (3,635) | `runes`, `latin`, `length`, `gp_sum`, `split_across_lines`, `plain_latin` |
| `clauses.csv` | clause (262) | `n_runes`, `n_words`, `gp_sum` |
| `lines.csv` | transcribed line (797) | `y` (baseline band centre), `x_start`, `x_end_pred`, `x_end_img`, `width_pred`, `dropcap`, `n_verified` |
| `pages.csv` | page (73 + 2 title pages) | rune/word/line counts, `solved`, `method`, `n_red_runes`, image mode, ink and colour fractions |
| `marks.csv` | ink mark that is not a rune (4,066), found directly in the images | `kind` (word_dot, clause_mark, grid, tick, big_dot, pair, cluster3), `n` dots, `pattern`, `red`, box, linked `page`/`line`/`after_col`/`after_char` |
| `glyph_metrics.json` | glyph | advance width in px (ink-left to ink-left), fitted on 425 exact lines, RMS 0.44 px |
| `derived/align_rows.json` | aligned character | raw forced-alignment output (x, match distance, margin, resync shift) |
| `derived/extras.json` | image token with no transcription character under it | kind, box, colour, position (before / inside / after the line) |
| `derived/lp2_red_spans.json` | red word on an unsolved page | page, line, runes, drop-cap flag |
| `derived/glyph_templates.npz` | glyph | mean 128×106 bitmap per rune and mark (key `u16a0` etc.) |
| `scripts/` | | the pipeline: `comps.py` → `ocr.py` → `fitmetrics.py` → `align.py` → `marks.py` → `gridpat.py` → `build.py` |

## `verify` values

- `ok`: the glyph template of the transcribed character is the best match at its image position (19,381).
- `MISMATCH`: another template matched better (41; all explained, see the report).
- `dropcap`: the large red initial (22).
- `unverified`: a digit or Latin letter inside a located rune line (no template).
- `not_located`: the line was not matched to an image band (number blocks, and 111 runes in LP1 pages 2, 3, 7, 9, 10 set in a smaller font or inside frames). **No LP2 rune is unlocated.**

## Mark kinds

- `word_dot`: one 9–10 px square dot (the transcription's `-`).
- `clause_mark`: four dots in a diamond (the transcription's `.`).
- `grid`: a red (sometimes black) ornament of 10, 11 or 13 dots. The transcription writes it as `.` too. See the report for its three types.
- `tick`: a 40×11 px vertical stroke, alone an apostrophe, in pairs a quotation mark. **The transcription drops these.**
- `big_dot`: 20–30 px round dots in the artwork (the known five-dot groups).
