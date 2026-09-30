# T91 Which cipher constructions can produce the unsolved LP2 pages (2026-09-30)

Thread "Which cipher fits the unsolved pages". Pre-registration: PREREG_T91_cipher_fingerprint.md (plus Addendum A, written before its tests ran).
Scripts: scripts/ (fplib.py features and plaintext pools, gen.py the 109 constructions, run_t91.py, analyse_t91.py, controls_t91.py, t91b.py).
Results: results/real_fingerprint.json, results/matrix/ (100 copies per construction and plaintext pool, all 44 features), results/t91_real_verdicts.json,
results/t91_controls.json, results/t91b.json. Corpora (GITenberg): corpus/.

## Bottom line
The unsolved pages look like **one unstructured, non-repeating key stream added rune by rune, with a rule that throws away a key value whenever it would
repeat the previous rune** (about 80% of the time). Every construction with structure a statistic can see is excluded: keyless ciphers, the book's
own word keys (DIVINITY, FIRFUMFERENFE) under any restart rule, periodic keys up to 97, running keys from English or from the solved LP text,
plaintext autokeys, ciphertext autokeys, Fibonacci, square and triangular number keys, progressive keys, key reuse per line or word, and anything that
leaves literal F. What survives is every key that looks random at these sample sizes: an i.i.d. or PRNG key, the prime and totient streams
(without the F rule), sums of those with DIVINITY, and per-word keys with fresh random parameters. Beyond that "random-looking key + redraw", the
only things the real pages show are the two known residues (in-word lag-5, R8), and no construction on the list explains lag-5 cleanly.

## Positive controls (gate, passed before reading the matrix)
Pseudo-real streams on a held-out plaintext (Sherlock Holmes): periodic key 21, totient stream, plaintext autokey lag 3, in-word lag-5 key repeat r = 0.6.
Each was recognised by its own construction (verdict SURVIVES), and the first three were EXCLUDED by the i.i.d. baseline (z 6.3 to 1,251). PASS.

## Real verdicts by family (as registered: excluded needs |z| >= 4 and the real value outside all 100 copies; excluded only if under both plaintexts)

| Family | Result | What rules it out (strongest features, z) |
|---|---|---|
| A keyless: plaintext, Atbash, Atbash+3 | Excluded | IoC, letter frequencies, position-in-word statistics (z 38 to 207) |
| B DIVINITY / FIRFUMFERENFE, with or without literal F, restarting per word, clause, line, page or segment; all 4 collision rules | Excluded | Plaintext shows through: position-in-word, IoC, column IoC (z 23 to 105) |
| B periodic random key, period 5, 8, 13, 21, 34, 55, 97 | Excluded | Real pages have too few repeated 4-grams for a reused key (z -5.6 to -44) |
| C totient stream with literal-F skip (An End exactly) | Excluded | No F excess in LP2 (z -8 to -9) |
| C totient stream without F skip, continuous (rules adv, adv2) or restarting per segment | **Not excluded** under Pride and Prejudice plaintext (only the lag-5 residue, z 3.6 to 3.9); excluded under LP plaintext by the same residue (z 4.4 to 4.8) | Behaves like a random key |
| C totient restarting per word, line, clause or page | Excluded | Per-word: plaintext shows; per line/clause/page: repeats and difference flatness |
| C primes mod 29 | Excluded, but only by the lag-5 residue (z 4.1) | Behaves like a random key |
| C Fibonacci, squares, triangular mod 29; progressive keys (continuous or reset per word with one step) | Excluded | They are periodic mod 29, so 4-gram repeats and plaintext leak |
| C per-word progressive key with a random step and start per word | **Marginal** in both pools (lag-5 residue only, z 3.4 / 3.8) | Behaves like a random key |
| D plaintext autokey, lags 1-12, continuous | Excluded | Plaintext shows (z 10 to 65) |
| D ciphertext autokey, lags 1-12, continuous | Excluded | Difference distribution at the lag (z 35 to 173) or the lag's repeat rate |
| D in-word plaintext autokey, lags 1-5 | Excluded | Plaintext shows |
| D in-word plaintext autokey, lags 6-12 | Lags 6-9 **not excluded** in one pool (lag-5 residue only); lags 10-12 excluded only by R8 | Too few long words to see it |
| D in-word ciphertext autokey, lags 1-9 | Excluded | In-word repeat or difference at the lag |
| D in-word ciphertext autokey, lags 10-12 | Lag 12 marginal in one pool; lags 10-11 excluded only by R8 (their own lag shows z 4-7 but inside the copies' range) | Few pairs |
| E running key (English; solved LP plaintext) | Excluded | IoC 1.05-like leakage (z 12 to 17) |
| F i.i.d. key, collision rule "output + 1" | Excluded | Differences of +-1 (z -10.8) |
| F i.i.d. key, rules advance, advance-2, fresh, reuse previous | Excluded **only** by R8 (repeated 5-grams with the same word split, z 4.3 to 6.7) and, in some pools, by the lag-5 residue | The baseline: matches every other feature |
| F key reuse restarting per line or word | Excluded | Repeats (z -9 to -36) |
| F key reuse restarting per page | Marginal (Pride and Prejudice), excluded (LP plaintext, repeats z -6.4) | Earlier T35 page-depth test already excluded it |
| F in-word partial lag-5 key repeats r = 0.3/0.6/0.9; per-word period-5 key | Excluded only by R8 (and by too much lag-5 at r = 0.9 under LP plaintext) | See lag-5 below |
| F global lag-5 key repeats | Excluded | Cross-word lag 5 is exactly 1.00 in the real pages (z -7) |
| F one constant key per word | Excluded | Difference flatness (z -13 to -38) |
| G totient + DIVINITY; Atbash then totient | Excluded only by R8 / lag-5 residue | Behave like a random key |
| G plaintext autokey then DIVINITY; DIVINITY then ciphertext autokey; DIVINITY then per-word totient | Excluded | Plaintext or feedback shows |

Collision rules: "output + 1" is excluded; advance one, advance two, fresh random value and reuse-previous-key all fit and cannot be told apart from
these statistics. q was fitted near 0.80 for every keyed construction (the soft doublet removal).

**Sensitivity S1 (post hoc, Addendum A):** the R8 feature counts DJU-BEI's two overlapping 5-grams as two pairs, so it is not independent. With the three
repeat-count features set aside, the constructions not excluded in at least one pool are exactly the random-looking ones in the table (i.i.d. with
advance/advance-2/fresh/previous, totient continuous with all 4 rules and per-segment restart, per-word random progressive, totient+DIVINITY, in-word
plaintext autokey lags 6-12, in-word ciphertext autokey lags 10-12, page key reuse, in-word lag-5 key repeats, per-word period-5 key), and each of
them except the lag-5 key-repeat models is then held back only by the lag-5 residue itself (z 3.4 to 4.8).

## The lag-5 residue
- Constructions that produce an in-word-only lag-5 excess: in-word partial lag-5 key repeats (r 0.3-0.9), a per-word period-5 key, and a constant key
  per word. None of the solved book methods, number streams, autokeys or running keys does. Global lag-5 key repeats also raise cross-word lag 5,
  which the real pages don't show (z -7), so the cause must be tied to word boundaries (as T41 found).
- To reach the real excess (in5 1.43), a key would have to repeat at lag 5 inside words about 75% of the time with Pride and Prejudice-like plaintext,
  or about 35% with LP-like plaintext.
- **T91b (Addendum A): if the key repeats, the other differences at lag 5 inside words must follow the plaintext's difference pattern. They don't.**
  The real in-word lag-5 differences are flat off zero (chi-square 23.2 on 27 df; i.i.d. key z -0.5). Against the key-repeat models the real
  pages are too flat: z -2.4 (r 0.6, P&P plaintext), -2.6 (r 0.3, LP plaintext), -5.5 (r 0.6, LP plaintext, excluded), per-word period-5 z -2.7 / -10.8
  (excluded under LP plaintext). Control: a planted r = 0.6 stream is seen by this statistic at z 7.6 against the i.i.d. model and matches its own model.
- Reading: the lag-5 excess sits only in the zero bin. A repeating key cannot make that without leaving a wider trace, so key repetition is
  disfavoured (about 2.5 sigma at the rates needed, excluded under LP-like plaintext). What remains is chance (honest P ~0.01-0.02) or a mechanism
  that acts on ciphertext equality itself, the way the doublet rule does at lag 1. That second idea is new and testable: a collision rule that
  looks back 5 runes inside a word would make the opposite (a deficit), so an excess would need a rule that prefers repeats. That has no known
  motive, so chance remains the simpler reading.

## What this implies about the key, in plain words
1. The key is not a word or phrase used over and over (any period up to 97), not a book text or the solved LP text, and not the plaintext or ciphertext fed back.
2. The key does not restart per word, line or clause (it would reuse values), and a per-page restart is excluded by the earlier T35 test.
3. The key is not the solved method with the F rule: LP2 does not leave F as F.
4. The key must look random at every lag up to 12 and across 4-gram repeats. That fits a PRNG, a one-time pad, or a number stream that is random
   mod 29, such as primes or totients of primes (An End's stream minus its F rule), or sums of those with a word key.
5. The encryption checked each output against the previous rune and drew a new key value on a repeat about 80% of the time. It did not add 1 to the output.
6. Fingerprint statistics cannot narrow the key further. The remaining families can only be told apart by decrypting, which the earlier lanes did
   for the prime/totient streams at section and page starts (null), for DIVINITY sums, and for the generators swept.

New here: the whole family matrix under one set of features and two plaintext models; the exclusions for in-word autokeys, per-word random-step
progressive keys, key reuse per line/word, two-layer compositions of the solved methods, and the four collision rules; and the T91b difference-profile
test against key-repeat explanations of lag 5. Already known and reproduced: periodic, running-key, autokey (continuous), output+1 rule, no F rule.

## Limits
- Plaintext models are English word lists re-cut to the real word lengths; the LP pool has ~700 words and cycles about four times, which inflates
  repeat-based exclusions under it, so exclusions that hold only under LP plaintext are weaker than those under Pride and Prejudice.
- 100 copies per construction; |z| >= 4 plus "outside all copies" is conservative. Beaufort and minus conventions were not run separately.
- Non-English plaintext was not modelled. No decrypt candidates arose, so nothing needed scoring with the two English detectors.
