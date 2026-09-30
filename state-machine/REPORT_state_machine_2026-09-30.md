# The state-machine methodology, checked on the canonical corpus (2026-09-30)

Thread "State-machine methodology". Scripts in `scripts/`, raw results in `results/`, pre-registration in `PREREG_T70-T72.md`.
Corpus: `/mnt/project-files/atomic/words.csv` (PDD body = words 875–1027, 153 words, 690 runes; IACS body = words 2827–2854, 28 words).

## 1. What v9 closed, and how
PDD153 was closed in the v7 addendum (Parts B, C, E, H, I, J; research map F1–F10), by four separate controls:
| Layer | Control | Result |
|---|---|---|
| PDTH as a key | same operator, all 24,389 three-rune keys, top-5000 dictionary | PDTH 3 words; 6.2% of keys do as well (H) |
| Pointer graph (route, 7-cycle, fixed point 29) | graph shape vs all keys | percentiles 0.24–0.86, ordinary random mapping (I) |
| Page numbers → states (self-address, named states, chains with P/M/T steps) | real page order vs 300–1000 shuffled orders | P 0.76–0.97, real book is at or below chance (C, E, J) |
| IACS → WRONG | all keys, top-20k dictionary, 13 headings | p 0.013 one key, ≈0.16 corrected (B) |
| p15 grid, p53 partitions, five-dot clause fold, Mayfly/cuneiform φ=384 | handler-family calibration | at chance; φ=384 pair 0.76%, its literal prediction failed (F7–F10) |
| Per-word key restart | T10, book-wide | excluded for LP2 as a whole |
Not covered by v9: the composite READ|THLNGYM → 66 + WAY → 7 → 80 closure and the GAP mirror closure as joint objects, and the 7:8 three-dot rule as a transferable rule. Those are tested below.

## 2. Anchors reproduced on the canonical corpus (all pass)
EAR (33), WAY (52), READTHLNGYM (55), GAP (143); THLNGYM = 331 → 66; W = 19 → 7, AY = 200 → φ 80; route 66→…→80 (7 steps); cycle 80→…→80; fixed point 29; mirror(147) = 143, GP(GAP) = 157 → 36; IACS word 4 (offset 15) → WRONG.
The atomic corpus and the bundle's transcription agree on every word used.

## 3. T70/T71: are PDTH's closures special? → No
- T70 (descriptive, shapes chosen after seeing PDTH): 16.9% of keys give a READ/WAY-type route closure; 0.95% give the GAP shape; 0.22% give both.
- Those rates mostly track how many English words a key produces. PDTH makes 4 whole words (top 15% of keys). Among keys with exactly 4 words, 2.0% have the GAP shape, 0.6% both.
- T71 (the fair look-elsewhere control): 48 closure shapes of the same kind scored for every key. PDTH satisfies 9; keys average 2.0 ± 2.5; P(≥9) = **0.028** (rank 448 of 24,389). Among keys with 4 words, **7.7%** reach 9. Fails the P < 0.01 gate: the closures follow from having 4 short English words on an ordinary random graph.

## 4. T72: the three-dot rule, transferred (the one prospective prediction) → FAIL
- New measured fact: the book has exactly two three-dot figures, img 50 (LP2 p33) and img 56 (LP2 p39). Gap ratios 0.8734 and 0.8729 (7:8 = 0.875). The img 56 figure is the img 50 figure scaled by 0.469. So 7:8 is real and deliberate as a drawing.
- Frozen rule from IACS: section after the dots, key = red drop-cap heading word, word at body offset 7+8 = 15.
- Applied to img 50 (heading ᛝᚦᛇ · ᛁᚠᚳᛟᛇ, page 48 line 5): body word starts are 0, 6, 13, 17… **No word starts at offset 15.** Under the section-15 rule of no rescue, the prediction fails.
- Across the whole 324-word body, the key ᛝᚦᛇ gives 3 dictionary words (HUE, POT, AUS); a random key gives 3.8 on average.

## 5. T73: IACS on the canonical corpus
1.40% of keys give some ≥4-rune dictionary word on the p39 body (v7: 1.34%). If offset 15 had been fixed in advance, only 0.36% of keys would put a dictionary word there. But offset 15 was read off after WRONG was seen, and its only independent test (T72) failed. It stays exploratory (research map R6).

## 6. Verdict
| Element | Status |
|---|---|
| Canonical anchors, route, cycle, 29 | Reproduce exactly (instrument check) |
| READ\|66 + WAY 7→80 + GAP closure | Chance (T71 P 0.028; 7.7% given four words) |
| IACS → WRONG | Exploratory; offset rule failed its transfer |
| PDTH/IACS structural twin | True as layout: the only two single-word red drop-cap headings in LP2, both on line 6, both second section of the page. No operator effect beyond chance |
| Three-dot 7:8 ratio | Fact (both figures, 0.2%); meaning unknown |
| p15 grid, p53, clause fold, φ=384 | Unchanged from v9 (F7–F10), no new material |

Step 18 was run once (T72) and failed, so there is no surviving rule to predict further LP2 locations with, and no candidate key to send to the crib oracle.
Still untested: what the 7:8 figures select if not a rune offset (a line, a word count, a page), which needs a rule written before looking.
