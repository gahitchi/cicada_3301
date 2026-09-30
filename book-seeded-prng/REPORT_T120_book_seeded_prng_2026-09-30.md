# T120 Standard random generators seeded from the book, as literal cipher programs with the collision filter: NULL (2026-09-30)

Pre-registration: PREREG_T120_book_seeded_prng.md (with Amendment 1). Scripts: scripts/. Results: results/ (real.json, controls.log and control_*.json,
audit_old_decoders.*, seeds.json, null_*.json and nulls.log). Native reference outputs: verify/.

## Result
No seed in the list decodes the unsolved pages. The best of about 110 million decodes (10 generators, 16-60 programs each, 61 starts, 3 signs) scores
-0.336 per rune (PHP mt_rand()%29, seed 272, start 9871), and its output is gibberish. The pass bar is 0.00; the 10 planted controls, run through the
same full search, scored 0.48 to 0.68 and each came out on top with the exact seed, program, sign and start. Random seeds on the real stream average
-0.86 (sd 0.13). Nothing passed, so there was no candidate for the R8 pairs or the English trigram detectors.
The 100 surrogate searches (the pre-registered P value) are done: real -0.336 sits in the middle of the surrogate maxima (-0.359 to -0.259, median -0.333), P = 0.61.

## What is new here
1. **The earlier generator sweeps had a blind spot, now measured.** They decoded with a list of consecutive key draws. If the program draws its
   coin from the same generator, each collision uses up extra draws. Handing the true seed to their stage 2 (best case), 30 plants per program:
   - coin from outside the generator: recovered 90-100% (so the earlier null results stand for that case);
   - coin drawn from the generator only on a collision: T21's decoder 3-13%, the T24/T31 rescoring decoder 13-97% (it fails where the coin uses two raw
     draws and the key one, e.g. Python randrange + random(), Java nextInt + nextDouble);
   - coin drawn at every loop test: 0% for every generator.
   So T17/T21/T24/T28/T31/T33 could not have found such a program, even with the right seed.
2. **Exact literal programs.** Each generator is modelled at the level of its raw output (32-bit words or LCG steps), with the key call and the coin call
   consuming exactly what the native library consumes, including rejection sampling. 80/80 test programs matched native PHP 8.4, Ruby 3.3, Java,
   Perl 5.38, CPython 3.11 and glibc byte for byte. Python 2 string hashing and Ruby 1.9-2.x seeding could not be checked against a runtime here.
3. **Scoring without English n-grams:** order-free English letter frequencies plus the short-word oracle (key_posterior_vig.csv turned back into a
   plaintext prior at the 3,139 crib runes).

## What was searched
- Seeds (pre-registered list, 25,817 items): 21,507 strings for Python 3 and 2 (every solved-LP word, 2-8 word run, clause, sentence, section and title
  in 6 casings and in runes; 33 key words; every short line and body of the 58 signed messages) and 4,310 numbers for all 10 generators
  (0-4,096, 1595277641, 3301/1033/761 products and powers, the PGP key id, rune counts, numbers printed in the solved text and messages, 55 signature
  timestamps, Jan 4/5 dates 2012-2017, GP sums).
- Generators: CPython 3 and 2, PHP 7.1+ and PHP 5 mt_rand, Ruby 3.x and 1.9-2.x, Java Random, Perl drand48, glibc random(), MSVC rand(), with every
  native way of turning a draw into 0-28.
- Coin models: outside the generator; the generator's float call on each collision; one raw unit on each collision; a coin at every loop test.
- Reseeding at each of 61 page, segment and red-heading starts; 300-rune windows.

## What this closes, and what it does not
Closed: every listed book or signed-message seed, for these 10 generators, whichever way the program draws its key and its coin, reseeded at any
structural start. Not closed: seeds outside the list (the earlier sweeps cover < 2^20 at every start and 2^32 at page 0 only for the outside-coin
programs); generators not modelled (.NET, JavaScript, numpy, Mathematica); a coin drawn with a variable-length integer call; non-English plaintext;
a stream that restarts somewhere other than the 61 starts.

## Surrogate searches (appended when finished)
100 surrogate ciphertexts (i.i.d. key + collision redraw on held-out Holmes with the real word lengths), identical search: maxima -0.359 to -0.259
(median -0.333). Real maximum -0.336: 61 of 100 surrogates reach it, P = 0.61. The unsolved pages behave exactly like random-key ciphertext under
this search. results/null_000..099.json.
