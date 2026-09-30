# PREREG T130: 2010s keyed crypto streams with the LP2 skip rule, keyed from the book (2026-09-30, written before the real run)

Thread "How would an expert design the cipher". Question: would a 2012-2016 expert building a mod-29 rune cipher with a keyed cryptographic
stream (hash chain, hash or HMAC counter, RC4, AES-CTR, `openssl enc`) and the observed skip rule have been caught by the earlier lanes?
Gap: research-map D1 (T22) and D3 (T28) swept these streams keyed by book phrases, but decoded with consecutive key draws. Under the skip rule
every suppressed collision uses up an extra draw (and, if the coin comes from the stream, one more), so a correct key drifts after the first
collision (about every 36 runes). T120 fixed this for 10 PRNGs only.

- Keys: the T120 pre-registered list (book-seeded-prng/results/seeds.json, sha256 34aa8984...646a): 21,507 strings + 4,310 numbers as decimal
  strings, UTF-8.
- Streams (11): MD5/SHA-1/SHA-256/SHA-512 chains (h1 = H(key), h(n+1) = H(h(n))); SHA-256/SHA-512 counters H(key || decimal i), i from 0;
  HMAC-SHA256(key, decimal i); RC4(key) drop 0 and drop 768; AES-256-CTR with key SHA-256(key), counter block 0; `openssl enc -aes-256-cbc -nosalt
  -md md5 -k key` on zeros (checked against the OpenSSL 3 CLI; RC4 against the "Key"/"Plaintext" test vector).
- Key maps (6): byte % 29; byte < 232 then % 29 (rejection); byte & 31, reject > 28; byte*29 >> 8; 32-bit big-endian word % 29; little-endian % 29.
- Coin models (3): coin outside the stream; one stream unit consumed on each collision; one unit at every loop test. Threshold-free decoding.
- Signs c = p+k, p-k, k-p. Stream restarted at each of the 61 T120 starts (page, segment, red heading), 300-rune windows.
- Engine: scripts/libcdz.so = copy of T120 bsp.c (decode, decode_ioc) plus byte maps and sweep_stream. Stage 1: 40-rune uni+oracle >= -0.15 or
  IoC pairs >= 33 at 40 and >= 230 at 100 runes (T122 v3 gates). Stage 2: 300 runes.
- Pass: 300-rune score > 0.00 (T120 bar) or IoC >= 1.40 (T122 bar), then read by eye and the T112 detectors.
- Controls: 12 planted 300-rune stretches (plain, in-word anagram, letter substitution, substitution + anagram; 3 each), random key from the list,
  stream, program, sign and start, run through the full per-key search; must come out top with the exact stream, program, start and sign
  (sign 0/2 interchangeable under substitution). All must pass before the real run.
- P value: absolute bars as in T120/T122; the real best is also compared with 3 random-ciphertext runs on 2,000 random keys each.
- Cost: ~0.2 s per key on one core, ~20 min on 4 cores.
