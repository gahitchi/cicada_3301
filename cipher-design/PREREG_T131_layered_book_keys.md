# PREREG T131: layered cipher keyed from the book (2026-09-30, written before the real run)

User hypothesis (project chat 21:52): Liber Primus is layered. What the fingerprint still allows (checked reasoning):
- A classical layer applied AFTER the collision check must be a fixed one-to-one rune substitution. Anything that changes from rune to rune
  (Vigenere, running key, in-word transposition of the ciphertext) would destroy the doublet suppression, which holds in reading order at 0.18x
  inside words and 0.23x across breaks. A shift or Atbash outer layer merges with the key and is already covered by the order-free stage; a
  keyword-mixed alphabet is not.
- A layer applied BEFORE the check can vary per rune. An additive periodic keyword merges with the keystream into one key, so earlier stream tests
  (T120, T130) would miss "stream + keyword" unless the keyword is modelled. T92 covered primes/totients + DIVINITY/FIRFUMFERENFE only.
- Plaintext-side layers (in-word anagram, substitution, reversal) are already covered by the order-free IoC stage in T112/T120/T122/T130.

Tests:
- (a) Inner: periodic Vigenere keyword added to the keystream before the check, both signs, phase restarting at each start or running from LP2
  index 0. (b) Outer: keyword-mixed alphabet (deduplicated keyword runes, then the rest in Gematria order) applied to the ciphertext, both
  directions.
- 15 keywords (book spelling runes): DIVINITY, FIRFUMFERENFE, CIRCUMFERENCE, CICADA, LIBERPRIMUS, INSTAREMERGENCE, KOAN, INTUS, KNOWTHIS,
  GEMATRIAPRIMUS, SELFRELIANCE, THETOTIENTFUNCTIONISSACRED, ALLTHINGSSHOULDBEENCRYPTED, FINDTHEDIVINITYWITHINANDEMERGE, LIBERPRIMUSISTHEWAY.
  90 layer configurations.
- Keystreams: the 11 T130 crypto streams (6 maps, 3 coin models), CPython 3 random seeded with the key (string, and int for numbers; randrange /
  choice-style maps, 4 coin models), and the part-one prime and totient streams. Stream keys: T120 list items tagged lp:keyword, lp:title,
  msg-name (English and rune forms) plus 29, 761, 1033, 1729, 3301, 1595277641, 845145127: 261 keys. 61 starts, 3 signs, 300-rune windows.
- Engine: libcdz.so with a per-position inner offset (collision check on the final output). Same gates and bars as T130 (score > 0.00 or IoC >= 1.40).
- Controls: 12 plants (6 inner, 6 outer; plain, anagram, substitution, substitution + anagram): 12/12 recovered with exact stream, program and start.
- Cost: ~45 min on 4 cores.
