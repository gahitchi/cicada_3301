# Where to move now, and T190 (sacred streams behind a secret rune alphabet): NULL

Thread "Where should we move now?", 2026-10-02, 22:06-22:58 local. Pre-registration: PREREG_T190_keyed_alphabet_sacred_streams.md
(Amendment 1 written after the first real run, stated there). Scripts: scripts/t190.py, t190_run.py, t190_shuf.py. Results: results/.

## Why this test
Every key search so far decoded in Gematria Primus order. The cipher fingerprint allows exactly one extra layer after the collision check:
a fixed secret rune alphabet (Quagmire III/IV style). Over a random key it is invisible, but over a KNOWN stream it is not: all runes that
share a key value are one monoalphabetic substitution of English, so their pooled IoC is ~1.75 whatever the alphabet, the sign or any
in-word anagram. T131 only tried 15 keyword alphabets; the community's Quagmire work covers periodic and autokey keys only.

## What ran
20 streams (primes, p-1 = AN END's phi(p), phi(n), sigma(n), tau(n), p_(p_n), prime gaps, running sum of primes, composites, pi(n),
digits of pi/e/phi/sqrt2 in base 10, pi/e in base 29, solved book plaintext and ciphertext forward and reversed as cyclic running keys).
Mode A: locked key, continuous from LP2 rune 0, 40,000 offsets. Mode B: locked, restart at each of 8 sections, 4,000 offsets.
Mode C: redraw drift (the decoders' standard model), beam with an online Dirichlet score, continuous and per-section, offsets 0-15.
"Locked" = the M2b rules (skip the plaintext rune or insert a null) that were never modelled before.

## Controls: 6/6
Planted English, random secret alphabet, collision rule q 0.81: locked continuous (S2, S4) kappa 1.75-1.76 (null max 1.016),
anagram + substitution 1.75, locked single-section 1.82, redraw continuous z 170, redraw single-section z 16.

## Result: NULL
- Mode A: best real kappa 1.0146 (p_(p_n)); uniform-null max 1.0161; plants 1.75.
- Mode B: best real section kappa 1.271 (pi base 29); uniform-null max 1.299; plants 1.82.
- Mode C: first run gave z 10-23 for tau(n), prime gaps and book plaintext against a uniform-stream null. These are the three skewed
  streams, and their mode A sat BELOW null: an artefact of uneven group sizes. Against each stream's own shuffled copies (10 per stream)
  continuous z <= 2.4; best max-over-sections z 5.6 (gaps), 5.6 (tau), 5.3 (sigma) on a 10-replicate sd of a maximum, raw values inside
  the null range and nothing near a plant (16-170). Nothing passes.

## What it closes
These 20 streams under ANY fixed output alphabet (or any key-indexed family of 29 alphabets), Vigenere or Beaufort, with in-word anagram
or plaintext substitution, under the locked collision rules at every offset tested, and under redraw at LP2 rune 0 and section starts.
Not closed: other streams; redraw starts elsewhere; alphabets that change along the text.

## Where to move (judgement)
The cheap, in-book, mathematical key space is now closed under GP order and under a secret alphabet. What is left is not another stream:
1. The one object that would add information is a crib longer than ~12 runes. All guessed cribs failed. A passage found in a source text
   (T143, 10 texts null) remains the only route with real leverage; uploads of further texts Cicada drew on take minutes to scan.
2. Held fallbacks, only on request: glibc/MSVC at the headings (~3.5 h), T131 x 25,778 keys (~3 days), rest of T122 (~960 core-hours).
3. Honest odds unchanged: a few percent in total; the most likely truths are unpublished key material or a true pad.
