# T400 Do the lag-5 echo and the affine lag-6 rule share words or runes? (8 Dec 2026)
Prereg: PREREG_T400_echo_affine_colocation_2026-12-08.md. Script scripts/t400.py. Run: about 3 min.
Picked over the smooth-drift lead because it is a sharp yes/no check: one in-word mechanism must put both in the same places.
Counts: 104 echo pairs (c[i] = c[i+5] in a word), 80 affine pairs (c[i+6] = 24 - 2 c[i] mod 29 in a word), s1-s9.
Null: each word's affine pairs moved as a set to another word of the same length, 10,000 draws.
- All: words with both W = 18 (null median 14; 1,396 of 10,000 reach). Pairs sharing a rune S = 9 (median 8; 4,853 reach).
- Half A: W 9 (median 8; 4,158), S 4 (median 5; 7,761). Half B: W 9 (median 6; 1,395), S 5 (median 3; 2,359).
Verdict by frozen rule: INDEPENDENT. The two in-word signals sit where word length alone would put them; they do not share
words or runes beyond that, in either half. Two separate in-word effects, not one mechanism. Closed lane: echo/affine co-location.
