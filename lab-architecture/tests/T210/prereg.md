# T210: a stretch of key reused once, under skip-rule drift (local alignment)

Written 2026-10-03 ~14:05 local, before the LP2 gate. Thread "Other lanes to close while tests run".

Question: was any stretch of LP2's key (a pad, a generator output, anything) used twice inside LP2, same direction or reversed, same or opposite sign? A hit would give plaintext differences, the classic way into a reused pad.
Hypothesis cell: key_class true_pad (and any other class) used twice; stream_start arbitrary_offset + reversed_direction; coin independent_coin, q 0.8; plaintext any with IoC > 1.
Range: every pair of LP2 positions at least 20 apart; 4 sign relations (c_j - c_i scored as p-difference or p-sum; c_j + c_i likewise) x {same direction, reversed key} = 8 scorings.
Instrument: Smith-Waterman local alignment of LP2 against itself (and its reverse), pair score log(29 P(x)) with P = English letter-pair difference/sum distribution (order-free, unigram), gap = log(1/36) per key skip in either stretch. C kernel sw.c.
Null: 30 synthetic full-length ciphertexts (held-out English, fresh random key, same skip rule, q 0.8); statistic = best alignment score.
Planted controls (same pipeline): one key stretch planted twice into real LP2 at runes 500 and 7000, lengths 1500/3000/5000, skip rule on (q 0.8). Calibration (not counted as controls): same plants with the skip rule off.
Gate: P < 0.01 on the main scoring (fwd diff/Pd); the 8 scorings reported descriptively.
Expected power and cost: a power probe (power_probe.py, before the gate) found the plants invisible with drift (scores 16-23, LP2 itself 18.8) and obvious without drift (43-127). Information argument: unigram pair statistics give 0.026 nats per aligned rune, while drift adds an event every ~18 runes (path entropy ~0.21 nats per rune), so no unigram key-free statistic can follow a reused stretch through the skip rule. Expected result: PARTIAL (no power). Cost: minutes.
`lab.py covered key_class=true_pad`: 0 records.
