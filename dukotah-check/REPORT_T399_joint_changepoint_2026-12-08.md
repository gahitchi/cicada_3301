# T399 One construction switch for the front-leaning signals? (8 Dec 2026)
Prereg: PREREG_T399_joint_changepoint_2026-12-08.md. Scripts t399.py (frozen), t399b.py (post-hoc variant). Run: about 8 min.

## Signal check first (raw counts, in-word pairs 6 runes apart, 1,290 slots)
- Lag-6 equal: 32 vs 45.3 expected. Half A 14 vs 24.1; half B 18 vs 21.3. Front-leaning, as held.
- Affine c2 = (24 - 2 c1) mod 29: 80 vs 44.5. Half A 42 vs 23.6; half B 38 vs 20.9. NOT front-leaning: both halves carry it about equally.
  The premise that it belongs to the front batch fails on our count.

## Frozen test (all four signals)
- Named cuts, joint J (sum of four front-minus-back z): s2 -1.04, s3 1.71, s4 1.48, s5 4.96, s6 4.68, s7 5.15, s8 4.11, half line (img 45) 4.24.
  (s9 start 7.16 is a small-tail artefact: back side only 308 runes; outside the free-scan limits.)
- Free scan max J 6.63 at img 63 (inside s8); 47 of 2,000 rotations reach it. Max of the weakest signal (min D) 1.16, also at img 63; 18 of 2,000 reach.
- Each signal's own best cut: step 12 img 51, lag-6 img 43, affine img 63, gap correlation img 58. Spread 4,725 runes; 217 of 2,000 rotations as tight.
- Frozen verdict: J and min-D pass, agreement fails. The joint maximum sits at img 63, set by the affine signal, which has no front lean.

## Post-hoc variant (affine dropped, labelled post hoc)
- Step 12 + lag-6 + gap correlation: max J 5.07 at img 51 (218 of 2,000 reach); max min-D 1.44 at img 44 (58 of 2,000).

## Reading
- The front-leaning signals do lean together (the joint lean is above rotations), but they do not switch off at one shared
  word position: their own best cuts run from img 43 to img 58, and the joint score is flat across s5, s6, s7 and the half line
  (4.2-5.2). One sharp batch boundary is not supported; a gradual change over roughly img 40-58 fits as well.
- The affine lag-6 rule is book-wide and should be dropped from the "front batch" list.
- Status: NO SHARED SWITCH (frozen agreement rule fails). Logged: weak joint front lean.
