# T220: the book chains itself; each page or section keyed by a hash of what comes right before it (own assumption)

Written 2026-10-04 ~13:20 local, before the LP2 run. Thread "Architecting the research lab"; user: "go on" (12:57).

**Assumption (ours).** The key is inside the book but never printed as a key. Page n (or drop-cap section n) is encrypted with a key stream from a hash of the thing just before it: the previous page image file (the JPEG as distributed), the previous page's or section's ciphertext as text (runes, runes with word dots, Latin, Latin with spaces, raw rune values), or everything printed before it. Each step can be checked only by someone holding the previous page, which fits "all connected, beginning and end". It also gives a uniform key with the skip coin drawn from the same stream.
**Range.** 68 units (55 page starts, 13 drop caps) x sources x MD5/SHA-1/SHA-256/SHA-512 x chain/counter x {hex digits: 2/3 per key, with/without rejection, hex coin; bytes: mod 29, reject >= 232, low 5 bits, high 5 bits, byte coin} x 3 signs; key used as is, decoded from the unit's first rune.
**Instrument / bar.** T205 swd kernel on 80 runes, lane b = 0; fixed bar 30 (random-stream maximum 18.7 of 3,000 in T208; plants 32-47 here). Scores >= 25 logged.
**Controls.** 6 plants with the literal program (random unit, source, hash, mode, rule, sign): 6/6, each found with the right source, hash and mode.
**Cost.** Under a minute. **Odds (before the run):** about 0.2%.
**Not covered.** Other text formats (line breaks, punctuation, other transliterations); keys from the page image pixels rather than the file; the solved pages' own images as sources for LP1-to-LP2 hand-over beyond "all before".
