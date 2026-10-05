# T201: held Cicada files as a pad starting at any LP2 rune (written 2026-10-03 ~17:25 local, before the LP2 run)

Thread "Architecting the research lab". User asked "what should we try now?" (17:07); first pick.

**Question.** Is any stretch of LP2 (any start rune, any length >= ~150 runes) encrypted with a stretch of a published Cicada file used
as a pad, read forward or backward from any byte, with the LP2 skip rule? T18v swept every pad offset but only for LP2 windows
starting at pages 0, 20 and 40 (and 0, 20 for files > 2 MB), so a pad that starts or restarts elsewhere was not covered.

**Files (the ones held here).** Interconnectedness decoded payload (external/primary/2014-2017/2014/signed_interconnectedness_decoded.bin,
6.66 MB), 761.MP3 (iddqd/2013/02, 4.0 MB), folly (3,368 B; wisdom is identical). Not held, so NOT covered: the 2013 CicadaOS 560.x data
files, 3301.IMG, VMLINUZ, onion page images; LP page images are left out on purpose (low prior, 60 MB).

**Byte to key.** mod (b % 29); rej232 (drop b >= 232, then % 29); low5 (b & 31, drop >= 29); high5 (b >> 3, drop >= 29). Forward and reversed file.
Signs c = p+k, k-p, p-k.

**Instrument.** Smith-Waterman local alignment of all 12,956 LP2 runes against the whole key stream (T211 kernel sw2.c, unigram English
score half letter / half book spelling, exact skip-rule moves with log 0.8, escapes log 0.2). Order-free, so word-shuffled text scores the same.

**Null.** Same alignment of LP2 against byte-shuffled 1 MB and 250 KB slices of each file (mod and rej232, all signs), fitted as
max ~ a + b ln(N); predicted null maximum for each real job's N, plus the observed spread. Gate: a real score above the predicted
null maximum + 4 (about 3 sd of the null maxima) is a candidate, then read by eye.

**Controls.** 6 plants: 300 held-out English runes encrypted with a random slice of each file (2 per file size class, random reduction,
direction and sign, skip rule q 0.8) inserted at random LP2 positions; aligned against a 300 KB window around the slice (or the whole of folly).
Pass: plant score above the full-file predicted null maximum + 4, and the alignment lands on the planted stretch.

**Cost.** About 8.4e7 cells/s per core: 2.7 h on 4 cores for the real run, ~0.5 h nulls. **Odds:** about 0.3%.

**Deviation (2026-10-03 ~19:40 local, mid-run, before finish).** The first nulls used only the mod and rej232 reductions of the two large files, but the files are not uniform bytes, so each reduction has its own skew (the T190 lesson). One real job (Interconnectedness low5, forward, varb) scored 30.1 against a mod/rej232 bar of 29.8: a 119-rune alignment that decrypts to random-level text (trigram -4.17; English about -2.3, random about -4.8). Fix before finishing: null2 adds shuffled-slice nulls for low5 and high5 of both large files and whole-file shuffles of folly for all 4 reductions (3 reps), and finish now fits the bar per reduction. Bar rule (predicted max + 4) unchanged.
After null2 (20:31 local) the per-reduction fits still put that cell at +1.3 over the bar, and two nulls had residuals of +3.0 and +4.6 (folly high5), so the pooled log-fit is not a safe bar for one file's skew. Before filing: null3.py runs 6 whole-stream shuffles of Interconnectedness low5 itself (3 signs x 2), full size. The cell is judged against its own full-size null; the bar rule for all other cells is unchanged.
