# How a 2012-2016 cryptographer would build the unsolved Liber Primus cipher

Thread "How would an expert design the cipher", 2026-09-30. Sections marked **(interpretation)** are design reasoning, not measurements.
Everything marked **(checked)** was measured on the rune stream or cites a report in this project.

## 1. The designer's brief (interpretation)

Someone in 2013 writing the second half of Liber Primus had these constraints and tools:

- **Alphabet:** 29 runes (Gematria Primus). Standard ciphers work on bytes, so any modern primitive needs a reduction to 0-28.
- **Keep the look of the book:** word breaks, clause marks and page layout stay visible, as in the solved pages. So the cipher runs on runes only.
- **Solvable by the worthy:** every earlier Cicada key came from Cicada's own material (checked, cicada-puzzles/). The designer wants a key the
  right reader can find, and nothing a brute-forcer can guess.
- **Survive the attacks that broke part one:** part one fell to frequency analysis, Vigenère periods, and subtracting a known number stream
  (primes, totients). The new cipher must defeat all three.
- **Toolbox of the era:** Python 2.7/3, OpenSSL, GPG, hashlib (MD5, SHA-1, SHA-2), RC4 (still everywhere until 2015), AES, HMAC, Tor. Cicada used
  SHA-512 in the book itself (the AN END "page that hashes to" line), XOR pads from its own files in 2012, and PGP signatures on every message.

## 2. What such a designer would reach for, and what the data allow

| Option | Typical 2013 build | Fits the fingerprint? |
|---|---|---|
| Classical composites | Vigenère + transposition, autokey, running key, rotor machine, Chaocipher, Solitaire deck | **No (checked).** Periods ≤ 97, autokeys, running keys, 1-2 rotor machines, Chaocipher, Solitaire and two-layer mixes of the solved methods are all excluded (T91, research map A-J). Any transposition across words is excluded by the word lengths (T110). |
| Known number stream with a twist | Primes / totients as in part one, plus a rule | **Excluded as tested (checked).** Prime and totient streams with the exact skip rule, with and without DIVINITY/FIRFUMFERENFE, and their mod 1033/3301 forms: null (T92, T112). |
| Seeded standard PRNG | `random.seed(phrase)`, PHP mt_rand, Java Random, glibc | **Fits.** Book and message seeds null for 10 generators with the skip rule (T120); small seeds and page-0 2^32 partly covered. |
| Keyed cryptographic stream | SHA-256/512 counter or chain, HMAC, RC4, AES-CTR, `openssl enc` | **Fits.** Tested today with the skip rule (T130, section 5). |
| True one-time pad | /dev/urandom, dice, a published random file | **Fits,** and is unbreakable unless the pad is published. Every published pad tried so far is null (research map E). |

The fingerprint says the key looks random at every lag and every rune value (checked, T91). So whatever the designer built, its key source
behaves like a cryptographic stream or a real pad. The only non-random part of the whole cipher is one rule.

## 3. The new element: a rule that watches its own output

**(checked)** When the next ciphertext rune would equal the previous one, the key value is thrown away about 80% of the time and a new one is used.
The remaining 1-in-5 doublets look like a true coin flip: not tied to rune value, key, plaintext, position or block grid (T93-T95).
**New today (checked):** the rule runs on the continuous rune stream and ignores separators. Doublets are suppressed equally inside words
(63 of 10,060 adjacent pairs, 0.18x the random rate) and across word breaks (23 of 2,895, 0.23x), across line breaks (0.20x) and clause marks
(0.17x). So "the check compared against a word separator and missed doublets at word breaks" is ruled out, even though word breaks make up
about 1 in 5 adjacent pairs and would have given exactly the observed rate.

Why would an expert add such a rule? Four readings, all **(interpretation)**:

1. **A trap for stream subtraction, like part one's literal F.** Part one's totient page had an exception (an unenciphered F) that broke anyone
   decrypting in lockstep. A skip rule does the same thing, harder: someone who subtracts the right key stream in lockstep gets about 36 correct
   runes, then the stream slips by one at the first suppressed doublet and everything after is noise. That is exactly what the older sweeps did
   (T17-T33, T22, T28), so they could have missed the right key. If the designer wanted the puzzle to stay fair, the coin would come from the same
   seeded source as the key, so the rightful key holder can replay it. This is the most coherent design and is what T120 and T130 test.
2. **Cosmetic.** Doubled runes gave away structure in part one. This reading predicts 100% suppression; the 80% needs an extra reason.
3. **Two layers.** A doublet-free first layer followed by a second key that stays constant for about 4 of every 5 steps (for example a key that
   advances only on certain runes, like part one's F rule) gives the same statistics as the coin. It cannot be told apart without a key.
4. **Hand work with misses.** A person rerolling doublets and missing 1 in 5. The key is too clean (flat at every lag over 12,956 runes) for
   hand-made randomness; the per-page under-dispersion residue R4 is the only hint in that direction.

**What the 80% rules out (checked arithmetic):** one redraw from a flat key leaves ~3% doublets (1/29), not 19%; redrawing from a small key set
still gives 1/29 overall when the key is flat. So the escape rate was chosen or produced by a separate condition. The designer built a
conditional exception on purpose.

In one sentence **(interpretation)**: the unsolved pages look like a Z29 stream cipher, keyed by something the designer considered findable,
with a conditional collision-skip rule that punishes anyone decrypting in lockstep.

## 4. A byte-level fingerprint check (checked, low power)

The most common 2013 shortcut, `byte % 29`, makes key values 0-23 slightly more common than 24-28 (9/256 vs 8/256). On the 3,139 short-word crib
runes the key-value classes show no dip at 24-28 under any sign (rank 16/29 and 23/29 of 29 rotations; z +0.1 / +1.0). The cribs carry too little
information per rune for this to exclude `byte % 29`; it is logged, not closed.

## 5. T130: 2010s crypto streams with the skip rule, keyed from the book

See PREREG_T130_crypto_streams_skip_rule.md and REPORT_T130_crypto_streams_skip_rule_2026-09-30.md. **Result: NULL (checked).**
25,778 book and signed-message keys plus raw-byte keys (the AN END digest, the PGP fingerprint, key numbers as binary integers) through 11 streams
(MD5/SHA chains, SHA and HMAC counters, RC4, AES-CTR, `openssl enc`), 6 byte/word reductions, 3 coin models, 3 signs and 61 starts. Best -0.270 against
a pass bar of 0.00; random texts give -0.34. Planted controls 12/12, including anagrammed and letter-substituted plaintext.

## 6. Where that leaves the designer's key (interpretation)

With T92/T112 (public number streams), T120 (10 standard generators) and T130 (11 crypto streams) all null under the exact rule, the "right key
through a standard primitive, reseeded at a page or section" design is closed for every key we can read in the book or the signed messages.
What an expert could still have done, in rough order of plausibility:
1. Key material not printed in the book. The obvious candidate is the AN END preimage page ("a page that hashes to ..."). A designer who prints a
   SHA-512 digest is advertising exactly this kind of key. If so, the text alone cannot be broken.
2. A key derived through a step we did not model: salt or iterations (PBKDF2, bcrypt, scrypt), a custom counter format, or a key that is a
   transformation of a book item (a page rendered to bytes, a rune string in some encoding).
3. The two-layer design from section 3: a collision-free first layer and a slow second key. It is statistically identical to the coin and needs a
   key hypothesis to test.
