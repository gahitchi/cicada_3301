# PREREG T122: rest of the 2^32 page-0 seed space, coin-aware (2026-09-30, written before the run)

User choice on the decision card (16:31): rerun the old full page-0 seed sweeps with the collision-aware decoder. T121 covers seeds < 2^24 and the Unix
seconds 2012-2016; T122 covers 2^24..2^32-1 for the same 9 generators and the same programs (coin from the generator: cm1-cm3; the outside-coin
programs were already swept at 2^32 by T24/T24b/T31). Order: Python 3, PHP 7+, Java, PHP 5, Perl, glibc, MSVC, Ruby 3.x, Ruby 1.9-2.x.
- Engine: sweep_range2 (bsp.c, libbsp_t122.so). Stage 1 decodes 40 runes from a 300-unit raw stream and keeps paths >= -0.15; stage 2 decodes
  300 runes on the full stream. Same score and pass bar as T120/T121 (>= 0.00, then T112 confirmation detectors and reading by eye).
- Prefilter calibration: true-path 40-rune scores at page 0 over 3,000 held-out plaintexts (letter-level and book spelling): min -0.06, 0.1% -0.03, so
  -0.15 loses none. Random seeds keep roughly 0.5% of paths at stage 1.
- Controls: 18 plants (2 per generator, seeds uniform in 2^24..2^32, random cm1-cm3 program and sign), 600-seed windows: 18/18 top with the exact seed,
  program and sign (0.39-0.71), results/t122/controls.json. A first control pass gave 9/18 because the engine's key-unit limit leaked into the planting
  code after a sweep (plants were truncated); fixed (limit restored after each sweep) before the rerun and before any real chunk.
- Checkpoints: results/t122/<generator>_<chunk start>.json per 2^22 seeds; the runner skips finished chunks, so it resumes after a restart
  (cd scripts; nohup python3 t122.py run 4 &).
- Amendment 1 (20:50, before any T122 chunk; after the T110-T112 doctrine: every sweep carries anagram/substitution controls and an order-free stage):
  in-word anagrams already passed the uni+oracle prefilter (true-path 40-rune min 0.15), letter substitution did not (-2.2 to -1.4). Engine v3
  (sweep_range3, libbsp_t122b.so) adds order-free gates on the IoC path score (T112's gab.c score): >= 33 equal pairs at 40 runes and >= 230 at
  100 runes (English 40/100-rune windows: 98% / 99.95% kept; random-seed decodes 7% / 0.45%), signs c=p+k and c=p-k (c=k-p is c=p+k with negated
  plaintext). A hit is also any 300-rune decode with IoC >= 1.40 (English min 1.49 of 2,000; random-seed max 1.18 of 2,000).
  Controls 20/20: plain, in-word anagram, substitution, substitution+anagram, in-word reversal, 4 each, random generators/programs/signs/seeds.
  Cost: about 1.6x the v2 engine (py3 ~165 us per seed on one core).
