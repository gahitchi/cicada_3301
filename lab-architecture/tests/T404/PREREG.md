# T404 PREREG (frozen 8 Dec 2026 ~18:40 UTC, before any T404 run)
Question: are s7-s9 word lengths spread more evenly than within-segment shuffles (T403 side hint), and does it replicate inside s7-s9?
Measure (frozen, = T403 W24): V24 = variance of non-overlapping 24-word window means, windows from each segment start,
minus segment mean. Words = word_gid rune counts from atomic/runes.csv (cipher words; lengths unchanged by encryption).
Null: shuffle words inside segment, 2000 shuffles, seed 404. Score = shuffles with V24 <= real (lower tail).
Replication split: s7-s9 words in reading order cut at the page boundary nearest the word midpoint -> H1, H2.
PASS = H1 and H2 each <= 100/2000. Secondary (already partly seen in T403, not a replication): s7 (seg 14) vs s8-s9 (seg 15).
Mechanism checks on whole s7-s9: (a) null = shuffle inside page; (b) null = shuffle inside line.
  If real stays low vs (a)/(b) the evenness is below page/line level; if not, it lives in page/line composition.
  Doublet-skip rule acts on rune values, not word lengths: cannot cause it (argument, no run).
Controls: LP1 plaintext (stand-in, assumption) same measure; LP2 s1-s6; planted even dealing on LP1 tiled to s7-s9 size
  (balanced blocks: in a fraction f of 24-blocks, words re-dealt so block means equalise), f = 0.25, 0.5, 20 trials each.
Run length stated: under 5 minutes.
