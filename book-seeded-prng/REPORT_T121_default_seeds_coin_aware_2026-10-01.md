# T121 Default-style seeds at page 0, coin-aware and order-free: NULL (2026-10-01)

Pre-registration: PREREG_T121_default_seeds_coin_aware.md (Amendments 1-2) and PREREG_T122_page0_rest_coin_aware.md (engine v3, Amendment 1).
Scripts: scripts/t121.py, t122.py (engine), bsp.c. Results: results/t121/ (one file per generator and 2^20-seed chunk; *_ioc.json = order-free re-pass).

## Result
Nothing decodes. 1,503 chunks covered every seed below 2^24 and every Unix second from 2012-01-01 to 2016-12-31 (174.6 million seeds) for 9 generators
(CPython 3/2, PHP 7+ and 5 mt_rand, Ruby 3.x and 1.9-2.x, Java, Perl, glibc, MSVC), every program whose redraw coin comes from the same generator,
3 signs, decoding from the start of the unsolved stream.
- Letter-frequency + short-word score: best -0.246 (Ruby 1.9-2.x style, seed 1410847163, rand(29) with float coin), bar 0.00. Planted controls 0.39-0.71.
- Order-free score (substitution, anagram and reversal proof): best 300-rune IoC 1.39 (Ruby init_by_array, seed 1478597016, (rand*29).floor,
  coin at every loop test), bar 1.40; English never falls below 1.49 (2,000 windows). Its text is gibberish
  (YBM(NG)IGIYHM(EO)TTFNMD(NG)LFBH(IA)(NG)GA(EA)SIECC...): the decoder picks the path with the most repeated letters, and the best of
  billions of such paths reaches 1.39 by selection. It is not a candidate.
- Controls: 18/18 (T121, v1 engine), 18/18 (T122 v2 engine), 20/20 (v3 engine: plain, in-word anagram, substitution, both, word reversal),
  each found as the top candidate with the exact seed and program.

## What this closes
Under the collision filter with the coin drawn from the same generator (the case the earlier sweeps could not see): every seed < 2^24 and every
clock seed of 2012-2016, at page 0, for these 9 generators, including plaintext hidden under a letter substitution or in-word anagram.

## Not run, by user choice (2026-09-30 21:00, "Stop tonight")
The rest of the 2^32 seed space at page 0 under the coin-aware model (T122, ~960 core-hours). The runner is ready and resumable:
remove results/t122/HOLD, then `cd scripts; nohup python3 t122.py run 4 &` (likeliest generators first).

## Process notes
The container restarted twice and one chunk write failed on the shared folder; the runner resumed from its checkpoints each time and the final
count is 1,503/1,503 chunks with no gaps. The first 323 chunks ran before the order-free stage existed and got an order-free re-pass (t121.py iocfix).
