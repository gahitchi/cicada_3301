# Review: "Cicada 3301 Complete Research Archive 2026-12-04" (user upload)

Reviewed 4 Dec 2026. Source: user's parallel research line (their page n = our img n+17). 24,575 lines, 565 KB.
Sections 0-15 + Appendix A (3 Dec handoff) are the new synthesis; Appendices B-G are the Sept/Oct handoffs (r10, R4, v2-v6, 13 Sept) plus 3 Nov digest/IRC JSON, which earlier threads already reviewed.
The archive says itself that no new experiment was run for the compilation. Their numbers are kept apart from ours below.

## 1. New to us

- **S rune at within-word lag 5 (their "S/d5")**: 11 pairs in 15 eligible words, the lag-5 echo concentrated on one rune. Community-known: cicada-solvers/aldegonde `rune-s-lag5-echo.md` (in web-sweep/) has the same 11.
- **Affine relation at within-word lag 6**: c[i+6] = (24 - 2*c[i]) mod 29, 77 of 1,267 pairs, first of 841 affine maps in their search. Not in our registry. Possible tie to our unexplained lag-6 equality shortfall (untested; an equality c[i+6]=c[i] under this map needs c=8 only).
- **Doublet gap ordering**: successive gaps between the 86 doublets correlate (+0.380 whole stream).
- **Stage 49 model run** (their numbers): an S-specific generator fits S/d5 but misses affine lag-6 (77 vs ~44) and gap ordering. Their "joint fingerprint" target.
- Reported, not ours: Instar MP3 tone near 15,646 Hz; Interconnectedness waveform reused at sample 11,559,607; p57 (img 74) stippling largely a GIMP Dissolve filter with default seed; p32 (img 49) tree Gaussian smoothing; digest audit 591 hash tests on image variants, 0 matches.
- Nothing on step 12, 12-word blocks, or our open ledger items (copy vs mirror, 13-dot swap, base-60 over hex, why flip, why 9 sections, row-4 gap). Visual reuse notes (paired women mirrored, tablet pixel-identical, five-dot p7/p23 = img 24/40 mirrored) agree with our operations catalogue.

## 2. Contradictions / corrections

- **Their "strongest ISO discovery" (77-byte / five-state marker rule in 560.13) is the known b64.txt filler.** Checked here: bytes 0-64,166 of 560.13 = b64.txt XOR gematria.jpg (ISO_PATTERNS sec. 3). From byte 20,786, b64.txt is the digit string "33010" repeated, in lines of 76 digits + newline = 77 bytes. Their label (p - floor((p-72)/77) + 2) mod 5 equals the position in the "33010" cycle at every one of 40,380 digit bytes in 20,736-61,696 (8,076 per label, 0 exceptions). All 532 newlines sit at p mod 77 = 72 (their 0A enrichment). Their marker tokens (CC30, CF31, CE30, CF33, CC33) are the digit bytes 0x30/0x31/0x33 next to gematria.jpg bytes; count 1,963 = their 1,963. So the rule is forced by the 2013 Twitter-stage files, not a hidden generator. Their lag-35 / lag-70 repeats sit in the same head region; likely the same cause (not checked).
- Word count 2,928 vs our 2,896: not a conflict. 2,928 splits words at page ends; ours joins them. Both reproduce on our data (below).
- "Missing 19" trailing-whitespace: they say archival variants differ and the signature does not cover whitespace. Our 19-skip (2014 spaces) is REAL on the copy we measured; caveat only, not re-checked.

## 3. Cheap checks run here (our atomic/ data, LP2 img 17-72, unsolved)

| Their number | Ours |
|---|---|
| 12,956 runes, 86 doublets | 12,956, 86 |
| lag-5 equal within word 102/2,073 (page-bounded), 104/2,105 (joined) | 102/2,073 and 104/2,105 |
| S/d5 11 | 11 (both word cuts) |
| affine lag-6 77/1,267 (page-bounded), 80/1,290 (joined) | 77/1,267 and 80/1,290 |
| doublet gap correlation +0.380 | +0.38 |
| split at p27: 40/46 doublets, +0.507/+0.200 | our halves img 17-44 / 45-72: 45/41 doublets, +0.518/+0.236 |

Gap ordering mechanism: rank order gives a weaker tie (0.269), log gaps 0.229. Long gaps cluster: 5 of the 7 gaps over 350 runes fall in img 21-35 (553, 390, 400, 712, 537), others img 44-46 (362) and img 53-56 (662). Reads as a slower doublet rate in one stretch of half A rather than a clock. Inference, no null run.

No key search; 77-byte check and LP2 counts took about 15 minutes. Scripts: /tmp/chk77.py, /tmp/lp2chk.py (not kept).
