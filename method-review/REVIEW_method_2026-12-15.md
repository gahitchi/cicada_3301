# Method review (15 Dec 2026)

Question from the user: is our method sound, and is it worth changing?
Sources read: lab registry (410 records, `lab.py`), tests/ folders, ROOT_CAUSES_2026-11-10.md, T290/REPORT.md, T410 report, project memory.
Two small instrument checks were run for this review (scripts/, under 1 min each). No new LP2 test, no key search.

## Verdict
The core instruments are right and should stay: LP2 against its own shuffles, planted controls, synthetic nulls, the two-halves repeat, raw counts.
What has slipped is the bookkeeping around them: we no longer count how many measures we try, we stopped writing measures down before running, about half of our NULLs carry no power figure, and our nulls model a random book rather than the construction pipeline the user asked us to reconstruct.
So: keep the instruments, change the discipline. A few closed or "resolved" items should be relabelled or rerun (list at the end).

## 1. Measurement (our own counts)

### Registry state
- 410 records, ending at T382. T383-T410 (about 28 tests) are only in memory and reports, not in the registry.
- 264 NULL records: 113 have power from controls at 0.8 or more, 21 between 0.5 and 0.8, 7 below 0.5, 123 have no power figure at all.
- Records with a prereg file: 158 of 410. Lab test folders T312-T382: 2 of about 50 have a prereg (T360, T372). Correction (found while filing T383-T410): most December tests in topic folders were frozen (dukotah-check, math-coverage, brainstorm-five, anend-reversible), so the gap is Oct 20 to Nov 11.
- Results besides NULL: 41 FACT, 35 STRUCTURE, 22 PARTIAL, 24 CHANCE, 9 EXPLAINED, 6 RETRACTED, 2 OVERFIT.

### Step 12 per section (word-length lag-12 correlation, 2,000 within-group shuffles)
| group | words | lag 12 | shuffle spread (sd) |
|---|---|---|---|
| s1 | 158 | -0.029 | 0.082 |
| s2 | 255 | 0.126 | 0.065 |
| s3 | 383 | 0.079 | 0.053 |
| s4 | 437 | 0.157 | 0.050 |
| s5 | 224 | -0.037 | 0.068 |
| s6 | 326 | 0.120 | 0.058 |
| s7 | 378 | 0.003 | 0.052 |
| s8 | 669 | 0.036 | 0.039 |
| s9 | 66 | -0.119 | 0.133 |
| s1-s6 | 1,783 | 0.103 | 0.024 |
| s7-s9 | 1,113 | 0.011 | 0.029 |

- s1-s6 sits about 4.4 shuffle-spreads above its shuffles; this reproduces T341/T373.
- One section is too small to show or deny step 12: the spread for one section (0.05-0.08, s9 0.13) is about as large as the effect itself (0.10). s1 and s5 read below 0, but both are within about 2 spreads of 0.10.
- The s1-s6 vs s7-s9 gap is about 2.4 combined spreads.

### Chance level for the section table (synthetic, not LP2)
5,000 random 9-section x 12-column yes/no tables (column densities drawn between a quarter and three fifths):
- zero-exception "if X then Y" rules (X true in 3-6 sections): median 4 per table, at least 1 in 9 of 10 tables.
- a column that exactly matches odd/even, prime, marked/plain or first-five/last-four (or its reverse): at least one in 711 of 5,000 tables.

### What the two-halves rule can detect
Halving the data shrinks a signal's distance from its shuffles by about 1.4 times. A real signal that sits 3 spreads above its shuffles on the whole book lands about 2.1 spreads above in each half; it then clears a "top 1 in 20 in both halves" bar in only about half of runs. (Arithmetic from the normal curve, not an LP2 count.)

## 2. Others' claims
None used here, except that the user's construction-process rule (8 Dec) and "no outside yardsticks" rule (14 Oct) are taken as the standard to judge against.

## 3. Inference: weak points

1. **No count of tries.** Step 12 was handled well (beat its shuffles at every lag 1-40, so the lag search was paid for). Most later items were not: ledger entries and section-table rules were found by scanning many columns, mirrors, pairings and strata, and are reported as if each were the only thing looked at. The synthetic table above shows that a table of LP2's size produces "zero-exception rules" by itself. Across ~410 tests with bars mostly near "top 1 in 20 of shuffles", about 20 positives would turn up by chance alone; we hold 35 STRUCTURE + 22 PARTIAL and cannot say which of them are the chance ones, because the try counts were not kept.
2. **Measures fixed after looking.** Prereg files disappeared from T312 to T382 (they came back in December). Several leads were then chased with follow-ups chosen on the same data (s5 mirror, line-break tie, title short-then-long before T392 froze it). T392 shows the fix works: freeze, then run.
3. **Halves are used as a pass/fail gate without power.** A failed halves check closes a lane only if each half could have shown it. T396 (S rune 4 vs 7 echoes) and T390 (half B weak) were judged on counts far too small for a half to carry a real signal.
4. **Low-power NULLs counted as closed.** 123 NULLs have no power, 7 below 0.5. Example of a flip that already happened: T273 (titles start with a short word, power 0.2) was filed NULL; T391/T392 later found titles short-then-long with a frozen measure. Low-power NULLs are "not seen", not "not there".
5. **Nulls model a random book, not the build.** Our nulls shuffle LP2 or draw random runes with the skip rule. The user's rule asks for the construction process: plaintext, then word reorder, then additive stream with doublet skip, then layout. When a pattern is compared against a null that skips a stage, a property of the plaintext stage gets read as design (this happened with lag 5: LP1 plaintext already has it, T367; and step 12 is in LP1 plaintext, T373). T359's "book-wide random scramble" (the basis of root cause 1) was never run against the local 12-block alternative and has no power figure, which is why it now clashes with T374.
6. **Never measured.** (a) How a stage of the pipeline would change each statistic (no forward simulator). (b) Sensitivity to transcription: no record checks how a handful of misread runes or word breaks would move doublet, lag-5, lag-6 or step-12 counts. (c) The lab's own replication rate: how many STRUCTURE results held when re-run on fresh material or with a frozen measure.
7. **The 30-minute cap is not the problem.** It caps runs at about 200-2,000 shuffles, which is enough for single measures but too coarse once the number of tries is counted (a family of 40 tries needs a few thousand shuffles to rank the best one). Keep the cap; spend it on the shuffles, not on more variants.

What should stay as it is: own-shuffle nulls, planted controls, synthetic nulls, raw counts with "k of N shuffles" in reports, the split into measurement / others' claims / inference, no key search, the 30-minute cap, one lean thread at a time.

## 4. Recommended changes (at most 5)
1. **Count the family.** Each report names how many measures, lags, strata or columns were tried, and a lead must beat the best of its shuffles over that whole family (as step 12 did over 40 lags). Applied back to the section table, the s5 mirror and the ledger rules.
2. **Freeze first, every time.** A 5-line prereg (measure, null, control, halves split, what counts) written before touching LP2; anything chosen after looking is labelled HINT and needs a frozen rerun before it enters the ledger.
3. **Power before closing.** A lane closes only with a planted-control curve at LP2 size (and per half, if halves decide). Otherwise the record reads UNDERPOWERED, not NULL. `lab.py` should list these.
4. **A pipeline null.** Build one forward simulator of the inferred build: plaintext stand-in (LP1's own solved plaintext, named as an assumption) -> word reorder (none / book-wide / fixed order in 12-word blocks) -> additive stream with the skip coin -> LP2's frames and word breaks. Test step 12, lag 5, lag 6 and the affine excess against what each pipeline variant leaves. This is the user's construction-process rule turned into an instrument.
5. **Bring the registry up to date.** File T383-T410, fill power fields, add family size and "frozen yes/no" to the schema.

## 5. Results that would change or need a rerun
| item | now | under the changed method |
|---|---|---|
| T359 book-wide scramble (root cause 1) | NULL, power unknown | rerun against a 12-block local reorder via the pipeline null; root cause 1 becomes "undecided" until then |
| step 12 "absent in s1 and s5" | open route ("why s5 lacks it") | not established: one section cannot show it; keep only s1-s6 vs s7-s9 (gap ~2.4 spreads) |
| section-table zero-exception rules (ledger 13), s5 mirror | resolved / weak hint | count-the-family check against random tables of the same densities; expect most to drop to hints |
| T273 titles start short | NULL (power 0.2) | superseded by T391/T392 |
| T396 S rune lag-5, T390 half B | closed on halves | relabel UNDERPOWERED (counts too small per half) |
| T230, T239, T250, T252 | NULL with power 0 | relabel UNTESTABLE key-free (no rerun; would be key search) |
| 123 NULLs without power | closed | sort by belief moved; give the top 10 a control curve; rest stay closed but flagged |
| T354/T358 lag-5 echo, T410 affine excess | open / weak | rerun against the pipeline null with LP1 plaintext as stand-in |

## 6. Adopted 15 Dec 2026 19:50 local (user chose all 5). Done the same evening
- Registry: 35 records filed for T-RH and T383-T411 (ids reused on 8 Dec get a suffix, e.g. T399-dukotah). New fields `frozen` and `family_size`, new results UNDERPOWERED and UNTESTABLE (SCHEMA.md). 158 old records with a prereg file marked frozen.
- `python3 lab.py audit`: 171 NULLs lack power of 0.8 or more; 83 of 103 positives were never confirmed with a frozen measure; 60 STRUCTURE/PARTIAL results have no family size. These are the work list, not relabelled in bulk.
- Relabelled: T390, T396, T403, T403-dukotah -> UNDERPOWERED; T230, T239, T250, T252 -> UNTESTABLE; T273 superseded by T391/T392; T359 -> UNDERPOWERED (T411).
- Prereg template (tests/TEMPLATE/prereg.md) now requires measure, family size, null, control curve and halves rule before LP2 is touched.
- Pipeline null: bench/pipeline.py (LP1 plaintext stand-in -> none/book/fixed12/perblock reorder -> additive stream with skip coin -> words). Sanity: 19-26 doublets per 2,977 runes, close to LP2's 86 per 12,956. Golden checks 10/10.
- T411 (first test under the new rules): T359's scramble statistics flag a fixed 12-block reorder in only 28 of 300 runs and do not flag unscrambled LP1 either. T359's "book-wide" verdict was unpowered; root cause 1 is undecided. Report: lab-architecture/tests/T411/REPORT.md.
