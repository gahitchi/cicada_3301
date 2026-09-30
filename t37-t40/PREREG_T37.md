# T37 per-word key with a 5-step cycle (pre-registered 2026-09-30, before any run)
Hypothesis H5: inside each unsolved LP2 word, key k_i = K_w[i mod 5] (5 key values per word, fresh per word),
any of sub/add/Beaufort. Then within a word c_i - c_{i+5} = +-(p_i - p_{i+5}) mod 29, key-free.
Test: dictionary D = English words (Gutenberg+Brown, count>=2, plus solved-LP plaintext words), spelled in runes
with every digraph variant (TH EO NG ING OE AE IA IO EA merged or not; K->C, Q->CW, V->U, Z->S).
Statistic H = number of unsolved words of length >=8 runes with at least one word in D whose lag-5 difference
vector equals the cipher's (or its negation). Null: 1,000 synthetic streams with the real word breaks and the
real doublet rate (as T36). PASS: P<0.01 one-sided. Secondary (look-elsewhere shown, not gating): same statistic for periods 2..8.
Positive control: English text in runes, fraction f of words keyed by per-word period 5, rest random, doublet redraw applied;
must be detected at f=0.45 (level implied by the lag-5 excess) and reported at f=0.2.
If PASS: decode the matching words and check they read as text (stage 2 on candidates).

## Result (2026-09-30): NULL
Dictionary 31,547 words -> 44,033 rune spellings. Rune-level coverage of solved-LP words >=8 runes is about 90%.
- Primary (L>=8, as registered): real H = 63, null 71.1 +- 6.8, P 0.93. The L>=8 statistic is dominated by chance matches (about 0.45 per 8-rune word).
- L>=9 (lower noise; reported, not gating): real 1, null 1.42, P 0.75.
- Periods 2..8: none above null (P 0.53..1.0).
- Planted control (Moby-Dick in runes, real word breaks, doublet redraw): f=0 gives L>=8 72, L>=9 1.2; f=0.2 gives 113 and 31; f=0.45 gives 173 and 68. Detected by a wide margin.
Conclusion: a per-word period-5 key is excluded for more than about 3% of words. It cannot be what causes the lag-5 in-word excess (T36 residue), which would need f of about 0.45.
