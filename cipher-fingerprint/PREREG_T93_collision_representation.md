# T93 What did the doublet check compare? (pre-registered 2026-09-30, before the pair table was built)

Idea (coordinator, from the user's "make progress" ask): the skip-on-collision check may have run on a Latin (or other) representation of the runes,
not on rune identity. That could explain the ~19% of doublets that survive (for example, all 7 two-letter runes surviving is 7/29 = 24%),
and it predicts exactly which non-identical pairs are also suppressed.

## Data
Unsolved LP2 stream (12,956 runes), all 12,955 adjacent pairs across word and line breaks (the suppression is the same across breaks, T91).
Table O[a][b]; expected E[a][b] = row_a * col_b / 12,955 (about 15.4 per cell).

## Representations (each gives the set S of ordered pairs (prev, new) the check would call a collision)
Latin names as in the Gematria Primus: F U TH O R C G W H N I J EO P X S T B E M L NG OE D A AE Y IA EA.
- R1 rune index / Gematria value / full name / Unicode code point: S = the 29 diagonal cells (these are all the same rule).
- R2 last letter of prev == first letter of new (canonical names). Variants: R2b NG written ING, IA written IO, C written K, X written ks is ignored (X), 
  R2c both NG/ING and IA/IO counted (any spelling triggers).
- R3 first letter == first letter.  R4 last letter == last letter.
- R5 any shared letter.
- R6 Old English rune-name first letter (feoh ur thorn os rad cen gyfu wynn haegl nyd is ger eoh peorth eolhx sigel tir beorc eh mann lagu ing ethel daeg ac aesc yr ior ear).
- R7 UTF-8 last byte (code point mod 64): U+16A0.. rune pairs 64 apart collide (for example feoh U+16A0 and ear U+16E0).
- R8 transliteration to one letter per rune (first letter) compared as strings, i.e. same as R3 (listed for completeness).
- R9 lower-case letter string equality after the page font's ligatures (TH as one glyph) = R1.

## Statistic
For each R, fit a two-rate Poisson model: cells in S at rate s*E, all other cells at rate r*E (r close to 1). Report s (suppression inside S), the
O/E of the diagonal cells that R spares, and the O/E of the off-diagonal cells R suppresses, plus the log-likelihood gain over R1.
An exact fit means: s near the observed doublet survival floor in all S cells, spared diagonal cells at O/E ~1, and suppressed off-diagonal cells well below 1.
Null: 2,000 surrogates (i.i.d. key + index-equality redraw with the fitted q, real word lengths, P&P plaintext); the representation's LL gain over R1 is
compared with its surrogate distribution. PASS for R != R1: gain above every surrogate (P < 0.0005) and its spared diagonal cells at O/E > 0.6 jointly.
Negative control: the solved sections (LP1 + LP2 solved, which used no skip rule: their doublets are 0.7-0.9x), same table; no R should show s < 0.6.
If a representation passes: rebuild rab.c with that exact collision test and rerun the T92 stream search with it.
