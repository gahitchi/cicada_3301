# T404 (8 Dec 2026): s7-s9 even word lengths (T403 side hint) — FAILS replication
Measure frozen first (PREREG.md): V24, lower tail vs 2000 within-segment shuffles. Run 8 s. Own measurement, raw counts.
- Whole s7-s9 (1,113 words): 9/2000 (reproduces T403).
- Pre-registered halves (cut at img 59/60, word 551): H1 186/2000, H2 855/2000. PASS needed both <= 100: FAILS.
- s7 vs s8-s9 (seen in T403): 248 / 18. The signal sits in seg 15 with windows counted from img 57; recounting
  from img 60 removes it (H2 855), so it depends on window phase.
- Mechanism: null inside page 22/2000; null inside line 192/2000 (line composition carries most of it; weak null).
  Doublet-skip rule acts on rune values, not word lengths: cannot cause it.
- Controls: LP1 plaintext 1142/2000 (no evenness; stand-in, assumption); LP2 s1-s6 1675/2000.
  Planted even dealing on LP1 tiled to 1,113 words: f=0.25 5/20, f=0.5 18/20, plain shuffle 0/20 (measure has power).
Verdict: chance-level hint, closed lane. Script t404.py, output.txt.
