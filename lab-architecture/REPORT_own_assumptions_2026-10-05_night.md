# Own-assumption block, 4-5 Oct 2026 (20:40-02:45 local)

Lab thread "Architecting the research lab". Each test has a registry record, a research-map line and tests/T23x/. Nothing passed.

| Test | Assumption (own) | Result |
|---|---|---|
| T237 | Key is set by position in a grid: row key + column key. Section 1 as 27x27 (and 9x81, 81x9); printed lines with one column key; per-page column keys | NULL. 27x27: P 0.27, planted keys 3/3 found (LLR 608-688 vs null max 15). Lines: P 0.32, plants 3/3 (LLR ~12,000 vs -46). 9x81 and 81x9 have too little data per key value |
| T238 | The same generator output restarts at every page, clause or printed line, plus any constant per unit; redraw drift modelled | NULL. Pages P 0.77/0.08, clauses 0.68/0.45, lines 0.73/0.50 (vig/beau). Plants 9/9 found (LLR 1,456-10,523 vs null max 60-138). The 13 drop-cap sections are too few to decide |
| T239 | A short pad (729 or 1,024 values) reused in a cycle | No power: the fit cannot find a planted cyclic pad once the drift path is unknown. Periods above 97 stay open |

## What is new
- Two reusable decryption attacks that work under the skip rule: annealed soft EM for grid keys (T237 fitem.py) and a drift HMM with Gibbs start for a key shared across units (T238 hmmfit.py). They turn "untestable key-free" reuse ideas into minutes-to-hours tests.
- T238 closes the open part of T223/T224 (shared key with an arbitrary per-unit shift) for pages, clauses and lines. It does not cover drop-cap sections.

## Still open from this block
- Drop-cap sections with a per-section shift (13 units; needs a stronger fit or a crib).
- Cyclic pads with periods above 97.
- Units that reuse the key from different starting offsets rather than from the start.
