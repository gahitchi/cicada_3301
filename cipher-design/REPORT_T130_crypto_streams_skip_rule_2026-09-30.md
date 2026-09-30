# T130 2010s keyed crypto streams with the skip rule, keyed from the book: NULL (2026-09-30)

Pre-registration: PREREG_T130_crypto_streams_skip_rule.md. Scripts: scripts/cdz.py, scripts/cdz.c (libcdz.so). Results: results/.

## Result
No key in the list decodes the unsolved pages under any of the 11 streams, 6 key maps, 3 coin models, 3 signs and 61 starts.
- Real: 25,778 distinct keys (T120 list, strings + numbers as decimal strings), ~2.8 billion stage-1 decodes, 4.37M stage-1 survivors.
  Best 300-rune score -0.270 ("on others"), best IoC 1.349. Pass bars 0.00 and IoC 1.40: nothing passed, 0 hits.
- Random-ciphertext nulls (3 x 2,000 random keys): best -0.345 / -0.343 / -0.335, IoC 1.339 / 1.287 / 1.291. The real maximum over 13x more keys
  sits where chance puts it.
- Controls 12/12 (plain, in-word anagram, letter substitution, substitution + anagram), each top with the exact stream, program, start and sign;
  plain/anagram 0.42-0.73, substituted texts found by the order-free IoC path (1.64-1.92). results/controls.json.
- Amendment 1 (T130b, raw-byte keys, added before looking at T130 results): the AN END SHA-512 digest (and reversed), the 3301 PGP fingerprint,
  64- and 32-bit key ids, and 29/761/1033/1729/3301/1595277641/845145127 as 2/4/8-byte big- and little-endian integers, with the 11 streams plus
  "key bytes first, then SHA-512/SHA-256/MD5 chain": best -0.434, IoC <= 1.311, 0 hits. Control (plant under the digest, self-then-SHA-512 chain)
  recovered at 0.573. results/t130b_rawkeys.json.

## What this closes
Research-map D1/D3 decoded these streams in lockstep, which loses a correct key at the first suppressed collision (~36 runes on average). T130
re-runs that lane with the exact skip rule, with the coin either outside the stream or drawn from it, and with order-free detection.
Closed: the listed book/message strings and numbers, and the raw-byte keys above, through these 11 standard 2010s streams.
Not closed: KDFs with salt or iterations (PBKDF2, bcrypt, scrypt), other counter formats (binary counters, key:i), streams that restart
somewhere other than the 61 starts, keys outside the list (e.g. the AN END preimage page), a two-layer design (collision-free layer plus a
slow second key), and non-English plaintext.
