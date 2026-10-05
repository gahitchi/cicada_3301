# T185 pre-registration (2026-10-02 ~11:20 local, before the real run)
Question: was the key stream produced by a 32-bit-seeded Mersenne Twister (Python 3/2 random.seed(int), Ruby srand (init_by_array and init_genrand),
PHP 7 mt_srand, PHP 5 legacy twist) reseeded at one of the 9 LP2 red-heading starts (stream 0, 729, 1541, 1860, 1874, 3612, 5506, 6527, 12597)?
Gap closed: T183 heading cribs only reached LCG generators (lattice); MT needs 624 outputs for state recovery, so here every seed is enumerated.
Candidates: all 2^32 seeds x programs from bsplib (py3 maps 0/1/2, ruby map 6/1, php7 maps 3/4, php5 map 5; coin models cm0-cm3) x 3 signs.
Crib rule: the first 11-13 key draws reproduce one of the 31,823 T183 heading cribs exactly, with 0-2 redraw events (exact collision rule on the
continuous stream, previous rune = real ciphertext before the heading). Survivors decoded 300 runes with the T120 decoder.
Pass: decode score > 0.00 (same bar as T183; English plants score 0.55-0.74, random keys about -0.34).
Controls: 20 planted (4 per generator kind incl. glibc and MSVC). Result 19/20; the miss had 3 redraws inside its crib, outside the 0-2 limit
(about 1% of true cases). Expected false crib hits under the null: below 1 per kind for 13-rune cribs, a few for the 11-rune headings; all are
removed by the decode bar.
Run length: about 5 h on 4 cores for the MT kinds (checkpointed per 2^24 seeds in chunks/). glibc random() and MSVC rand() (about 3.5 h) are
optional, not part of this run.
Conditional on the crib set: a null says no 32-bit-seeded MT restarts at a heading whose title is among the T183 cribs.
