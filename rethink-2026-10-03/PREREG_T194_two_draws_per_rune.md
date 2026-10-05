# PREREG T194: two key draws per rune (per-rune affine cipher) from a book-seeded generator (written 2026-10-03 ~13:05 local, before any real run)

## Why
The T91 fingerprint cannot tell c = p + k from c = a*p + b with fresh a (1..28) and b (0..28) per rune: both give a flat, random-looking
ciphertext with the same collision rule. A programmer who wants "more than Vigenere" writes the second. Every generator sweep so far assumed one
key draw per rune, so with the right seed it would still have decoded garbage after the first rune.

## Model
Per rune: draw a and b from the generator (8 variants: c = a*p + b or c = a*(p + b); a drawn first or b first; a = draw from 28 values + 1, or a
draw from 29 values redrawn while 0), every native range idiom (T120's 14 key maps, applied with modulus 28 or 29), collision check against the
previous output with T120's 4 coin models; a collision redraws both a and b.
- Part A: key from the generator's first unit, reseeded at T120's 61 page, segment and red-heading starts (300-rune windows).
- Part B: after a whole-text shuffle (T193's exact per-library offsets +-60 units), cipher start rune 0.
Seeds: T120's pre-registered list (21,507 strings for Python 3/2, 4,310 numbers); the 9 T193 families.

## Gates
Same as T193: bar 0.00 per rune (order-free unigram + short-word oracle); planted controls (one per family, alternating parts A and B, true seed
among 20 decoys) must come out on top with exact seed, offset, start and variant before the real result is read; 10 surrogate searches as null.
Not covered: plaintext under a letter substitution; the "-b" sign conventions; seeds outside the list.

## Amendment 1 (~13:10 local, after controls 9/9, before the real run)
Null reduced to 5 surrogate searches: one T194 search costs ~4x a T193 search (8 variants, two parts), and 10 would take ~2.5 h.
