# T252 (5 Oct 2026, 08:50 local): cyclic pad, made decidable with word scoring? Power check

Retry of T239's open item with T251's word scorer. A pad of length P reused cyclically means the first W key values are reused at
the head of every pass; pass b starts at an unknown rune (key index b*P minus redraws so far, searched over +-3 sd).
Gibbs over K[0:24] and the pass starts, decrypts scored as English words (cyclic_heads.py).
Power check (P = 729): with the true starts and key, 5 heads score -205 and 10 heads -499; noise fits reach -212 and -483, and the
fit recovers 12-17% of the key. Pass heads start mid-word and drift inside the head, so too few whole words are scored.
Not identifiable; not run on LP2. Cyclic pads with periods > 97 stay open.
