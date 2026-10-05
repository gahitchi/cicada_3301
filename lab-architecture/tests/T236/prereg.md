# T236 pre-registration (4 Oct 2026, 20:40 local, before any synthetic map was scored)

Claim under test (user hand-off, 18:00): the 27x27 map of LP2 runes 1-729 holds two "three-generator" motifs (I-{O,R,G}-N and
L-{C,I,EO}-EA) that share a 2z/3z totient fork (phi(A)=2z, phi(Q)=3z, centres in phi^-1(z)); 0.4% of 500 generator maps hold one.

The repo has no code (markdown only), so the detector is re-implemented from its definitions (tests/T236/motifs.py):
structure = equal-step a-m-c on a row, column or diagonal; three-generator motif = three structures with the same end values,
three distinct centre values sharing one totient z; geometric tie = the three endpoints at one end form an equal-step line
(the EA-EA-EA / N-N-N mirror). On the real grid this finds 7 undirected motifs, of which the two named ones are the 2z/3z pair.

Whole-procedure statistic (what a search like theirs could have reported): a map "succeeds" if two mirror-tied motifs with different
end values share the same pair of ratios (phi(a)/z, phi(c)/z), in either orientation. Also reported: their narrow statistic
(number of motifs with phi(a)=2z, phi(c)=3z).

Null: 1,000 synthetic 729-rune maps from the bench generator (uniform 29 values, a would-be repeat redrawn with prob 0.8363).
Bar: success rate under 1% keeps the lead live; over 5% closes it; between = undecided.
Controls: plant a 2z/3z fork pair (L-{C,I,EO}-EA with an EA mirror; I-{O,R,G}-N with an N mirror) into 20 synthetic maps; the detector
must find both.
Step 1 (key-free, block 0 vs blocks 1-16) is reported alongside, descriptive only.
