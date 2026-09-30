# PREREG T121: coin-aware page-0 sweep of default-style seeds (2026-09-30, written before the real run)

Why: T120's audit showed the earlier generator sweeps (T20 timestamps, T21 < 2^20, T24/T31 2^32 at page 0) cannot find a program whose coin comes
from the same generator. The full 2^32 rerun (~380 core-hours) was declined as brute force; this covers the seeds a person would likely end up with.
- Seeds: every Unix second 2012-01-01..2016-12-31 (1325376000..1483228799, srand(time) style; 157.9M) and every seed 0..2^24-1 (16.8M).
- Generators: the 9 families of T120 (CPython 3 [= py2 int seeding], PHP 7+, PHP 5, Ruby 3.x, Ruby 1.9-2.x, Java, Perl, glibc, MSVC).
- Programs: T120's, coin models cm1-cm3 only (coin from the generator); cm0 was covered by the earlier sweeps. 3 signs. Start: stream position 0 (page 0).
- Score and decoder: T120's (order-free unigram + short-word oracle, exact collision-aware DP), 300 runes, abandon at 40 runes below -0.30.
- PASS: score >= 0.00 (T120 bar; T120 real-stream random seeds mean -0.86, sd 0.13) and then the T112 confirmation detectors and reading by eye.
- Controls (done before the run): 18 plants, one per generator and range at random seeds, random cm1-cm3 program and sign, searched over a 600-seed
  window around the seed: 18/18 top with the exact seed, program and sign (scores 0.40-0.68), and no other seed above -0.35 (results/t121/controls.json).
- Script: scripts/t121.py (engine libbsp_t121.so = bsp.c + sweep_range). Results: results/t121/ one file per generator and 2^20-seed chunk.
- Amendment 1 (16:45, after 12 of 1,503 chunks): switched to the two-stage engine of T122 (stage-1 keep >= -0.15 at 40 runes instead of abandon < -0.30; same scores for survivors; T122 controls 18/18). Finished chunks kept.
- Amendment 2 (20:50): the container restarted at ~20:32 (322 chunks done). Remaining chunks run on engine v3 (order-free gates, see T122 Amendment 1); chunks finished on v2 get an IoC-only pass (t121.py iocfix, files *_ioc.json).
