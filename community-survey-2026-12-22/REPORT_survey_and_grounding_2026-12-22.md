# What people are doing with Liber Primus, and the most grounded way to see it

22 Dec 2026. Written from scratch for the question "what have people been up to, and what is the most human, rooted, grounded, mathematical way to see LP, regardless of what we've done so far".

Marking used below: **MEASURED HERE** = recounted today on our transcription (atomic/, 12,956 LP2 runes, 2,896 words). **THEIRS** = someone else's number, not rechecked. **READING** = interpretation. Halves = img 17-44 / 45-72 (first and second half of the LP2 word list).

---

## 1. The state of the world in one paragraph

Nobody has decrypted any unsolved page. No signed Cicada message has appeared since April 2017. Since September the public effort has become large and industrial: at least 25 repositories pushed in the last week alone, most of them written with AI assistants, and together they report tens of billions of decodes with planted controls (Dukotah about 10^10 pre-registered decodes and 447 ledger rows; aadct 10.9 billion; lskarada 51.8 billion; pnotisdev about 2 x 10^10; zoran-kirsic 30 cycles; Hemiize 430+ scripts; RiskAverseTech 1.24 billion). All of it is negative. The shared verdict is Dukotah's word: LP2 is "OTP-class", meaning that from its letters alone it cannot be told apart from a one-time pad.

## 2. Who is doing what (last 4 weeks)

| Group | What they do | What is new | Worth our time? |
|---|---|---|---|
| Dukotah/cicada3301 (16 stars, the hub) | Ledger of every attack ruled out, an oracle for claimed solves, public challenges C3-C25 | Round 49 (11 Dec): no key reuse between sections; PHP mt_rand all 2^32 seeds; every library text as running key: 0 flags. Round 48: the 0.81 "redraw coin" is a fit, not a mechanism; a no-repeat picker over 35-37 symbols (29 printed, the rest silent) predicts 79-99 doublets vs 86 with no free parameter. Round 45: printed word breaks are not the plaintext's words in order (same as our T170/T403) | Yes, as a reference ledger. They agree with us everywhere we overlap |
| Hemiize/cicada3301 (17 Dec) | 430+ scripts with planted controls, graded leads | **Word-sum parity split** of the lag-5 echo, and **first-rune avoidance** between odd-sum words (section 4). Drops lag-6 law and DJU BEI as chance on recount | **Yes: the one new structural lead of December** |
| aadct/cicada3301-lp2-exclusions (20 Dec) | 19 stages, 10.9 billion trials | Independently confirms Hemiize's parity lead; the effect is locked to the standard 0-28 rune order; adds "first runes of words 2-5 apart attract" | Yes, the confirmation |
| zoran-kirsic-IR (16 Dec, Croatian ledger) | 30 cycles, Gumbel-calibrated scans | 560.13 at any offset, every page restart, compositions with Atbash/Beaufort, all 75 LP images as bytes: negative. Finds lag-3, lag-5, lag-6 signals do not co-occur in the same words | Their method notes are good; no lead |
| pnotisdev/cicada3301 | IoC screens, 10^10 decodes | Keyword-mixed outer alphabets, ciphertext feedback, word-level sign rules: negative. Notes that the lag-6 echo rate equals the avoided-collision rate | Reference only |
| Leo-Y-Zhang (21 Dec push) | Clean fingerprint and exclusion ledger | Says only a chain cipher (each rune = previous rune + nonzero step) reproduces the fingerprint | Already in our files |
| IlliaCode (18 Dec, Ukrainian) | Visual structure | p2 insect = five LP1 occurrences to within one pixel; p57 word-permutation prime-sum count | Small, layout side |
| cicadanotebook.com (anonymous) | 433 sessions | Last entry 14 Dec: lag-6 affine rule ranks 1st of 812 formulas; since then only tree-image source work (the LP tree photo dated 2005) | Quiet |
| 2retooz (21 Dec) | "Geometric decryption" via 27x27 and 17x7 grids | Claims page 3 opens "THE THING I ASK OF YOU IS TO BE FREE" | No. Same overfit family we closed (every 3-rune word arises thousands of ways from grid lines) |
| lskarada, y22t19053, many small repos | Exhaustion engines, GPU PRNG sweeps | 51.8 billion evaluations, 6 x 10^11 PRNG streams: 0 | No: brute force, the user's excluded lane |
| X (VonDoom, Dec) | Popular threads on DJU BEI | Nothing new | No |

**Pattern across the community.** Almost everyone is doing the same thing: guess a key source, decode, score English, publish a negative. The key-source space they have closed is now enormous, and the few who stepped back (Dukotah Round 45, Hemiize, us) all landed on the same conclusion: what is left to learn is in the *word-level seams* of the construction, not in the key.

## 3. Bedrock: what everybody who measured agrees on

These are the facts a fresh look should stand on. All MEASURED HERE before (earlier reports) and THEIRS in several independent repos.

1. **Alphabet and arithmetic.** 29 runes, Gematria Primus order 0-28, values are the first 29 primes. Every solved LP1 section works in arithmetic mod 29.
2. **LP1 teaches the toolbox, in order.** Atbash, Atbash+3, plain text, Vigenère with a key word printed elsewhere in the book (DIVINITY, FIRFUMFERENFE) with plaintext F left bare and skipping the key, and finally a key made from mathematics (phi of the primes, AN END). Every key is in the book. Nothing needed a computer beyond a pencil and a prime table.
3. **LP2's letters are flat.** 12,956 runes, frequencies flat, no period, no repeated key between sections, no Kasiski signal. Additive mod-29 with a key that behaves like random.
4. **One loud anomaly: doubled runes are suppressed.** 86 adjacent equal pairs where about 447 are expected. The suppression is the same inside words, across word breaks, lines and clauses, so it runs on the continuous rune stream. When a doublet would happen the key is changed, not the output nudged (the +1 step is not piled up: 459 vs 459).
5. **The printed word breaks are an English-like set of lengths, but not in English order.** LP2's words are real-length English words whose order was changed before encryption (our T170/T403, Dukotah R45 independently).
6. **Quiet word-level residues**, each found by searching: lag-5 in-word echo 104 of 2,105 pairs; lag-6 affine rule c' = (24 - 2c) mod 29 in-word; the doublet-gap order (Dukotah T7, +0.38); the 12-word step in s1-s6 (ours, unique to us).

## 4. The new lead, rechecked here: the word's rune sum sorts words into two kinds

Claim (Hemiize, confirmed by aadct): add the rune indices of a word (F = 0 ... EA = 28). Words with an even total carry the lag-5 echo; words with an odd total do not. Separately, odd-total words of the same length close together almost never start with the same rune.

**MEASURED HERE** (script `scripts/parity_check.py`):

| Measure | Even-sum words | Odd-sum words |
|---|---|---|
| In-word lag-5 equal pairs, whole LP2 | **73 of 1,054** | **31 of 1,051** |
| Half A (img 17-44) | 38 of 533 | 18 of 534 |
| Half B (img 45-72) | 35 of 521 | 13 of 517 |
| Section by section (7 to 15, without AN END) | more in even in 7 of 8 sections, tie in s12 (4/81 vs 4/87) | |

- Shuffling the parity labels among words of the same length: 0 of 5,000 shuffles give a gap this large.
- **Relabel the alphabet at random** (same runes, a random 0-28 numbering) and recount: 0 of 2,000 relabellings reach it. So the effect belongs to the *standard* Gematria order, not to the runes as shapes. That is the striking part: integer parity is not a natural property of mod-29 arithmetic, so a mod-29 cipher on its own should not care about it.
- Other partitions for comparison (the family it was found in): sum mod 3 and mod 5 classes give smaller splits; prime-value sum parity (56/1,122 vs 48/983), word-length parity (59/1,137 vs 45/968) and first-rune parity give nothing comparable. So among the obvious "two kinds of word" cuts, index-sum parity is the one that bites.

**First-rune avoidance, MEASURED HERE.** Odd-sum words of equal length up to 5 words apart: **2 of 529 pairs** start with the same rune, against about 18 if first runes were independent. Half A 1 of 284, half B 1 of 245. Even-sum words: 24 of 543 (ordinary). Odd-sum words 6-10 apart: 20 of 538 (ordinary again). Last runes of the same odd pairs: 18 of 529 (ordinary). So it is the *first* rune, of *odd* words, *within five words*.

**Status.** Real in our data, on both halves, in 7 of 8 sections, and tied to the standard alphabet order. But it was found by searching through many word cuts, so it is a strong residue, not yet a mechanism. Nobody has a construction that produces it.

**READING.** Two different things seem to happen to two kinds of word, and the kind is visible from the ciphertext through an integer property of the standard numbering. A person writing an encrypter word by word, with integers 0-28 in a table, could leave exactly this kind of seam: for example a per-word mode switch whose choice is checked or recorded by a parity rule, or a per-word step that only some words reuse within five places. The "within five words" window of the avoidance and the "five places" of the echo are the same number. That is the one place the two residues touch.

## 5. The grounded way to see LP

Set everything else aside and ask what kind of people made this, with what tools, and what they were trying to do.

**5.1 Who and with what.** A small group in 2013-2014, fluent in classical and modern cryptography, using ordinary computers and their own scripts (the 2013 disc and the 2012-2014 puzzles show Python, GPG, OutGuess, a custom TinyCore). They set the runes in an image editor, page by page. Nothing they did elsewhere needed exotic mathematics; everything was classic ideas, executed carefully.

**5.2 What the book itself says the method is.** LP1 is a lesson plan. It goes from the simplest substitution to a key generated by a number-theory function, and at every step it prints the key in the book. It says the primes are sacred and tells you about the totient function. LP2 is set in the same alphabet and type, so the grounded default is: **LP2 uses the last lesson's kind of tool (mod-29 addition with a key made by a procedure), plus extra steps that the earlier lessons did not show.**

**5.3 What those extra steps are, from evidence alone.** Three seams are visible, and each is something a person does on purpose:
1. **A no-repeat rule on the output** (86 doublets). A designer looking at their own ciphertext and refusing to let a rune repeat, with about one escape in five. The simplest human versions: the key is drawn from more than 29 symbols and some are silent; or a redraw that is not always applied; or a hidden layer. These all print the same runes, so the doublet count alone cannot choose between them.
2. **The word order was changed before encryption.** The spaces and word lengths survive; the order does not. A person shuffling words (or blocks of words) of an English text before enciphering.
3. **Words are encrypted in two different ways** (section 4) and the kind of word shows through the standard numbering. This is the newest seam and the most *human* one, because it looks like a bookkeeping rule rather than mathematics.

**5.4 The mathematical frame that fits all three.** Treat LP2 as the output of a short pipeline, each step a small, deliberate program:

    English text  ->  word reorder  ->  per word: choose mode (A or B)
                  ->  mod-29 addition of a key stream (procedure unknown)
                  ->  no-repeat filter on the output stream

The letters of the key are probably out of reach (that is what "OTP-class" means, and 10^10-plus decodes agree). The *shape* of the pipeline is not out of reach: every step leaves a countable trace, and those traces are exactly the residues in section 3 and 4. This is the same view the user set in December ("reconstruct the creators' construction process, not manufacture relationships from the finished product"); the community has now arrived at it independently.

**5.5 What this view says to do next (smallest first).**
1. **Model the two kinds of word.** Build a toy encrypter on LP1's own plaintext with a per-word mode and ask which simple rule makes the mode show up as index-sum parity *and* makes odd words avoid sharing a first rune within five words. If no simple rule does, the parity cut is likely an echo of something else (search artefact). One test, cheap.
2. **Join the residues.** Check whether the even/odd kind lines up with our 12-word step and the lag-6 affine pairs. If the three residues share the same words, they are one mechanism.
3. **Leave key hunting to others.** The community has spent more compute on key sources than everything else combined; a fresh key guess has a very low chance and the user excluded it anyway.

## 6. What is noise and can be ignored

- Every "decryption" posted this month (2retooz page 3, xyzsolving333 five pages, Telegram/X claims). Grid-route and phase-fit methods can spell any short sentence.
- Exhaustion records (51.8 billion, 6 x 10^11): they close generator lanes that were already closed.
- DJU BEI and the lag-6 "law" as decryption leads: the six-rune repeat is the only one in LP2 and two people now judge it chance on recount; lag-6 cannot be one step applied six times (Dukotah #51).

## Sources

- https://github.com/Dukotah/cicada3301 (README, issues #46-#70)
- https://github.com/Hemiize/cicada3301
- https://github.com/aadct/cicada3301-lp2-exclusions
- https://github.com/zoran-kirsic-IR/liber-primus-lp2-research
- https://github.com/pnotisdev/cicada3301 (STATUS.md)
- https://github.com/Leo-Y-Zhang/LiberPrimusAnalysis
- https://github.com/IlliaCode/LiberPrimus-Research
- https://github.com/2retooz270703/Liber-Primus-LP2-Pages-3-7-Geometric-Decryption
- https://github.com/lskarada/code-breaking
- https://cicadanotebook.com
- Our earlier sweeps: web-sweep/UPDATE_world_findings_2026-12-15.md and earlier.
