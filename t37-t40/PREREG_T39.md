# T39 red headings as key-restart points (pre-registered 2026-09-30, before running)
Model: the key restarts at the start of every red run (13 red runs in the unsolved LP2 stream, runes.csv red>0.5), redraw rule as usual.
Statistic: coincidences c_a[t]==c_b[t] over all pairs of units (unit = red start to next red start), t<T, T in {20,40}. Ratio to 1/29.
Null: 2000 draws rotating each unit circularly by a random amount. Control: 13 synthetic units of the real sizes,
digraph English plaintext, one shared restarting key, 81% redraw; must give P<0.01 at T=20.
PASS: P<0.005 (Bonferroni over 2 T's).
## Result (2026-09-30): INCONCLUSIVE (underpowered)
Real: T=20 ratio 0.985 (P 0.56), T=40 0.929 (P 0.79). No excess at all.
Control (digraph English, shared restarting key): T=20 1.078 (P 0.31), T=40 1.180 (P 0.047). The control misses the gate,
so 13 units are too few to exclude the model. Note: red runs start at every segment start of R24 (0, 729, 3603, 5506, 6527, 8051, 9640)
plus 848, 1541, 1860 (segment 2 begins at 1874), 7960, 9519, 12597.
