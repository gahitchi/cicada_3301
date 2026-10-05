# T190 pre-registration: sacred number streams behind a keyed (secret) rune alphabet

Thread "Where should we move now?", 2026-10-02, written before any real-data run.

## Hypothesis (new mechanism)
LP1's AN END was enciphered with a sacred number stream (phi(prime)). LP2 may use the same kind of stream with ONE extra layer:
a secret rune alphabet, c = sigma(p +- k) (Quagmire III/IV style), or more generally "the key value picks one of 29 fixed alphabets".
The fingerprint allows exactly this layer after the collision check (T131). With a random key it is invisible, but with a KNOWN stream
it is not: all positions that share a key value form one monoalphabetic substitution of English, so their pooled IoC is ~1.7, whatever
sigma is. This is sigma-free, sign-free (Vigenere/Beaufort/variant) and order-free (in-word anagram, plaintext substitution do not change it).

Why untested: T131 tried only 15 keyword alphabets; T92/T112/T152 decode in Gematria Primus order (sigma = identity); the community's
Quagmire work (aldegonde) covers periodic and autokey keys only; periodic Quagmire is already excluded by column IoC.

## Statistic
Grouped IoC kappa = 29 * sum_g sum_c n_gc(n_gc-1) / sum_g n_g(n_g-1), groups g = key value. English (letter level, GP runes) ~1.7; random 1.0.

## Streams (fixed list)
S1 primes p_n; S2 p_n - 1 (= phi(p_n), AN END); S3 phi(n); S4 sigma(n); S5 tau(n); S6 p_{p_n}; S7 prime gaps; S8 running sum of primes;
S9 composites; S10 pi(n); S11-S14 digits of pi, e, golden ratio, sqrt2 in base 10 (10 groups); S15-S16 pi and e in base 29;
S17-S20 book running keys (cyclic): LP1 solved plaintext forward/reversed, LP1 solved ciphertext forward/reversed.
All mod 29 except S11-S14.

## Modes
A locked, continuous over LP2 from rune 0: key index = rune index + o, o in [0, 40000) (book keys: every offset of the cycle).
B locked, restart at each of the 9 sections: o in [0, 4000) per section; score = max over sections of the section z.
C redraw drift (the decoders' standard model): beam over skip events (skip prior 0.028, up to 2 consecutive), online Dirichlet
  predictive score per group, restart at LP2 rune 0 and at each section start, o in [0, 64).
"Locked" covers the M2b collision rules (skip the plaintext rune, or insert a null) that keep key and text in step; never modelled before.

## Gate and controls
- Null: the same search (same modes, same offset ranges) with each stream replaced by a random stream of the same alphabet size,
  >= 100 replicates for A/B and >= 20 for C. Family: 20 streams x 3 modes; pass = real best beats the null family maximum at P < 0.01
  (Bonferroni over the 60 cells, so per-cell P < 1.7e-4, estimated by a normal fit to the null maxima where replicates run out).
- Planted controls before the real run: English (letter level) encrypted with S2 and S4 at a hidden offset with a random sigma, for
  each mode (locked with null insertion; redraw with q = 0.81), plus one with in-word anagram + substitution. Must be recovered at the
  planted offset and above the bar; at least 5 of 6.
- A pass is a lead only: it then needs sigma recovered (assignment on the 29x29 table) and an English decode.

## What it closes / does not
Closes: these 20 streams with ANY fixed output alphabet (or any key-indexed family of alphabets) under locked rules, and under redraw at the
listed starts. Does not close: other streams, other start points under redraw, alphabets that change along the text.

## Amendment 1 (2026-10-02 22:30 local, AFTER the first real run; stated openly)
The uniform random-stream null is wrong for streams with skewed values (tau(n), prime gaps, book plaintext): uneven group sizes alone move
both kappa (down) and the beam score (up). Mode C showed z 10-23 for exactly those streams while mode A sat BELOW its null, the signature
of this artefact. Replacement null, as the doctrine's shuffle gate: for each stream, 10 replicates drawn i.i.d. from that stream's own
value distribution, same search. Pass bar unchanged (beat the per-stream null clearly, z > 4 on a normal fit, and look like the plants).
