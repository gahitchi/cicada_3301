# T131 Layered cipher keyed from the book: NULL (2026-09-30)

Pre-registration: PREREG_T131_layered_book_keys.md. Script: scripts/t131.py (engine libcdz.so with an inner per-position offset). Results: results/t131/.

## Result
Nothing decodes. 90 layer configurations (15 book keywords as an inner Vigenere layer, 2 signs x 2 phase modes = 60; as an outer keyword-mixed
alphabet, 2 directions = 30) x 261 book stream keys (plus the key-free prime and totient streams) x 11 crypto streams / CPython 3 random /
primes / totients x all maps and coin models x 61 starts x 3 signs.
- Inner layer: best -0.317 (CICADA, running from LP2 index 0), best IoC 1.337. Outer alphabet: best -0.269 (CIRCUMFERENCE, inverse), best IoC 1.322.
- Pass bars 0.00 and IoC 1.40: 0 hits. These maxima match what chance gives for this many decodes (T130: -0.270 over 25,778 keys on the real text,
  -0.34 per 2,000 keys on random text).
- Controls 12/12 (6 inner, 6 outer; plain, in-word anagram, substitution, substitution + anagram), each recovered with the exact stream, program
  and start (0.38-0.67, or IoC 1.66-2.23 for substituted texts). results/t131/controls.json.

## What the fingerprint allows a layer to be (checked reasoning)
- After the collision check: only a fixed one-to-one rune substitution. A layer that changes from rune to rune would destroy the doublet
  suppression (0.18x inside words, 0.23x across breaks, reading order only).
- Before the check: anything per rune; an additive keyword merges with the keystream into one key.
- On the plaintext: in-word anagram, substitution, reversal (T110 word lengths); covered by the order-free stage.

## What this closes, and what it does not
Closed: stream + periodic book keyword before the check, and stream + keyword-mixed alphabet after it, for these streams and keys.
Not closed: arbitrary (non-keyword) substitution alphabets; keywords outside the 15; stream keys outside the 261 (the full 25,778 list was
not crossed with the layers: that would take ~3 days on 4 cores); unpublished key material.
