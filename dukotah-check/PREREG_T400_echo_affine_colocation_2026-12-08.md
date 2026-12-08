# PREREG T400 - do the lag-5 echo and the affine lag-6 rule share words or runes? (written 8 Dec 2026 before running)
Why this lead (over smooth drift): T399 already showed the front lean has no sharp cut, and a smooth-drift test on 4 weak
signals has little power. Echo and affine both hold in both halves; if they come from one in-word mechanism they must
co-locate, which is a sharp yes/no check.
Data: LP2 stream s1-s9 (12,956 runes), words from atomic/runes.csv.
 E pairs: in-word (i, i+5) with c[i] = c[i+5]  (T354: 104).
 A pairs: in-word (i, i+6) with c[i+6] = (24 - 2 c[i]) mod 29  (T399: 80).
Statistics: W = words holding at least one E and one A pair; S = E-A pairs that share a rune (any endpoint in common or
nested so that one pair's endpoint is the other's endpoint).
Null: 10,000 draws; each word's A pairs (as in-word offsets) are moved, as a set, to another word of the same length
(permutation within each exact length), E pairs fixed. This keeps length effects and each rule's own count.
Rules: ONE MECHANISM if W and S are each reached by <= 100 of 10,000 AND each half (img 17-44 / 45-72) reaches <= 1,000 for
W or S. INDEPENDENT if both W and S are at or below their null medians+1 sd... simpler: INDEPENDENT if both are reached by
>= 1,000 of 10,000. Otherwise UNDECIDED. Run: under 3 minutes.
