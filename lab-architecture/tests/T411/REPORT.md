# T411: T359's scramble test cannot tell a local 12-block reorder from a book-wide shuffle (15 Dec 2026)

Prereg: prereg.md (written before the run). Scripts: t411.py (frozen), t411_posthoc.py (added after looking, not frozen). Run time under 1 s.

## Measurement (our data)
Pipeline stand-in: LP1 solved plaintext, 739 words in 94 clauses, frames fixed, words refilled (assumption: LP1 plaintext stands in for LP2's).
| | stat a (inside - edge) | stat b (sentence-mean spread) | lag 1 | lag 12 |
|---|---|---|---|---|
| LP1 unscrambled | -0.159 | 5.351 | -0.092 | +0.161 |
| V1 book-wide shuffle, median (97.5th) | +0.005 (+0.207) | 4.789 (6.222) | | |
| V2 fixed 12-block order, median | +0.025 | 5.181 | +0.002 | +0.155 |
| V3 new order per 12-block, median | +0.017 | 5.331 | -0.003 | +0.011 |

- Frozen rule: V2 flagged as "not book-wide" in 28 of 300 runs (a 17, b 14). V3: 30 of 300.
- LP1 unscrambled is not flagged either (a below, b below the 97.5th point).
- LP2 s1-s6 (1,783 words, 104 clauses): a +0.145 (149 of 2,000 shuffles as high), b 6.879 (70 of 2,000 as high); lag 1 +0.005, lag 12 +0.103.
- Post-hoc (not frozen): the low side of a. LP1 unscrambled sits at 77 of 1,000 shuffles as low; V2 falls below the 2.5th point in 11 of 300.

## Inference
- By the frozen rule, power is 28 of 300, far below 0.8. T359's statistics cannot tell a fixed 12-block reorder from a book-wide shuffle. At this size they cannot even tell unscrambled LP1 text from shuffled text.
- So T359's "book-wide random scramble" verdict is UNDERPOWERED. It does not clash with T374's local reading. Root cause 1 ("words refilled from the whole book") is undecided, not supported.
- What does separate V2 from V1 on this stand-in is lag 12 (+0.155 vs about 0), which is the step-12 observation itself. LP2 s1-s6 behaves like V2 on lag 1 and lag 12. That is consistent with a local reorder but does not prove one (T375: word lengths cannot recover the order).
- Caveat: LP1 is about a quarter of LP2's size. At LP2's size the shuffle spread shrinks by about half, but V2's medians sit almost on V1's, so a larger text would not rescue stat a. Stat b moves a little (5.18 vs 4.79) and might gain some power at LP2's size; that would need a larger plaintext stand-in, which we do not hold.
- Not a key search.
