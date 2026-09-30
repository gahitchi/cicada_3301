# PREREG T110-T112: testing the assumptions whose failure would hide a solution (2026-09-30, written before any real-data statistic)

Thread "Questioning expected test results". Ledger: LEDGER_assumptions_2026-09-30.md. Calibration done so far used synthetic data only
(power numbers below); no statistic of T110-T112 has been computed on the real LP2 stream.
Real stream: atomic/runes.csv (LP2, unsolved, 12,956 runes), word breaks as printed (fplib.WORDLENS).

## T110 Which plaintext languages and collision rules fit the printed word lengths (key-free; assumptions P1, P6, M2b)
- Data: LP2 word-length histogram, bins 1..12 and 13+ (runes).
- Reference corpora (words from the `# text` lines of Universal Dependencies test sets, fetched from GitHub; plus the three Gutenberg English books in
  cipher-fingerprint/corpus and Old English from t37-t40/langs.txt): English (Holmes, Moby-Dick, Pride and Prejudice, UD EWT), Latin (PROIEL, Perseus, ITTB),
  German, French, Spanish, Italian, Dutch, Welsh, Irish, Icelandic (IcePaHC, historical), Swedish, Norwegian, Finnish, Old English (Cairo + langs.txt; small).
- Spelling into runes: (a) letter-level (each letter one rune; accents stripped; K Q -> C, V -> U, Z -> S; thorn/eth/ash one rune), (b) book spelling
  (TH EO NG OE AE IA IO EA merged, as in fplib.runes_of).
- Collision-rule variants applied to each reference distribution: none; skip-plaintext (each rune dropped with r = 0.8/29, zero-length words removed);
  insert-null (each rune followed by an extra rune with r = 0.8/29).
- Statistic: G = 2 sum O ln(O/E) of the LP2 histogram against each reference (add-0.5 smoothing on reference counts), 12 df.
- Readout (pre-stated): (1) rank of all corpus x spelling x variant cells by G; (2) a language "fits at least as well as English" if its best G is below the
  best English G; (3) collision variant: for the best English cell, delta G of skip-plaintext and insert-null vs none. With about 2,700 words, delta G > 10
  is treated as decisive (likelihood ratio > e^5). No P gate: this is a model-comparison readout, reported as such.

## T111 Drift-aware and exact-lag key reuse over every lag (key-free; assumptions M3, M4, M2b)
- (a) Drift-aware: HMM forward (scripts/kr.c). States OFF or ON at lag L (20 <= L <= N-100): rune i shares its key value with rune i+L. ON lag moves +-1 with
  eps1 = 0.028 and +-2 with eps2 = 0.01 per rune (redraw slips at either end), leaves with delta = 0.001; OFF enters a uniformly chosen lag with rho = 0.001.
  Emission ratio E[(c_i - c_{i+L}) mod 29] (the key cancels, leaving the plaintext difference). Three tables: English book-spelling difference distribution,
  English letter-level difference distribution (both from P&P + Moby-Dick; these survive any rearrangement of the plaintext), and equality-only with
  kappa = 2.9/29 (language-free; number-like plaintexts). Statistic: log LR of the whole stream, one per table.
- (b) Exact lag (for skip-plaintext / insert-null rules, where key and ciphertext stay locked): for every lag L in 20..N-100, S_L = sum_i log E[(c_i - c_{i+L})]
  with the English book table and with the equality table; statistic = max over L of (S_L - mean_L)/sd_L computed within the stream. Two statistics.
- Null: 500 ciphertexts from an i.i.d. key with the collision redraw (q 0.8) on held-out Holmes plaintext with the real word lengths (gen 'F1 iid').
  P = (1 + #null >= real) / 501 per statistic. PASS: P < 0.01/5 = 0.002 for any of the five statistics (i.e. real above all 500 nulls).
- Power (synthetic, calibration, to be re-measured with 5 replicates per scenario and reported): English plaintext, drift-aware book table gave log LR
  about 18-22 for period 1,033, 11 for 1,729, 5-6 for 3,301 and page restarts with one seed, 1.4-3 for 3,301 under adv2, about 0 for a single reused stretch
  of 600-1,500 runes; nulls -0.3..0.3. Equality table detects plaintexts with <= 12 symbols (log LR 18-360), not English. So a null here closes only the
  scenarios its controls detect, and the report will say which.
- If PASS: locate the lag from the ON occupancy, and read the plaintext difference c_i - c_{i+L} along it (a running-key style problem).

## T112 Rerun of the T92 key space with English-free detectors, plus Cicada-number moduli (assumptions P3, P4, P5, P7, P8, M5)
- Key space: k_t = S[o + dir*t] + a (+ ws*W[(t+ph) mod L]), signs c-k / c+k / k-c, rules adv / adv2, beam 32, rule-aware branching (scripts/gab.c = T92's rab.c
  with a new path score). Streams S: primes mod 29 (offsets 0-19,999), (p mod 1033) mod 29 and (p mod 3301) mod 29 (offsets 0-4,999, new), primes mod 29
  + DIVINITY or FIRFUMFERENFE at every phase and both signs (offsets 0-499). 62 starts (T92's page, segment and red-heading starts).
- Stage 1 (language-free): the beam keeps the paths with the most equal-rune pairs; the score is IoC x 29 over the first 150 runes; abandon at 75 runes
  below 1.10. Keep the top 2,000 candidates.
- Stage 2: decode 300 runes and compute four detectors: IoC x 29 (survives every layer listed), English unigram (mean log ratio vs uniform, max of letter and
  book spelling; survives anagram, transposition, reversal), reversed-text trigram (max of letter and book), forward trigram (as before, for reference).
  Synthetic 300-rune ranges (20 samples each): random IoC 0.94-1.09, uni -1.15..-0.60, rev -5.22..-4.58; English, anagram, columnar, reversed,
  substitution, Latin, German, digits all have IoC >= 1.53; uni >= 0.33 for everything except substitution and digits; rev -2.39..-2.15 for reversed English.
- PASS (fixed before running): any candidate with IoC >= 1.40, or uni >= 0.10, or rev >= -3.0, and above the best value of that detector in the null run.
- Null run: the same pipeline on a synthetic ciphertext (i.i.d. key + redraw on held-out Holmes) at 16 of the 62 starts (every 4th), to price the search-selected
  extremes (the full-size null would take about 2.3 hours more; a quarter-size null understates the extreme slightly, so the fixed bars above also apply).
- Positive controls, built the irrational way (must all pass before the real run is read): 8 plants of 300 runes at random starts, one per plaintext class:
  English in order, English with each word's letters shuffled, English through a 7-column keyed transposition, English reversed, English through a random
  monoalphabetic substitution, Latin (UD PROIEL), German (UD GSD), random digits written with 10 runes. Each is encrypted with a random key from the searched
  space (stream, offset, direction, sign, shift, rule; two with a word-key sum) and the collision rule at q 0.8. Search restricted to the plant's start.
  PASS if the planted key is the top candidate on IoC and passes the bar on at least one detector.
- T112b (weak, recorded as such): re-score T92's stored top candidates (cipher-fingerprint/results/t92/real.json and null.json) with the stage-2 detectors.
  They were selected by English trigrams at stage 1, so this cannot recover a non-English plaintext; it only checks the stored lists.

## Amendment 1 (before any real-data run of T111)
T111 (b): the within-stream z over lags would drift with lag length, so each lag is standardised analytically instead:
z_L = (S_L - (n-L) mu0) / (sqrt(n-L) sd0), with mu0 and sd0 the mean and sd of log E over the 29 differences (uniform null). Statistic = max over L.
"Locked" controls: key index advances exactly once per printed rune (skip-plaintext reusing the key value; a null that consumes the key position).

## Amendment 2 (after the first control run, before any real run of T112)
First control run failed 8/8 for two pipeline faults, not detector faults: (1) at stage 2 a stream read below index 0 made the decoder return an empty
plaintext, scored as all-F (IoC 29); the decoder now keeps the decoded prefix and stage 2 needs at least 100 runes. (2) IoC is blind to the constant
shift a and to negation (c-k vs k-c), so "planted key is top" is judged up to those; ties on IoC are broken by the unigram and reversed-trigram scores.
The anagram control had already found the right key up to a. Controls re-run with the same seeds.

## Amendment 3 (after the first real run, before reading any decode)
The last start (rune 12,880, LP2 p54) has only 76 runes left, fewer than the 150-rune stage-1 window. Its short IoC is noisy (up to 1.74 by chance) and
all 2,000 kept candidates came from it, so stage 2 had nothing to score. Fix: a start needs a full 150-rune window (61 starts). The real search is re-run.
The 76-rune tail stays covered only by T92 (60-rune stage 1). First run kept as results/t112/real_v1_shortstart.*.

## Amendment 4 (after the null run, before the corrected real run finished)
Some decodes stop early when the stream index runs out (dir -1, small offset); their IoC over 100-150 runes is noisy (null best 1.50 at n = 138, above the
fixed 1.40 bar meant for 300 runes). The IoC criterion is therefore judged as z = (IoC - 1) / sqrt(56 / (n (n - 1))) (random runes, n decoded runes),
PASS bar z >= 12 (English at 300 runes is about z 30; the fixed 1.40 at n = 300 is z 16) and above the null run's best z. The uni and rev bars are unchanged
but apply only to decodes with n >= 250.
T112b: T92's stored lists hold only 12 (real) and 11 (null) candidates; re-scored best IoC 1.17 (real) vs 1.14 (null), uni -0.64 vs -0.37, rev -4.55 vs -4.57. Nothing.
