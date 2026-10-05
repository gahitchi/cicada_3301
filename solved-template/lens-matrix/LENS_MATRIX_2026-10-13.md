# Lens matrix: the solved book's own methods vs the parts of LP2 they could act on

Thread "What the solved pages teach", 13 Oct 2026 (local). Asked by the user's idea that "everything is hidden in plain
sight and the right lenses are described by the book itself". Rows are the methods the solved pages use or name.
Columns are the parts of LP2 a method could act on. IDs are registry records (`lab-architecture/registry/records/<id>.json`)
unless marked "map" (research-map/) or "probe" (this folder, run today, seconds each).

Legend: **C** covered (null or fact) · **C\*** covered today by a probe in this folder · **U** undecidable key-free, needs a
candidate key or plaintext · **x** the method has no meaning for that part · **N** never tried (none left, see below) ·
**skip** left to the "Nature's math and Cicada" thread on purpose.

## What LP2 is made of (columns)

- **Key**: random-looking numbers added mod 29 on one continuous stream (T91, T207).
- **Skip rule**: a would-be doubled rune is re-keyed about 4 times in 5; the 1 in 5 escapes look like a coin (M-A3, T150).
- **Word shuffle**: real English words, order destroyed book-wide by a random-like permutation before encryption (T255, T263, T265).
- **Sections and red title sentences**: 9 pages open in red; red headings are their own 1-4-word title sentences (T262, T276).
- **Plaintext checksum**: LP1's aphorism clauses have prime Gematria Primus sums (T50: 37/55 vs 8 expected).

## The matrix

| Lens (what the solved book does) | Key | Skip rule and escapes | Word shuffle | Sections and red titles | Plaintext checksum |
|---|---|---|---|---|---|
| **Printed key word** (DIVINITY p1-2, CIRCUMFERENCE p12-13; both words also appear in clear elsewhere in LP1) | C: any word as a repeating key dead to period 97 (M-A2, T60, T54); as a layer T131; as a generator seed T120 (21,507 book strings), T17b, T28 | U: an escape coin drawn from a word's bits looks like a coin (T150 stated limit) | C: keyed columnar / rail fence / double columnar with book words T191 | C: headings as keys or passwords T181, T221, T39, T183, T185 (MT reseeded at headings) | x |
| **Shift** (Atbash then +3 on p4-7) | C: period 1 inside M-A2; per-section shift T224, T251, T254, T260 | **C\*** collision fixed by a shift c±d instead of a new key value: no difference cell stands out (max \|z\| 2.6 of 28; a fixed shift would leave +17 sd) | C: fixed-lag and stride reorders T172, T259, T272 | C: one key + shift per red-opening run T260 (P 0.04 vig, gibberish) | x |
| **Atbash / reversal** (p0, p4-7) | C: Atbash after a key = Beaufort sign, in every bench decoder; reversed direction T145, T23; mirrored key T151, T151c, T147 | **C\*** collision fixed by Atbash (c -> 28-c): sum-28 cell z -0.06 (a fixed Atbash would leave +17 sd) | C: reversed / mirrored word order T173 | C: a method switch per section would change cipher statistics; none change at the 9 openings (T261) | x |
| **Primes minus one, the totient** (AN END p71) | C: T92, T112, T152, T211, M-B3, T202 at any offset; behind a secret alphabet T190 | C: prime-numbered counting escapes T150; prime strides T153 | **skip** (Nature's math thread) | C: totient streams restarted at section starts M-B3, T190 | x (AN END used it as a key, never as a check) |
| **Gematria Primus values** (rune = prime) | C: solved words' GP numbers and squares as keys T55, T52; book's own runes T27, T225 | C: survivors spread evenly over all 29 runes (T93, chi2 27.8/28), so the escape ignores the rune's prime | C: in-sentence sort by gematria T263; sort by GP sums T175 | C: page / line sums prime M-F16, T40-numerology | C: cipher-side clause and word sums T42-numerology; T52 |
| **Prime clause sums** (LP1 aphorisms, T50) | C in part: LP1's own clause sums are inside the solved-book streams of T203 only as raw text, not as the sum sequence: never tried as a stream (item 1 below) | x | x (a checksum cannot steer a shuffle; see the checksum column) | C: run word counts not designed T275; clause lengths T41-numerology | U: the T50 oracle is ready (99% power on the whole book) but needs a candidate plaintext. Because the shuffle is book-wide (T265, weak), an LP1-style clause checksum cannot survive in LP2's clauses: it could only be whole-book or set after the shuffle |
| **Bare F that skips the key** (LP1 Vigenere sections, AN END) | C: book-wide T231, M-J19 (455 F vs 444; rule gives ~720) | C: the bare F is LP1's own skip rule; LP2's escapes are not tied to plaintext (T94) or position (T204) | x (letter-level rule) | **C\*** per red-opening run, since LP1 used the rule only in some sections: no run carries it. Highest run z +2.1 of 9; run 1's +1.8 is closed by its 2-rune words, 0 of 28 end in F where the bare-F OF would put ~5 | x |
| **Red-opening rule** (cipher runs start on pages whose first line is red) | C: key restart at the 9 openings T260; picture runs T254; drop caps T223, T251 | C: escape rate the same in every run T261, T232 | C: shuffle inside each run vs book-wide T271 (book-wide) | C: T262, T276 (FACT); T275 counts not designed | U: a per-run checksum is impossible if the shuffle is book-wide (T271) |
| **2016 "words are the map, numbers are the direction"** | C: the message as a key T54; "meaning is the road" T53 (argument) | U: "numbers give the direction" read as the escape bit stream is coin-like (T150) | C: number-driven word reorders T175 (decimation, columnar routes, prime/Fibonacci-first) | C: T53 reading orders; T23 | C: the message as a checksum oracle T50, T51 (map-road-direction/) |

## What today's probes add (seconds each, files in this folder)

1. **Collision fix by an LP1 move** (`probe_collision_fix.py`). If a would-be doubled rune were fixed by a deterministic
   LP1 move (shift by d, or Atbash), one difference or sum cell would stand ~17 sd high. LP2's 28 difference cells peak
   at |z| 2.6 and the Atbash cell is at z -0.06. **The fix is a fresh key value, not a book move.** (Probably implied
   by T91's fingerprint matrix; now explicit.)
2. **Bare F per section** (`probe_F_per_run.py`, `probe_F_run1_OF.py`). LP1 left F bare only in some sections, so the
   book-wide test could have diluted one LP2 run using it. No run reaches the rule's level; run 1 sits between
   (34 F vs 25 expected, 42 with the rule) but has **0 two-rune words ending in F** (chance 1.0; a bare-F OF gives ~5).
   **No LP2 run uses the bare-F rule.**

## What is left, cheapest first

Every cell is now covered, out of scope, or undecidable without a candidate. The honest reading is that the book's
own lenses have been applied to every part of LP2 they can reach key-free, and the ones that remain act through the
key or the checksum, which only light up once there is a candidate plaintext.

Two small things remain, both cheap, neither structural:

1. **LP1's prime clause sums as a number stream** (row "prime clause sums" x key). The sequence of LP1's clause GP sums
   (55 aphorism clauses, or all clauses), mod 29 and as a*x+b, at any offset under the skip rule, through the T202
   runner. Minutes. Low prior: the key behaves like generator output and 18 math streams are closed.
2. **Wire the T50 prime-clause oracle into the lab's acceptance gate** (row "prime clause sums" x checksum). Not a test:
   any future candidate decryption gets checked for whole-book prime clause sums (the shuffle keeps the multiset of
   words, so whole-book sums survive it; clause sums do not). Cost: an hour of plumbing in the bench, which the lab owns.

Out of scope here by request: shuffle orderings by primes, totients, primitive roots and the golden angle (Nature's
math thread).
