# Review of all work so far: what we may have missed (30 Dec 2026)

Asked: "fully review all the work done till now and check possible misses we hit."
Read: project memory (all notes), registry (`lab.py audit`), method review (15 Dec), community survey (22 Dec), T415-T417 reports and scripts.
Marking: **MEASURED HERE** = counted today on atomic/ (12,956 LP2 runes, 2,896 words). **READING** = interpretation. Halves = first and second half of the LP2 word list (img 17-44 / 45-72). Scripts: `scripts/r1`-`r5`. Registry: T416, T417 filed (were missing), T419 = this review.

## 1. Verdict in four lines

1. **The biggest miss is a reading, not a lane.** T417 called the near-even-word equality excess "the first key-structure trace" (nearby even words sharing a 5-value key). Today's frozen check says no: shared additive keys would also leave the plaintext letter-difference pattern at every other difference, and it is not there, with a check that sees it almost every time at LP2 size. The equality count stands; the key-sharing reading is withdrawn.
2. The step offered on 23 Dec ("line up shared keys to get plaintext differences") would have chased that wrong reading. It should not be run as planned.
3. The parity split itself (73 vs 31 lag-5 echoes) survives everything I threw at it: it is lag 5 only and bit 0 only.
4. Housekeeping misses: T416/T417 were never filed in the registry (fixed), PR 1 has been open since 22 Dec, and three proposed checks were never run (section 4).

## 2. What I re-measured today (MEASURED HERE)

### R1. Is the near-even-word excess a proximity artefact? No.
Aligned equality c1[j] = c2[j], first 5 places, word pairs 1-5 apart vs 6-20 apart:

| Pairs | near | far | near minus far (per 1,000) |
|---|---|---|---|
| even-even, aligned (T417 repro) | 471/11,306 | 1,145/33,264 | +7.2 (half A +7.0, half B +7.6) |
| even-even, **misaligned** places | 950/28,302 | 2,803/82,812 | -0.3 |
| odd-odd, aligned | 375/11,286 | 1,166/33,438 | -1.6 |
| even then odd, aligned | 352/11,054 | 1,166/33,222 | -3.3 |
| odd then even, aligned | 378/10,963 | 1,152/33,421 | 0.0 |
| even-even, word starts a multiple of 5 runes apart | 96/2,105 | 244/6,680 | +9.1 |
| even-even, other start distances | 375/9,201 | 901/26,584 | +6.9 |

So it is aligned, even-with-even only, and not a running-stream period of 5. Identical whole words near each other: 1.

### R2. Is the parity split a bitwise (XOR) effect? No.
A bitwise cipher on 5-bit rune numbers was never in our registry, and integer parity mattering is what such a cipher would give. If it were bitwise, other bits of a word should split the echo too. They do not (label = bit b of the XOR of the word's rune numbers; 2,000 same-length label shuffles):

| Label | echoes (label 0 / label 1) | shuffles as large |
|---|---|---|
| sum parity = bit 0 | 73/1,054 vs 31/1,051 | 0 of 2,000 |
| bit 1 | 54 vs 50 | 1,147 |
| bit 2 | 55 vs 49 | 1,697 |
| bit 3 | 56 vs 48 | 1,858 |
| bit 4 | 56 vs 48 | 690 |

Bitwise lane: checked, not indicated.

### R3. Does the excess look like "reuse the previous even word's key" (T417 toy)? No.
By rank among even words (1 = the next even word), excess equalities: rank 1 165 vs 149 expected; rank 2 159 vs 126; rank 3 103 vs 81; rank 4 36 vs 28. The next even word, which the toy says should carry most of it, carries the least per pair.

### R4. Lag profile by parity class
In-word echoes, even vs odd words: lag 1 31/32, lag 2 126/126, lag 3 97/84, lag 4 70/61, **lag 5 73/31**, lag 6 17/15, lag 7 15/15, lag 8 5/5, lag 9 2/3. Lag 5 is the only lag where the two kinds differ. Pairs of even words with 2+ aligned equal runes: 22 of 2,433 near vs 43 of 7,205 far (about 15 expected): no handful of "clearly shared" pairs to build on.

### R5. Do near even pairs carry plaintext differences? No (frozen before running)
If two words share an additive key, c1 - c2 = p1 - p2 at every aligned place. Then the near-minus-far histogram of (c1 - c2) mod 29 must show the plaintext's letter-difference pattern at d = 1..28, not only at d = 0. Stand-in pattern from LP1's solved plaintext (assumption), strongest at d = 14 and 15.
- LP2 even pairs: agreement with the stand-in pattern r = -0.02 (300 within-class shuffles: 152 as large). Half A -0.22, half B +0.13. XOR version -0.22. Odd control -0.05.
- At d = 14 and 15, where shared keys would push about +5.6 per 1,000, LP2 shows +1.6 and +0.7.
- Power (synthetic at LP2's pair counts): with the share level that the equality excess implies (about 1 in 4 positions), the pattern is detected in 999 of 1,000; with 1 in 10, 653 of 1,000.

**READING.** Something makes nearby even words repeat a rune in the same place, but it is not two words being enciphered with the same additive key over English letters. Candidates that would make equality without differences: the encrypter's redraw choosing from runes it recently emitted; a cipher-side copy; or plaintext that is not English-like at those places. None is tested. This joins the doublet rule and first-rune avoidance as an output-side seam, not a key trace.

## 3. Things that are fine (checked, no miss)
- Parity split: relabel null (0/2,000), label shuffle, both halves, 7 of 8 sections, lag 5 only, bit 0 only.
- Step 12: handled with its lag family; T415 pipeline null shows s1-s6 vs s7-s9 contrast; fixed-block vs none correctly marked untestable.
- Key/generator lanes: closed with power or labelled; the community's 10^10+ decodes cover the rest. No reason to reopen.
- Doublet rule: the near-pair check excludes it (aligned pairs one rune apart: 22 places, 0 equal).

## 4. Misses, ranked by what they could change

1. **T417 key-sharing reading** (section 2, R5). Withdrawn today. Cost of the miss: the next planned step. Fix: done (T417 reading superseded by T419).
2. **Residues never joined.** Proposed 22 Dec, never run: do the even/odd kind, the step-12 words, the lag-6 affine pairs (T410), the doublet-gap order (T390) and the 86 surviving doublets fall on the same words? If they share words, they are one mechanism. One script, a few minutes.
3. **Output-side model of the near-pair equality.** The toy (T416/T417) only has key-side rules. A frozen toy run with "redraw picks among recently emitted runes" would say whether one output rule gives the equality excess, the parity split and the first-rune avoidance together. Under 30 minutes.
4. **Transcription sensitivity never measured** (flagged 15 Dec, still open). Every count rests on one transcription (rtkd master, image-checked). The newest signals sit on small counts (2 of 529; 31 vs 73). One misread rune flips a word's parity class. Misreads would weaken, not create, these splits, so this is lower risk, but it is unmeasured.
5. **Discipline debt** (`lab.py audit`): 83 of 107 positive results never rerun with a frozen measure; 60 without a try count; 171 NULLs with power below 0.8. Mostly older key lanes; the belief-moving ones are step 12 (beat its lag family, fine) and the parity split (found by others' search; family unknown, but the relabel null covers it).
6. **PR 1** (community survey, T416, T417) open and unmerged since 22 Dec; main does not have them.

## 5. Suggested next pick
Item 2 (join the residues), then item 3. Both are structure tests, key-free, and short.
