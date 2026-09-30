# PREREG T120: standard random generators seeded from the book, decoded as literal programs with the collision filter (2026-09-30)

Thread "Book-seeded random generator". Written after calibration on synthetic data and the old-decoder audit, before any decode of the real stream
with the search below. Scripts: scripts/bsp.c (C engine), bsplib.py, build_seeds.py, run.py, audit_old.py, verify.py.

## Model
The cipher is a short program: for each plaintext rune, draw a key value k from a seeded standard generator, output c = p + k (or p - k, or k - p) mod 29;
while the output equals the previous output rune, a coin with P(redraw) ~ 0.8 decides whether to draw a new key value. The key and the coin can come
from the SAME generator, which changes how many raw draws each rune consumes.

- Generators (raw streams checked against the native runtimes: 80/80 program outputs identical, verify/): CPython 3 (int and str seeds, str via SHA-512),
  CPython 2 (str seeds via the 64-bit py2 string hash; not checkable here, no py2 runtime), PHP 7.1+/8 mt_rand, PHP 5 mt_rand (legacy twist),
  Ruby 3.x (init_genrand) and Ruby 1.9-2.x (init_by_array; not checkable here), Java java.util.Random, Perl 5.20+ drand48, glibc random(), MSVC rand().
- Key maps (native idioms): py randrange/randint/choice, int(random()*29), getrandbits(32)%29; PHP mt_rand(0,28), mt_rand()%29, PHP 5 scaling; Ruby rand(29),
  (rand*29).floor; Java nextInt(29), (int)(nextDouble()*29); Perl int(rand(29)); glibc random()%29 and scaled; MSVC rand()%29 and scaled.
- Coin models: cm0 coin from outside the generator; cm1 coin = the generator's float call, drawn only when a collision is tested (short-circuit);
  cm2 coin = one raw 32-bit/one LCG step (only where the float call uses 2 units); cm3 coin drawn at every loop test (key, coin, [key, coin]...).
  Coin outcome is left free (the decoder branches), so q does not need to be known. Up to 3 consecutive redraws.
- Signs: c = p + k, c = p - k, c = k - p.
- Starts: 61 page, segment and red-heading starts of the unsolved stream (pointer 0 at the start = reseed there; a stream running on from an earlier
  start is caught at its own start). Window: 300 runes.

## Seeds (results/seeds.json, sha256 34aa8984...646a)
- 21,507 strings (CPython 3 and 2 only): every solved-LP word, 2-8 word run, clause, sentence, section and title (from decryption-schema/sections.json) in 6
  casings/spacings plus rune-string form; 33 key words (DIVINITY, FIRFUMFERENFE, CICADA 3301, LIBER PRIMUS, INSTAR EMERGENCE, ...); every short line and body of
  the 58 signed messages (armor and hex blobs removed).
- 4,310 numbers (all 10 generators): 0-4,096 (every page, section, line and count number, 29, 761, 1033, 3301), 1595277641, powers and products of 3301/1033/761,
  PGP key id 0x7A35090F and 0x181F01E57A35090F, rune counts, numbers printed in the solved text, numbers in signed messages, 55 signature timestamps,
  Jan 4/5 dates 2012-2017 in 6 formats, and GP sums of every phrase above 4,096.
- Candidates: about 21.5k x 16 Python-string programs + 4.3k x 60 numeric programs, x 61 starts x 3 signs (~70 million decodes).

## Score (no English n-grams)
Per rune of the decoded path: order-free English unigram log-ratio (letter-level and book-spelling mixed) + the short-word oracle (key_posterior_vig.csv
converted to a plaintext prior at the 3,139 crib runes; vig and beau give identical plaintext priors). Mean over the window. Paths abandoned after 40 runes
below -0.30 (planted controls: 40-rune minimum 0.17 of 256).
Calibration (synthetic): real stream with random seeds: mean -0.86, sd 0.13, max -0.42 of 2,460; planted controls 0.35 to 0.8 (64/64, 97-100% runes right).

## Decision rule
- Statistic: the maximum score over the whole search.
- Null: the identical search on 100 surrogate ciphertexts (i.i.d. key with the collision redraw q = 0.8 on held-out Holmes, letter-level, real word lengths).
- PASS: real maximum above all 100 surrogate maxima (P < 0.01) AND >= 0.00 AND the decoded 300 runes pass one confirmation detector used in T112
  (IoC >= 1.40 or unigram >= 0.10 or trigram forward/reverse >= -3.0). Any PASS is then checked on the R8 pairs and read by eye.
- Controls: 10 planted literal-program ciphertexts (one per generator, seed drawn from the list, random program, sign and start) must each come out as
  the top candidate of their generator's full search.

## Old-lane audit (done first, results/audit_old_decoders.*)
Earlier sweeps decoded with a key list of consecutive key draws. With the true seed handed to their stage 2 (best case), 30 plants per program:
cm0 (external coin) recovered 90-100% by both decoders; cm1 recovered 3-13% by T21's decode and 13-97% by decode3 (fails where the coin uses two raw
units and the key one); cm2 7-97%; cm3 0% for every generator. So T17/T21/T24/T28/T31/T33 could not have found a generator whose coin comes from the
same stream, and never modelled cm3 at all. This search fills that gap for book-derived seeds only; the earlier small-seed and 2^32 sweeps are not redone.

## Blind spots (stated in advance)
Non-English plaintext (unigram assumes English letters; T110 supports English); coin drawn with a variable-length rejection integer call
(e.g. randint(1,10) in Python 3) except where it equals one raw unit; key streams restarting at points other than the 61 starts; generators not listed
(.NET, JavaScript, numpy, Mathematica); seeds outside the list.
- Amendment 1 (before the real run): py2 string hash now uses the UTF-8 bytes of the string (a py2 byte str from a UTF-8 source file); the first version mapped every rune to '?' and made rune strings of equal length collide (control 1 failed on that identity collision, not on decoding; rerun passed). Controls 10/10.
