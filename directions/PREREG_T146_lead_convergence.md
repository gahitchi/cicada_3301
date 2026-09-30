# PREREG T146: do the logged leads point to the same places?

Thread "Where to move next", 2026-10-01 about 16:00 UTC (18:00 UTC+2). The coordinator relayed the user's "move in the direction you prefer" with this task: test whether the project's sub-threshold leads converge (shared positions, symmetric placement around a common centre, or matching spacings) beyond chance. Positions were mapped before any statistic was computed. Two facts were noted while mapping, and both are recorded here before the test: the 10,3,7,3 shape sits 8 and 12 words before the quotes (found by looking there), and the IACS heading follows the three-dot figure (layout).

## 1. Leads and their stream positions (unsolved LP2 stream, 12,956 runes; page = atomic 'page' numbering)
Inclusion: every logged lead (residue ledger R1-R28, change-log residues, T143-T151) that names specific places in the unsolved stream. Closed-as-chance leads are kept, since the question is whether chance-level leads line up. Excluded, with reasons:
- No location (global statistics): R1/R2 redraw rule, R3 (a lag, used in §3 S3), R4 page dispersion, R5 (solved text), R10, R11, R20 (pooled over pages), lag-1 chi², T151c (its P 0.024 is pooled over all pages, so no single page carries it).
- Not in the cipher stream: R7, R12, R13, R15-R19, R21-R23, R25-R27.
- Location ambiguous in the records: the T88 39|40 seam.
- Closed as layout: R29 line heads (Geometry thread).

| Lead | Source | Anchors (stream index) | Status |
|---|---|---|---|
| A | R8 same-split 5-gram repeats (T82) | pairs 5448/12001, 6555/12950 (DJU-BEI), 6985/8016, 10671/12764 | sub-threshold, P ~0.03 |
| B | Shared quote opening 5,7,2,3,4 (T144) | 9811 (p55), 12522 (p68) | post-hoc lead, P ~6e-4 |
| (B') | 10,3,7,3 shape (T144 note) | 9777, 12464 | **merged into B**: found by looking next to B, so not independent |
| C | Mirrored key centre (T151, being verified in the sacred-numbers thread) | 3162 (pair sum 6318-6333); track 1865-3041 / 3283-4468 (descriptive only) | PASS at P 1/201, under re-check |
| D | IACS → WRONG (R6) and the 7:8 three-dot figures | 8059 (figure opening the 1,460-rune section), 9519 (IACS / second figure) | exploratory / fact |
| E | Kybalion reversed 11-word run (T143) | interval 7236-7268 (LP2 words 1620-1630) | logged, P 0.010 = null max |
| F | IT'S key progression 3,2,1 (T89 discovery) | 8513 (page 50) | closed, transfer failed |
| G | In-word lag-5 equalities (R28) | 104 positions | sub-threshold (P 0.007 in-sample) |

Spacings used in S3 (each lead's internal distances):
- A: 6553, 6395, 1031, 2093.
- B: 2711.
- D: 1460.
- R3 lag: 142.
- R28 lag: 5.
- R24 segment sizes: 729, 1145, 1729, 9, 1894, 1021, 1524, 1589, 3316.

## 2. Null: random placement
- Each lead A-F is shifted rigidly (internal spacing kept) by an independent offset, uniform over all positions that keep it inside the stream.
- Lead G is shifted cyclically by a uniform offset.
- Spacings (S3) are redrawn independently: lead spacings as distances between two uniform points; the lag 142 uniform on 2-200 (the scanned range); the lag 5 uniform on 1-12; segment sizes as a random 9-part split of the stream.
- 20,000 null draws.

## 3. Statistics (fixed now)
- **S1 shared places:** the number of lead pairs among A-F whose closest anchors (or interval) are within 22 runes (about one line).
- **S2 common centre:** take all anchor pairs (within or across leads A-F) with their sum a + b. Score the maximum, over any centre, of the number of anchor pairs whose sum lies within ±10 of twice the centre (midpoint within ±5), counting at most one pair per lead combination.
- **S2m mirror centre:** the same count fixed at the mirror's pair sum (6308-6343), leaving lead C out.
- **S3 spacings:** the number of spacing pairs from different leads that are equal within ±2 runes.
- **S5 lag-5 events at other leads:** the number of lag-5 events within ±22 runes of an anchor of A-F.

## 4. Decision
- Each statistic gets an upper-tail P from the null.
- **Family P** = the share of null draws whose smallest P (over the 5 statistics, computed against the same null) is at most the real smallest P.
- **PASS:** family P < 0.01. The statistic driving it, and the positions involved, are then reported for reading.
- If C fails its re-check in the sacred-numbers thread, S2m and C's role in S1/S2 are reported both with and without C.

## 5. Controls (power, run before the real statistic is read)
1. Co-location: B placed 10 runes from an A anchor, D 10 runes from C, and F 10 runes from E.
2. Common centre: B, D and one A pair each re-centred within ±2 runes of one centre.
3. Spacing: D's 1460 set to 2712 (matches B) and one A spacing set to 1729 (matches R24).
Each control should reach family P < 0.01. The power is reported as the P values.

## 6. Run length and odds
- Seconds to minutes; no long run.
- Odds (judgement): low. Most of these leads have already gone away on retest, and a few chance coincidences among about 20 anchors are expected.
- A pass would be the first sign that the residues share one cause.

## Amendment (2026-10-01 16:06 UTC, 18:06 UTC+2; after the controls, before the real statistic was computed)
The null and the controls gave (seed 146, 20,000 draws):
- Null means / 99th percentiles: S1 0.30 / 2; S2 2.37 / 4; S2m 0.10 / 1; S3 0.12 / 1; S5 5.55 / 12.
- Control 1 (co-location, 3 lead pairs within 10 runes): S1 = 3, P 0.004; **family P 0.008, PASS**.
- Control 2 (common centre, 3 leads around one centre): S2 = 3, P 0.34; family P 0.70, **FAIL**. With about 100 anchor-pair sums scattered over 2N, a chance centre already collects 2-4 pairs, so a planted 3-lead centre is invisible.
- Control 3 (spacing, 2 cross-lead equalities): S3 = 2, P 0.006; family P 0.013, **FAIL** (just above the bar, diluted by the 5-statistic family).
The registered test is kept unchanged; nothing is re-tuned after seeing these. The result will be read as: able to see about 3 leads sharing places; borderline for 2 matching spacings; blind to a common centre among 3 leads. A centre would need about 5 leads to show (judgement, not run).

## Results (2026-10-01 16:07 UTC, 18:07 UTC+2): NULL, family P 0.62

| Statistic | Real | Null mean / q99 | P |
|---|---|---|---|
| S1 shared places (lead pairs within 22 runes) | 0 | 0.30 / 2 | 1.0 |
| S2 common centre (max pairs per centre) | 2 | 2.37 / 4 | 1.0 |
| S2m pairs at the mirror sum 6308-6343 | 0 | 0.10 / 1 | 1.0 |
| S3 cross-lead equal spacings (±2) | 0 | 0.12 / 1 | 1.0 |
| S5 lag-5 events within 22 runes of an anchor | 7 | 5.55 / 12 | 0.33 |

- **Family P 0.615** (0.624 without lead C). NULL; with C or without it, the answer is the same, so the mirror re-check in the sacred-numbers thread does not change this result.
- Closest lead pairs (descriptive): R8 anchor 8016 is 43 runes before the three-dot figure at 8059 (A-D; both on page 48, img 50, lines 3 and 5); the next closest pairs are 242 runes (A-B) and 251 runes (A-E). No two leads share a line.
- No anchor pair from other leads sums to the mirror's 6308-6343 (none within 6200-6450 at all).
- Nearest spacings: R8's 1031 vs the R24 segment 1021 (10 apart, outside ±2), and R24's 9-rune segment vs the lag 5.
- Lag-5 events near anchors: 5454, 5456 (R8 5448), 6541, 6576 (R8 6555), 7215 (Kybalion run 7236), 12940, 12941 (R8 12950). Seven, against 5.5 expected.
- **Reading:** the logged leads sit in unrelated places. If they share one cause, it does not show as shared positions (the test could see that), and it cannot be ruled out as a common centre or as matching spacings (weak power there, see the amendment).
- Files: t146/controls.json, t146/t146.json; script scripts/t146_lead_convergence.py.
