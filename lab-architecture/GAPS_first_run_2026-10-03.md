# First run of the test map and belief tree (2026-10-03, ~13:20 local)

Registry: 217 records in `registry/records/` (about 130 numbered tests, split where one number was used for different tests, plus research-map lanes without a number and 4 unnumbered checks). 118 of them move belief. Validator: 0 problems. Reproduce with `python3 lab.py odds`, `python3 lab.py gaps --by ...` and `python3 lab.py odds --who user`.

## What the numbers say

All numbers below are model outputs that rest on judgement priors (`tree/priors.json`). They are a way to argue about where to look, not measurements.

1. **Most of the remaining belief sits where no instrument can reach.** With the lab's priors: true one-time pad 36%, unpublished key material 29%, an unmodelled derivation 15%. That leaves **15% in places our tests could still reach**. With the user's priors (key inside the book, math-pattern based), it is **45%**.
2. **English in reading order is gone** (T170 plus T192). The plaintext belief left over sits on a whole-text word shuffle (5.3% of all belief), decoy word breaks (4.8%) and a non-English text (2.5%). On those three, the old key sweeps reach only 0.23-0.32 average power, mostly because their records assume ordered English or because of the trigram adjudicator's language blind spot (G1).
3. **Biggest testable gap with our priors: a generator whose skip coin comes from the same generator**, at page 0 (1.1%) and at arbitrary offsets (0.7%). The full 2^32 sweeps (T24, T31) assumed an independent coin, so their power does not carry over. The coin-aware full sweep (T122, about 960 core-hours) was never run. T193 now covers the shuffle-first slice at arbitrary offsets.
4. **Next largest gaps:** Cicada's published files as a pad (0.8%, strongest test T18v), constants and LP numbers as a math stream (0.5%, T190), and Python MT seeded from strings longer than 32 bits (0.4%), which no seed sweep can cover.
5. **With the user's priors, math sequences hold the most testable belief (17%).** Most of it is in two places:
   - **An arbitrary map f(term).** G8 showed this cannot be tested key-free.
   - **The escape rule for a deterministic stream.** T150 tested counting rules, but its weakest rule had only 0.61 power, and our vocabulary filed it under "rigid skip". This is a labelling ambiguity that makes the gap look bigger than it is (see the caveats).

## Bookkeeping problems the back-fill found (none fixed in old folders)

- **Reused test numbers.** T33-T37 and T40-T42 each name two or three different tests from different threads. The registry gives them suffixed ids (T33-math, T33-community, ...).
- **Mislabelled map rows.** Research-map rows J10 and J15 call the reversed-sequence and acrostic tests T66/T67. Their PREREG and REPORT number them T63/T61, and T66/T67 are other tests.
- **Lost scripts.** The PREREG files and scripts for T24-T33 were written to a temporary folder and no longer exist. Only memory notes describe them.
- **The user's T1-T23 exist only inside the uploaded zip.** Their records point into a temporary unzip, so the zip would need a permanent unpacked copy.
- **45 belief-moving tests have no power figure** (the model uses 0.5 for them). T32 and T33-math have about zero power under redraw drift. T151 has 0.44, T176 0.13 and T192 0.54.
- **Partial "secret alphabet" coverage.** In T112, T121, T130 and T131 this covers only fixed substitutions or keyword-mixed alphabets, not an arbitrary reordering. T190 is the only full one.
- **Coin assumption in old sweeps.** The pre-T120 sweeps' power holds only for an independent coin (from the T120 audit).

## Caveats of the model

- **Independent marginals.** Priors are product marginals inside each key class, which is a simplification.
- **Overlap is counted as the strongest test only** (mode `max`). Most tests share the English-trigram adjudicator, so multiplying them would overstate the exclusion. `--mode indep` shows the optimistic version.
- **Strict coverage.** A key test covers only the axis values it names. Where a record leaves something out, we assume the old default: GP alphabet, independent coin, page 0.
- **Shuffle and word-break assumptions.** A whole-text word shuffle done by the same generator moves the key start, so non-offset tests count at half power there. The trigram adjudicator is assumed to see shuffled words at 90% and to ignore word breaks.
- **Math-stream escape rule.** For math streams, "same_generator_coin" should be read as "the escape is decided by the stream itself". That is T150's territory, recorded as rigid_skip. The vocabulary now has `counting_escape`, so T150 can be re-tagged.
