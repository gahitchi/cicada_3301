# Own-assumption block, 4 Oct 2026 (13:22-17:00 local)

Lab thread "Architecting the research lab". Every test has a registry record (registry/records/T2xx.json), a
research-map change-log line, and its scripts and results in tests/T2xx/. Nothing passed the gate.

## What was tested

| Test | Assumption (own unless noted) | Result |
|---|---|---|
| T223 | Each picture stage restarts one shared key at its red drop cap | NULL (power 1.0) |
| T224 | Same, with a shift set by the stage (index, drop-cap value, prime) | NULL |
| T225 | One half of LP2 is the running key of the other (any offset, fwd/rev) | NULL, controls 4/4 |
| T226 | Cicada's random-looking published bytes are the pad: PGP signature and key packets, onion RSA hex, LP hash block, OutGuess 03/04/06, Cicada OS "wisdom" | NULL, family P 0.94, controls 4/4 |
| T227 | The R8 repeated 5-grams mark two reads of one key stretch | NULL (best P 0.07 over 3 windows) |
| T228 | A balanced key (shuffled 29-card deck, or never-repeat key) explains T222's in-word flatness | NULL: deck and no-repeat keys give the same value as a random key |
| T229 | LP2 is "too even" in pair differences (key-free diagnosis) | NULL: in-word z -0.9, lags 2-40 z -0.2. The T222 residue is a 1-in-200 tail of a post hoc direction; the lag-11 bump is diffuse and has no English shape |
| T230 | The key is a two-tap additive recurrence mod 29 (lagged Fibonacci, taps up to 40) | No power: plants 0/3. Every redraw breaks the three-term relation |
| T231 | LP2 keeps LP1's habit of writing plaintext F in clear | NULL: 458 F vs 447 expected; the habit would add about 261 |
| T232 | The redraw (escape) rate changes from stage to stage or page to page | NULL: one constant rate (chi2 7.4 on 12 df; 58.9 on 54) |
| T234 | Re-run of T220 on the byte-exact LP page JPEGs, plus each page image's raw bytes as that page's pad | NULL (18.8 vs bar 30; family P 0.45, controls 4/4) |
| T235 | The 19 questions from 2013 (coordinator hand-off) as a hashed key at every page/section start, and as a running key | NULL (20.5 vs bar 30; running key P 0.03 over 2 directions, gibberish) |
| T233 | Official files the project did not hold before (2012 MIDI and phone audio, 2013 twitter.bin, 2014 onion 01.bin, stage-11 56.bin and sexagesimal.bin, OutGuess 48/8, pristine MP3 heads) as the pad | NULL: two unigram outliers, both gibberish (below) |

## The two outliers in T233, and why they are retired

- **sexagesimal.bin** (2014 stage 11, 256 bytes), reduction rej232, read backwards, against LP2 runes 2992-3055: score 25.3.
  This is about 4.5 sd above 100 shuffles and 200 synthetic ciphertexts, which gives P ~0.001 for this cell and ~0.1 across the 96 cells.
  The skip-aware decode is 64 runes of letter-frequency salad with no words: HLNECYEBEUNESU(TH)TSNDTAEFFRSSALOM...
- **Onion 2 01.bin** (2014, 175 KB), low5, read backwards: it beats its shuffles only because the file is highly repetitive.
  The match sits on a period-4 stretch of the key (24 0 9 12 ...), and periodic keys are already excluded. The decode is also gibberish.

## Byte-exact re-checks (after the shared-folder C2PA finding)

- **T201 stands.** The store rewrote only the first 206 bytes of 761.mp3 and the first 54 bytes of Interconnectedness.
  Every later byte is present unchanged, so the any-offset sweep covered them. T233 re-tested the pristine first 2,048 bytes.
- **T220 image-hash sources were invalid.** They hashed altered JPEGs. T234 redid that part on the originals: still NULL.
- **T226 was not affected.** It used no media files.
- **Cicada OS 560.17, _560.00, 3301.img and vmlinuz were not re-run.** They are data files, so the store does not alter them, and research-map E1 already swept them at every offset.

## Where this leaves the search

- **Key-free inference is used up.** T210 and T230 show why: any structure longer than ~36 runes is erased by the redraw drift,
  so key reuse, per-stage shifts and recurrence keys cannot be seen without a crib or a candidate key.
  What key-free work could establish is in: one constant redraw rate, reading order across breaks, no plain-F habit, no wider no-repeat rule.
- **Every key source we can name and hold has now been tested by decryption.** That covers Cicada's own published bytes (all years,
  byte-exact), the book itself (both halves, solved LP1, headings, images), the hint texts and questions, math streams, and Python's generator.
- **Belief left (registry, `lab.py odds`):**
  - Our priors: true pad 37%, unpublished material 29%, an unmodelled derivation 15%, other generators 10%; 14% still reachable by our instruments.
  - Your priors: unmodelled derivation 42%, math sequences under an arbitrary map 16%, crypto streams 13%, other generators 12%; 43% reachable.

## What could still move it

1. **New material.** Anything you name or attach goes through the hash-of-X checker (T220/T235) or the pad runner (T226/T233) in minutes.
2. **Held generator runs:** PHP mt_rand and glibc random() at page 0 with the same-generator coin. About 2-3 h each, about 0.2% each.
   These are the largest reachable slice under both priors, but they are brute force.
3. **Crib-based attacks.** These are the only way to reach recurrence keys and per-stage shifts, but there is no trusted crib for LP2.
