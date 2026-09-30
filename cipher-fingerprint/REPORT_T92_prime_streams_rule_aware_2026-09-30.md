# T92 Prime and totient streams under the exact collision rule: NULL (2026-09-30)

Pre-registration: PREREG_T92_prime_streams_rule_aware.md (with Amendment 1, calibration). Scripts: scripts/rab.c (rule-aware beam decoder), scripts/t92.py.
Results: results/t92/ (controls.json, real.json, null.json with the top 200 decodes each, logs).

## Result
No key in the search decodes the unsolved pages. The best of about 1.6 billion keys scores -4.65 per trigram over 300 runes on the book-spelling model
(-4.37 on the letter model). The pass bar is -3.0, held-out English scores -2.33, and a null ciphertext with a random key reaches -4.55 under the
same search. So the real pages score like noise. Nothing passed, so there was no candidate to check against the R8 pairs.

## What was searched (new compared with earlier lanes)
- Key k_t = prime_{o + dir*t} mod 29 + a (+/- DIVINITY or FIRFUMFERENFE at any phase). Stream offsets 0-19,999 alone, 0-999 with a word key.
  Both directions, all 29 shifts (this covers primes, phi(p) = p - 1, and Atbash or Atbash+3 layered on top), and three signs (c-k, c+k, k-c).
  Decoding started at each of the 62 page, segment and red-heading starts. A stream running on from an earlier start reaches every later start at
  some offset, so continuous streams are covered as well.
- **Rule-aware decoding, the first time this has been run.** The decoder allows a key skip only where the rejected output would have equalled
  the previous rune. That is the collision rule T91 found: advance one, or advance two. Earlier decoders let a skip happen anywhere at a penalty,
  which gives noise paths more freedom. The beam (width 32) branches only at those rule-consistent points, so the key's drift is followed exactly.
- A deterministic always-advance rule is ruled out without a search: it would leave no doublets, but the pages keep about 19% of the expected number.
  The beam models the rule at its fitted rate (it may or may not skip at each branch point).
- Earlier lanes already closed these streams from index 0 at page starts (T34b), reversed streams (T66), and any map of them without drift (T11).

## Controls (gate passed)
There were six plants of 300 runes each, three of Holmes text and three of solved Liber Primus text. Each was encrypted with a random offset,
direction, sign, shift and rule, two of them with a DIVINITY or FIRFUMFERENFE sum, and with the collision rule at q = 0.8. Each was written into the
real stream at a random start. All six were recovered exactly as the top candidate, scoring -2.26 to -2.50. The next-best candidates were
near-duplicates of the true decode.

## Note
One null candidate scored -3.96 on a failed decode: the stream index ran below zero, so the output was all F. It is excluded above, which leaves the null
best at -4.55. No real candidate was affected.

## What this closes
The book-derived members of the T91 survivor set are gone for offsets up to 20,000 (1,000 with word keys) at every structural start: the prime and
totient streams, including as An End's method without its F rule, and their sums with the solved word keys. What remains of the survivor set is
keys that look random and are not these streams: a PRNG or pad, another number stream, or a key taken from somewhere else in the book by an
unknown rule.
