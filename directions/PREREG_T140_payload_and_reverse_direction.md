# PREREG T140: two short checks for the directions review (2026-09-30, written before any real run)

Thread "Where to move next" (in-depth directions review). Both checks reuse existing, validated engines with no change to their scoring:
T120 `book-seeded-prng/scripts/bsplib.py` + `libbsp.so` (10 standard generators as literal cipher programs, coin models 0-3) and
T130 `cipher-design/scripts/cdz.py` + `libcdz.so` (11 crypto streams, 6 byte/word maps, 3 coin models). 3 signs everywhere.

## Why these two

- **A. The pages 49-51 payload (256 random bytes) as key.** Dukotah closed most of it (B-05: payload as a PRF seed through SHA/HMAC-DRBG/AES-CTR/RC4/ChaCha
  with a skip-aware beam; Campaign IX: runic additive key; Campaign XX: as ciphertext under 73 keys; E-01 RSA; E-02 meta-parameters; A-04 resolved the
  contested bytes). Never run anywhere: the payload as the **seed of a standard generator** (Python 3/2 `random.seed(int or bytes)`, Ruby, PHP, Java,
  Perl, glibc, MSVC), the **coin-in-stream** models (coin = one stream unit per collision, or at every loop test), the order-free IoC stage, and the
  **reverse reading direction**. T120/T130/T131 never included the payload (checked: not in `book-seeded-prng/results/seeds.json`).
- **B. Reverse reading direction.** Every skip-aware engine (T92, T120, T130, T131) decoded in reading order only. The doublet suppression is symmetric,
  so the text cannot say which way it was enciphered. Old rigid decoders tried a reversed book (T23, H1), but a rigid decoder loses alignment at the
  first skipped key value (~36 runes in). Cicada reversed files in the 2014 trail (onion 2's third JPEG, onion 3's image; `research-map/LP_release_2014.md`).
  Here: T120 (all 25,817 seeds, all programs) and T130 (all 25,778 keys) rerun on the reversed rune stream. T131 and T92 reversed are left for later.

## Reverse model

Encryption ran from the end: the first key value enciphers the last rune of a unit and the collision check compares with the rune to its right.
Equivalent to decoding `REAL[::-1]` forward. Starts: every unit end in reading order (page, segment and red-heading starts s map to reversed index N-s,
plus the end of LP2 at reversed index 0), same filter as T120 (< N-100). The short-word oracle is re-indexed (row j uses original row N-1-j).
The unigram and IoC stages are order-free, so reversed plaintext needs no new scorer.

## Keys and seeds for A

Payload variants: resolved (Dukotah round19 C1, equals our own parse of the page images), canon_256 (3 bytes differ), decimal-prefix variant (9 bytes differ),
resolved reversed. Forms:
- Raw bytes for the T130 streams plus three "key bytes first, then hash chain" streams (as in T130b); also the four 64-byte quarters and two 128-byte halves.
- ASCII strings: hex (lower, upper), the printed base-60 tokens (digit + symbol, e.g. `3I`) joined with nothing, with spaces, and row by row (8 per row).
- Generator seeds: the 256 bytes as an integer (big and little endian) for every family (families with a 32-bit seed take the low word, Java 48 bits);
  Python 3 `random.seed(bytes)` form (bytes + SHA-512 of bytes); the ASCII strings above as Python 3 and Python 2 string seeds.

## Gates (same as T120 / T130, fixed before the run)

- T120 engine: a candidate passes if its 300-rune score > 0.00 (T120 real best was -0.34; random-text nulls -0.34).
- T130 engine: score > 0.00, or IoC >= 1.40 followed by reading the decode (T130 real best -0.270; nulls -0.335..-0.345).
- Any pass is decoded in full and read before anything is claimed.

## Controls (must pass before the real results count)

1. T130 engine, forward, payload key, random stream/program/sign/start, plain letter-level text.
2. T130 engine, reversed, payload key, anagrammed text.
3. T120 engine, reversed, Python 3 seeded with the payload integer.
4. T120 engine, reversed, a seed from the T120 list, random family and program.
5. T130 engine, reversed, a key from the T130 list, substituted text.
Pass = the top candidate recovers the planted stream, program, start and sign (sign may flip under substitution, as in T130).

## Cost

Measured: T120 all seeds ~81 s on 4 cores; T130 ~0.2 s per key per core (~25 min on 4 cores for all keys). Total well under an hour.
