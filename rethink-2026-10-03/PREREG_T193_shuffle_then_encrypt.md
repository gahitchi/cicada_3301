# PREREG T193: shuffle all words, then encrypt, with one seeded generator (written 2026-10-03 ~13:00 local, before any real run)

## Why
T170 + T192: LP2's word lengths have no order and no drift, so if a real text is there, its words were shuffled across the whole text before
encryption. A whole-text shuffle of 2,896 words is a program's job. The natural program seeds one generator, calls the library shuffle, then
draws the key from the same generator. Its key then starts after the shuffle's draws (about 2,900-5,800 raw units), while every earlier generator
sweep (T17-T33, T120, T121, T185) decoded with the key starting at the generator's first output. So this family has never been searched.

## Model
seed -> generator -> shuffle(list of the 2,896 plaintext words) -> for each rune: key draw, collision check against the previous output with the
redraw coin (T120's programs: every native key map, coin outside / per collision / one unit / every loop test), 3 signs.
Shuffle consumption is simulated exactly per library on each seed's own stream:
- CPython 3 random.shuffle and random.sample (getrandbits with rejection); CPython 2 (random() per element, 2 units);
- PHP 7.1+ shuffle (php_mt_rand_range with rejection); Ruby 2.x/3.x Array#shuffle (masked retry) and 1.9 (float per element), both seedings;
- Java Collections.shuffle (nextInt with rejection); Perl List::Util::shuffle (one drand48 per element); C glibc/MSVC hand loops (n-1 or n draws).
Every centre offset is widened by +-60 units (word count off by a few, an extra call before or after the shuffle).

## Search
Seeds: the pre-registered T120 list (21,507 strings for Python 3/2; 4,310 numbers for all). 9 generator families (PHP 5 dropped: its shuffle used
the libc generator, not mt_rand). Cipher start: rune 0 of LP2, 300-rune window. Score: T120's order-free English unigram + short-word oracle
(per rune). Stage-1 abandon at -0.30 after 40 runes.

## Gates
- Pass bar 0.00 per rune (T120's bar; T120 controls 0.48-0.68, random seeds -0.86).
- Planted controls: 9 (one per family), true seed hidden among 30 other list seeds, offset either the exact shuffle offset or anywhere in the window.
  Must come out on top with the exact seed, offset, sign and map before the real result is read.
- Null: 10 surrogate ciphertexts (i.i.d. key + collision redraw on held-out English with the real word lengths), identical search; real best must
  exceed every surrogate maximum and the bar to count.
- Limits stated in advance: plaintext under a letter substitution is not covered (unigram score); seeds outside the list are not covered.
