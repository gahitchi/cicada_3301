# T280 prereg: linked shuffle (13 Oct 2026 16:35 local, before any LP2 number)

User (13 Oct): "maybe pages have shuffled words and each one is connected to another word in LP2 but that's not placed near it."
Assumption: the printed order is a placement where each plaintext word's successor sits at a far position set by a rule.
Only rules visible key-free are testable: rules from the word's LENGTH (kept by encryption) or from position alone.
Rules from the word's letters or value (e.g. its GP sum) are invisible until the words are decrypted.

## Rules (each in both directions, all mod N = 2896 words)
A. Word-carried offset, successor of word i at i + s*d(len_i):
   d = k*len (k 1-60); len+k (k 1-60); prime(len)*k (k 1-10); fib(len)*k (k 1-10); len^2, len^3, tri(len), 2^len, len!;
   rune-space: successor = word holding rune start_i + k*len_i runes (k 1-60).
B. Position gaps, chain p_{t+1} = p_t + s*g_t: g_t = t, tri(t), t^2, prime_t, prime gap_t, fib(t), 2^t (all mod N), and the running sum of the rune lengths of the words visited so far;
   scored from every start word, best start kept.
Excluded (done elsewhere): fixed lags (T172), decimation/prime/Fibonacci positions (T175), columnar/rail fence (T191, T259), sorts (T263),
golden-angle / primitive-root / totient orderings (nature-math thread).

## Score
Mean directed English length PMI over the links the rule implies (English joint of adjacent word lengths from the T255 corpora).
z per rule against 300 book-wide shuffles of LP2's own lengths (same procedure, best start for B). Global statistic: max z over all rules.
## Pass bar
FOUND if LP2's max z beats the null max-z distribution at P < 0.01 AND planted controls (English chunks laid out by a rule, collisions
to next free slot) are recovered at >= 80% (their rule above the null 99th percentile of max z). Otherwise NOT FOUND, with power stated.
