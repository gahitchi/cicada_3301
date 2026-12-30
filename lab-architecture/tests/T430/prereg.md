# T430 prereg: one seeded program shuffled the words, then gave the key (T193 recast), written 30 Dec 2026 before any sweep
1. CLAIM: a library shuffle (CPython 3/2, PHP 7, Ruby 2/3, Java, Perl, C hand loop) seeded with one 32-bit number produced the printed word order of the whole book, or of s7-s9 (words 1,783-2,895).
2. MEASURE (frozen): undo the seed's shuffle on LP2's word lengths (runes, cap 13); score with the order-3 length model of power.py trained on 9 held texts; z against random orders of the same lengths.
3. BAR: family-wise 5% over every seed x library x scope tried (full sweep: 2^32 x 8 x 2 -> z 7.08; T120 seed list -> 5.17; seeds < 2^24 -> 6.27).
4. POWER (measured before the sweep): English chunks over the full-sweep bar 36/36 at whole-book size, 9/36 at s7-s9 size; LP1-like text 7.15 and 4.43 (scaled). Only scopes with power >= 0.8 for LP1-like text may be called NULL; others UNDERPOWERED.
5. CONFIRM: any hit is decoded with the key drawn after the shuffle (T120 engine, 4 coin models); counts only if it reads. Cap: no run past 30 min without the user's yes.
