# T430: can one seeded program behind the word shuffle and the key be recognised? (30 Dec 2026, preparation only, no sweep run)
Asked: prepare T193 (registry NOT_RUN): one small program, one starting number, shuffles LP2's words and then draws the key. User said yes to preparation only.
Files: prereg.md, power.py (47 s), power.json, speed.c + mt.h (timing), chk.c (shuffle replica = CPython 3 random.shuffle, checked on seeds 5 and 1033, 12 items, exact).

## Already covered
- Key half alone at the book's start, offset 0: T24/T24b and pnotisdev (all 2^32 seeds, PHP/glibc/MSVC/py3/Java/Ruby/Perl, coin-aware), T120/T121/T200: NULL.
- Key starting AFTER a shuffle's draws (about 1,100-5,800 draws in): nobody (prior-searches 4 Dec, item 1). Shuffle half alone: never run.

## Own measurement: is the right shuffle recognisable from word lengths?
Undoing the right shuffle gives the original word order back; the question is whether word lengths alone show it among billions of wrong seeds.
| | whole book (2,896 words) | s7-s9 (1,113 words) |
|---|---|---|
| ordinary English, z of true order (36 chunks, 9 texts) | 8.0-15.0 | 4.8-9.5 |
| LP1 (Cicada's own solved text, 714 words: z 3.55), scaled | ~7.2 | ~4.4 |
| wrong seed (random order), highest of 200,000 | 4.5 | 4.4 |
| bar for a full sweep (2^32 seeds x 8 libraries x 2 scopes) | 7.08 | 7.08 |
| English chunks over that bar | 36/36 | 9/36 |
Order-4 model is weaker (LP1 2.74); order 3 frozen. LP2 as printed: -0.86 (book), -0.21 (s7-s9).

## Inference
- The scope where a word-length check works (whole book) is the scope LP2's own data rules out: a random shuffle of s1-s6 destroys step 12 (T374: 0/500 shuffles). The scope the data allows (s7-s9 shuffled) is where it fails: Cicada-like text gives ~4.4, wrong seeds reach 4.4 by themselves in 200,000 tries. A right seed would be invisible. Smaller scopes (one section, per sentence) are weaker still.
- Key half as confirmation: strong only if the program is literal. The T422 machine needs word redo (even/odd sums), first-rune redo and copy steps; if those use the same generator, a literal decode loses step within the first few words. And the s7-s9 key would start after about 7,800 s1-s6 runes plus redraws. Confirmation would be fragile; it is also a key search, which the user ruled out.
- Run time on this machine (4 cores), measured: 17.6 us per seed at s7-s9 size, 33 us whole book (one library). Full 2^32: ~5 h (s7-s9) / ~10 h (book) per library; all 8 libraries both scopes ~120 h. T120 seed list (26,000 seeds): seconds.
- RECOMMENDATION: do not run the full sweep. It could not recognise a right answer where the data allows the shuffle, and where it could, step 12 already says no. A null would rule out nothing except a whole-book library shuffle of ordinary-English-like text, already unlikely.
- Not covered: a shuffle that keeps 12-word blocks (one fixed 12-order; T375 says lengths can't recover it), plaintext not English, seeds above 32 bits or strings outside the T120 list.
