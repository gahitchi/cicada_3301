# Where to search now: a foundations audit of LP2 (2026-10-03)

Thread "Where to search now". Read: MEMORY, research map (residues, blind spots, never-analysed gaps, change log to T191), DIRECTIONS 2026-09-30,
T190/T191 reports, T91-T95 fingerprint reports, T110-T112, T170-T177. Labels: **(checked)** measured in a named report; **(judgement)** my estimate;
**(interpretation)** a reading, not evidence. Times are local (UTC+2).

## 1. The question behind the question

Yesterday's answer was "known plaintext from an unscanned source text". The user asked again, so this audit does not look for another key
family. It asks which of our settled conclusions could be wrong or over-read, and what each error would open.

## 2. The conclusions, one by one

| Conclusion | How solid | What could be wrong | What it would open |
|---|---|---|---|
| Additive key mod 29 plus a soft collision rule (T91) | Very (109 constructions, two plaintext pools) | Only constructions invisible to statistics: e.g. a per-rune affine map c = a·p + b with two fresh key draws per rune | Generator lanes re-run with "two draws per rune" consumption (book seeds only, ~1-2 h). Low odds, ~0.3% (judgement) |
| The 1-in-5 escape is a coin (T93-T95, T150) | Very | "Key in a 6-7 value set" was never testable (power 1%) | Nothing cheap: needs exact key values (a crib) |
| One layer (T110, T131) | Very, for the cipher | Layers can only live in the key path | Nothing new in the text itself |
| Key looks random at every lag (T91, T111) | Very | – | Keeps every remaining key family "large" (PRNG, hash, pad) |
| **Plaintext is English letter by letter (T110)** | Depends on T170 | T110 reads the language off the word lengths. If the breaks are decoys or there is no plaintext, the lengths say nothing about the language | Language-free stages already exist (IoC since T112); old trigram-only sweeps (T17-T33, T92) would be blind to a non-English text |
| **Words reordered before encryption, or decoy breaks (T170)** | The finding (no word order) is very solid; the two readings are not the only ones | A third reading was never weighed: **(c) no plaintext at all**, i.e. generated runes with English-shaped word lengths drawn one by one | This is the one foundation that changes the value of every route. Testable key-free: T192 below |
| Key inside the book (user's belief, LP1 precedent) | Interpretation plus precedent | Every direct reading is closed: words, phrases, numbers, streams, generators, hashes, drawings, behind a secret alphabet | Only unmodelled derivations remain |

### Why reading (c) deserves a test (judgement)
Four facts that each look odd under "a real English text, encrypted" fit together under "word breaks laid down one at a time from a length table":
1. no word order anywhere, on any page or section (T170), while LP1 keeps it at z 4-6;
2. lengths that match English counted in plain letters (T110), not Cicada's own runic spelling (TH, NG, EA as one rune) that every LP1 page used;
3. a flawless key at every lag;
4. nothing that ever decodes, under five independent engines.
Against (c): all 15 quote marks sit on word breaks, apostrophes fall at contraction positions, the p55/p68 quotations share a 5-word opening (P ~6e-4,
post hoc), and the pictures and red drop caps mark section starts as in LP1. A designer could have arranged all of that, so these do not decide it.

## 3. T192: is there a real text under LP2? (pre-registered: PREREG_T192_is_there_a_text.md)

Result in §5: **LP2's words show none of the drift a real text has.**

## 4. Candidates ranked by information per hour (after T192)

| Rank | Move | Cost | Odds it decrypts (judgement) | Why here |
|---|---|---|---|---|
| 1 | **T193: shuffle-then-encrypt with one generator.** Seed a standard PRNG with a book seed, shuffle the whole word list with the library shuffle, then draw the key from the same generator. Every earlier generator sweep started the key at the generator's first output, so this whole family was invisible to them. | ~1-2 h on 4 cores (T120 engine + offset simulation) | ~0.5% | T192 leaves a whole-text reorder as the only way LP2 can still hold a real text in a reordered form; a whole-text shuffle of ~2,900 words is what a program does, not a person, and the program that shuffles is the program that encrypts. In the user's words: everything seems random, nothing is |
| 2 | Generator lanes with two key draws per rune (per-rune affine map) | ~1-2 h | ~0.3% | The one cipher construction the fingerprint cannot see that a program writer might use |
| 3 | Known plaintext from a source text (standing) | minutes per upload | ~1-2%, and lower after T192: a whole-text shuffle or decoy breaks destroy any multi-word crib; only single-word bags survive | Still the only route that gives exact key values |
| 4 | Held long runs (glibc/MSVC at headings 3.5 h; T131 x 25,778 ~3 days; rest of T122 ~960 core-hours) | long | each <0.5% | Unchanged; only on request |

What to stop: page- or clause-local word reorders and bag-of-words cribs inside clauses (T192 says the text has no local structure left to restore);
any test that needs English word order.

Honest total odds, all routes: still a few percent. T192 moves weight from "real text, locally reordered" to "whole-text shuffle", "decoy breaks"
and "no plaintext". The last two cannot be decrypted by anyone; the first is exactly what T193 tests.

## 5. T192 result (pre-registered + Amendment 1, run 11:52 local)

| Sequence | chi100 z (heterogeneity of word lengths across 100-word stretches) | P vs global shuffles |
|---|---|---|
| 46 English chunks of 2,896 words (Sherlock, Moby-Dick, Pride, Emerson, Mabinogion, Kybalion, Discordia, Blake, Thomas, Liber AL) | **0.21 to 15.7, median 2.8** (all 46 above 0) | 25/46 below 0.01 |
| Same chunks, words shuffled inside each clause | power kept (29/46) | |
| Same chunks, whole text shuffled (negative control) | ~0 | 0/46 below 0.01 |
| LP1 solved text (714 words) | 1.99 | 0.03 |
| **LP2 (2,896 words)** | **-1.44** (chi50 -1.25, chi200 -1.82) | **0.93** |
| LP2 quotations (Q, descriptive, power 0.22) | zN -0.20 | 0.58 |

- **LP2 is below every one of the 46 English chunks** (empirical P < 1/47 ~ 0.02 for a real English text, local reorder or not), and sits
  where a whole-text shuffle or an i.i.d. draw sits. The mystical texts nearest LP2 in genre (Kybalion, Blake, Gospel of Thomas, Liber AL) are among
  the most heterogeneous, so "uniform mystical prose" does not explain it. Cicada's own solved prose (LP1) shows the drift with a quarter of the words.
- The registered gate (P < 0.01 for heterogeneity) is not passed; the registered placement against English says LP2 lacks a property every English
  sample has. With power below 0.8 this is strong evidence, not proof.
- Quotations: no English word order inside them either (no power; descriptive).

**What it means (inference):** LP2's word lengths behave like independent draws at every scale: no order (T170), no drift (T192). A real text
reordered inside clauses or pages would keep the drift. Left standing: (a') the whole text's words shuffled together, (b) decoy breaks,
(c) no plaintext. Only (a') can be decrypted, and a whole-text shuffle points to a program with a random generator.

Files: PREREG_T192_is_there_a_text.md (Amendment 1), scripts/t192.py, t192_amend.py, t192_lp2.py, results/t192_*.json and logs.

## 6. T193 and T194 results (run on the user's go, 13:00-18:28 local)

| Test | What it searched | Controls | Real best | Random-key comparison maxima | Verdict |
|---|---|---|---|---|---|
| **T193** shuffle, then encrypt with one generator | T120 seed list (21,507 strings, 4,310 numbers) x 9 generators x every native shuffle (exact consumption per seed, +-60 units) x T120 key maps and coin models x 3 signs, LP2 from rune 0; 242M decodes | 9/9 exact seed, offset, sign, map (0.54-0.65) | **-0.330** (bar 0.00) | 10 searches: -0.327 to -0.277 | **NULL**, P ~1.0 (real below every surrogate) |
| **T194** two key draws per rune (c = a*p + b or a*(p + b)) | same seeds and generators; 8 variants; part A key from unit 0 reseeded at T120's 61 starts, part B after the T193 shuffle offsets; 932M decodes | 9/9 exact (0.56-0.71) | **-0.289** (bar 0.00) | 5 searches: -0.322 to -0.268 | **NULL**, P 0.5 |

Top candidates are gibberish selected from hundreds of millions of decodes (T193: py3 "Adherence that haue us lose", offset 4249; T194:
py3 "unreasonable thngs", offset 4286), at the level random ciphertext reaches.

**What is now closed:** a book-seeded standard generator that shuffled the whole word list and then drew the key (the program T192 points to),
and the per-rune affine cipher with two draws, both from the generator's start and after a shuffle. **Not closed:** seeds outside the list, a
shuffle by a generator separate from the key, plaintext under a letter substitution, and the "-b" sign forms of T194.

**Where this leaves the search (judgement):** T192 says the words carry no trace of a real text at any scale; T193 closes the one natural
program that would make a whole-text shuffle decryptable from book seeds. The remaining decryptable case is a seeded program whose seed is not
in the book list (a full 2^32 or larger space, i.e. the held long runs) or an unpublished key. The weight on "decoy breaks / no plaintext"
went up today. Honest odds that any route left decrypts LP2: low single-digit percent, probably below yesterday's estimate.

Files: PREREG_T193_shuffle_then_encrypt.md, PREREG_T194_two_draws_per_rune.md (Amendment 1), scripts/t193.py, t194.py, bsp193.c, bsp194.c
(engine copies with offset sweeps and the affine decoder), results/t193_*.json, t194_*.json, t193_run.log, t194_run.log.
