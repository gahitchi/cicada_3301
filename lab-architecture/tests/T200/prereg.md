# T200: Python 3 MT, every 32-bit seed, coin drawn on every loop test (written 2026-10-03 ~13:40 local, before any real chunk)

Thread "Architecting the research lab". User asked "now, where should we move?" (13:36); first pick from the lab's gap list.

**Question.** Was LP2 encrypted at page 0 by a Python 3 program seeded with an integer below 2^32 that draws a coin on every loop test:
`while True: k = randrange(29) (or int(random()*29)); u = random(); c = p+k; if c == prev and u < 0.8: continue; break`?
In that program every rune consumes a key call and a coin call. No earlier full-seed sweep modelled it: the T120 audit
(book-seeded-prng/results/audit_old_decoders.log) gives 0% recovery of this coin model (cm3) by the T21 and T24-style decoders.
T121 covered it for seeds < 2^24 only; T122 (cm1-cm3 for 2^24..2^32, ~960 core-hours) was never run.

**Cell.** key_class prng; generator py_mt; key_material full_seed_space (integer seeds < 2^32, i.e. random.seed(n) with n < 2^32; string
seeds are hashed to larger integers and are not covered); stream_start page0; coin_model same_generator_coin (cm3 only); alphabet gp_order;
plaintext: English letter-level spelling, ordered or with words shuffled (trigram calibration below covers both).

**Engine.** tests/T200/t200.c. Generator checked word for word against CPython (4 seeds, 700 words); encryption checked against the
literal CPython program (18 cases); exact decode recovers 18/18 plants over 300 runes. Key maps: randrange/randint/choice (getrandbits(5),
reject >= 29) and int(random()*29). Signs c = p+k, p-k, k-p. Coin threshold q = 0.8 (the measured soft-filter rate is about 0.81).
Stage 1: 40 runes from rune 0, abandoned at rune 12 if the mean trigram score < -3.6; kept if the 40-rune score >= -3.1.
Stage 2: survivors decoded over 300 runes.

**Calibration (held-out Holmes, bench trigram).** 12-rune true-path minimum over 3,000 plaintexts: ordered -3.28, word-shuffled -3.45.
40-rune minimum: -2.90 / -2.98. Random 12-rune survival at -3.6: 0.8% per decode. Random 40-rune maximum over 10^5: -3.53.
Book (digraph) spelling falls below the gates (12-rune min -5.7) and is NOT covered (C8 says LP2 is letter-level).

**Pass bar.** A hit is a 300-rune decode >= -3.0 (English median about -2.3, random about -4.8). Any hit is then read by eye and checked
on the R8 same-split repeat pairs. With no hit the result is NULL for this cell at the measured control power.

**Controls (same engine and thresholds, before the real sweep).** 24 plants: random seeds over [0, 2^32), both maps, three signs,
half ordered and half word-shuffled English, each swept in a 2,000-seed window around the planted seed. Pass: the planted seed is
the top hit, stage 2 >= -3.0.

**Cost.** 7 us per seed (6 programs) with the abandon gate, so 2^32 seeds = about 8.4 core-hours = about 2.1 h on 4 cores.
Checkpoints: results/chunk_<lo>.json per 2^22 seeds; the runner skips finished chunks.

**Odds (stated before the run).** About 0.3-0.5% (prior share of this cell in the lab's tree after earlier tests).
