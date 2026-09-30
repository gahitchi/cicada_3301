# T41 where the in-word lag-5 excess lives, and position-locked key differences (pre-registered 2026-09-30)
Descriptive (no gate): lag-5 hits by word length, start position, page, value; in-word vs cross-word lags 1-12; same stats on solved LP1/LP2 ciphertext and plaintext.
Test A (gated): model c = p + K[j] + o_w (+-, Beaufort), j = position in word, o_w any per-word offset, K any sequence.
Then for each (start j, lag d) the in-word difference c_j - c_{j+d} is the plaintext difference shifted by a constant, so its
distribution over words is non-uniform. Statistic: sum over j=0..5, d=2..7 (cells with >=40 words) of the max-bin count
minus expectation (z-scored per cell with the null). Null: 1000 synthetic streams with the real word breaks and doublet rule.
Control: digraph English, K random fixed, o_w random per word, redraw rule; must pass at P<0.01. PASS: P<0.01.
Test B (gated, registered before running): in-word self-keying c_i = p_i + f(c_{i-d}) for i with position >= d in its word, any f, d=1..7.
Statistic per d: sum over v of max-bin count of c_i given c_{i-d}=v (in-word pairs), z vs 300 synthetic nulls; family over d reported.
Control: same stream shape, digraph English, f random, d=5, in-word only. PASS: P<0.01/7.

## Results (2026-09-30)
Descriptive: in-word lag-5 hits 104 vs 72.6. Spread over word lengths 6-14 (10-rune words 20 vs 9.0), all start positions (1.3-1.8x),
7 of 8 R24 segments, ~35 pages; 9 words hold 2 hits. Value S (15) holds 11 hits vs ~3.6 expected (post hoc).
In-word profile lags 2-7: 1.01 1.08 1.17 1.43 0.72 1.19; cross-word lags 2-12 all 0.86-1.05 (lag 5 cross: 1.00 on 10,846 pairs).
Solved LP1 ciphertext shows no in-word-only pattern (in and cross both ~1.4-1.7, plaintext leaking through its key).
Logic: an i.i.d. key erases all plaintext structure, and a globally correlated key would show at cross-word lag 5 too (it doesn't),
so a real effect needs a key tied to word boundaries.
Test A (position-locked word key c = p + K[j] + o_w): real Z -4.6, P 0.79; control Z ~170, P 0.003. NULL.
Test B (in-word self-keying, any f, d=1..7): d=5 z +1.9 (P 0.043, just the diagonal excess itself), others |z|<1.6; control z ~29. NULL.
With T37 (per-word period-5 key, excluded) the three simple word-bound key families are all excluded. What remains: a key with partial
lag-5 repeats inside words (~36% of pairs), which leaves nothing else to test key-free, or chance (honest P ~0.01-0.02).
Quote retry: added Emerson Essays 1+2, Conduct of Life, Gita (translation with purports), Ganguli Mahabharata, Vedas (English): 6.46M words.
Long quotes vs 60 shuffled nulls: P 0.54, 0.066, 0.95, 1.0. NULL. Liber AL, Zarathustra, Dhammapada still unreachable.
No candidate decodes arose, so there was nothing to score with the two detectors.
