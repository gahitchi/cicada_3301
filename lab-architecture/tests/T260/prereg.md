# T260 pre-registration (5 Oct 2026 13:45 local): one key restarted at the 9 red-opening pages (coordinator handoff)
Source: solved-template/REPORT_red_opening_rule_2026-10-05.md (side lane): in the 17 solved pages every cipher run starts on a
page whose first line is red (17/17). LP2's red-opening pages: master 15, 18, 23, 30, 38, 42, 48, 55, 69 = runes
0, 729, 1874, 3603, 5506, 6527, 7960, 9640, 12648 (checked against atomic/runes.csv).
Note: the solved book usually uses a NEW key per run (DIVINITY, FIRFUMFERENFE, shifts), but a repeated key also occurs
(atbash +0 restarts in four runs). A fresh random key per run is invisible to any key-free test; this test covers the
repeated-key case: the same key restarted at each run start with any per-run shift (vig and beau).
Instrument: T251 whole-word scored Gibbs depth attack (order-free word scores, matches T255: word order is gone).
Heads: first WW = 36 runes of each run, whole words only. Variant red9+68: add rune 12469 (page 68 start, picture-run start,
red lines 5-8 on p68), the only marked candidate inside the 14-page run 8.
Null N1: 100 flat random cipher heads on the same word spans; N2: 20 held-out independent-key heads (control bar).
Controls: 5 planted shared-key heads, recovered if above N2 max; need >= 4/5 for power.
Decision: P(N1 >= real) < 0.01 for either sign.
