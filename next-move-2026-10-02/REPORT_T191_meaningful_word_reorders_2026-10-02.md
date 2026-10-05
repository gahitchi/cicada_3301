# T191 / T191b: word reorders with a "sense" (keyed columnar, rail fence, double columnar): NULL

2026-10-02, after the user wrote "every reorder has a sense. nothing is random while everything seems random."
Pre-registration: PREREG_T191_keyed_word_columnar.md (T191b added before its run). Scripts: scripts/t191.py, t191b.py. Results: results/t191_*.json, t191b.json.

## What a "reorder" can mean in LP2 (checked)
- Rune alphabet order: T190 was alphabet-free, so ANY secret alphabet order is already covered for its 20 streams. A meaningful order
  does not reopen it.
- Word order: T170 shows LP2's words are not in English order. Already null: fixed lags (T172), 12 simple reorderings (T173), 9,090
  number-driven reorderings incl. decimation, unkeyed columnar, prime/Fibonacci-first, GP-sum sorts (T175). The report listed keyed
  column orders as open.
- Because the collision rule watches the printed neighbours, any word reorder happened BEFORE encryption.

## T191: keyed columnar with a word from the book
321 distinct column orders (259 solved-LP words + 20 LP1 keys/Cicada terms, Latin and rune order), forward and inverse, on the whole text,
every page and every clause (1,926 candidates). Controls 3/3 (DIVINITY per page, CIRCUMFERENCE whole text, WISDOM per clause: each top, z 15.5).
Real best z 3.34 (clause, BOOC rune order); 50 page-shuffled copies give maxima 3.33 +- 0.37. P 0.49. NULL.

## T191b: rail fence and double columnar
Rail fence 2-60 rails (text), 2-30 (page), 2-12 (clause); double columnar with all 400 ordered pairs of the 20 named keys (2,598 candidates).
Controls 2/2 (rail 7 per page, DIVINITY then CIRCUMFERENCE: top, z 15.5). Real best z 3.34; null maxima 3.44 +- 0.34. P 0.59. NULL.

## Reading
If the words were reordered by a rule, it is not one of the classic transposition ciphers keyed by anything printed in the book, nor a
number-driven rule (T175). What remains: a reorder keyed by something outside the book, a free (hand-made) arrangement, or decoy word
breaks. The word-length channel cannot separate those; only a decrypt can.
