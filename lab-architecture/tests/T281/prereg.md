# T281 prereg: two-step shuffle chains on the real LP2 (13 Oct 2026 18:35 local, before any LP2 number)

Origin: user 13 Oct ("use the real one. if your test text misses an operation that cicada did, nothing will come out");
coordinator: every shuffle search so far assumed ONE ordering operation; search chains of TWO.
All searches run on the real LP2 word lengths (runes). English text only enters as (a) the English length-pair table
used for scoring and (b) planted controls that measure power.

## Building blocks
Inner orderings F (defined for any block size n, each used forward and inverted): identity, reversal; frac(i*a) sorts for
a = golden (phi-1), 1/phi^2, sqrt2-1, sqrt3-1, e-2, pi-3, ln2; strides i*s mod n (s = primes 2-61, 1033, 3301);
van der Corput prime bases 2-29; powers of a primitive root mod the next prime >= n and mod 3301; (i+1)^e mod p
(e = 3,5,7,11,13,17); sort by phi(i+1).
Outer book-wide orderings O: F on the whole book + every stride coprime to 2896 + columnar read W = 2-60.
Book units: whole book, the 9 red-opening sections (T262/T271 word ranges), the 168 sentences (clause marks).

## Chain types (encryption order -> undo)
TA: F inside each unit, then O across the book (undo O, then F with LP2's unit sizes).
TB: O across the book, then F inside each printed unit (undo F, then O).
TC: F on the order of the 168 sentences, then F on the words inside each sentence.
TE: a T280 link placement (426 length rules), then O across the book (undo O, then score links).
## Score and nulls
TA-TC: mean English length PMI of adjacent words in the restored order (rune-length corpora, nature-math nm.py model).
TE: T280 per-rule z (by invariance a book-wide O on a random shuffle is still a random shuffle, so T280's null applies).
Null: the same full search on 100 book-wide shuffles of LP2's own word lengths; per type, statistic = max over its chains.
## Pass bar
FOUND if min over the 4 types of P (vs that type's null max) x 4 < 0.01 AND planted two-step chains (16, 2 per pattern)
are recovered >= 80% (planted chain above that type's null 99th percentile). Otherwise NOT FOUND, with power stated.
Not covered: chains of 3+ steps; orderings keyed by a secret; units other than book/section/sentence; the 2.5M-alpha
frac(i*a) family as the inner step (only named alphas).

## Amendment 1 (13 Oct 18:46 local, before reading any LP2 number)
The 100-replicate null runs ~4x slower than timed (CPU shared), so the null is cut to 30 full searches. Gate for TA-TC is now also
analytic: every content-free chain has the same single-chain null (20,000 shuffles, tests/T282/null_single.json), so
P = (number of chains) x normal tail of the best z, x 4 types < 0.01; the 30 empirical maxima check that tail. TE keeps T280's per-rule z
with P = (outer orderings x rules) x normal tail.
