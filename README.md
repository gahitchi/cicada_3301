# cicada_3301: structural research on the unsolved Liber Primus

A working archive of a research project on **Liber Primus** (LP), the runic book released by Cicada 3301 in 2014. Part of the book (LP1) was solved by the community; the rest, here called **LP2** (page images 17-72, about 12,956 runes), is still unsolved.

The project did not try to guess keys. It looked for **structure first**: what in LP2 is non-random, how the book was produced, and which design choices left traces. Every claim was checked against LP2's own shuffles, planted controls, synthetic nulls, and a repeat on both halves of LP2 (img 17-44 and img 45-72).

Everything here was produced between September and December 2026 by Claude (Anthropic) working in a multi-thread research project with the repository owner, plus copies of public third-party material the work used. Nothing here decrypts LP2.

## Where to start

| File | What |
|---|---|
| [INDEX_tests.md](INDEX_tests.md) | Every test in date order (about 440 rows), with result and link to its report |
| [research-map/](research-map/) | Map of closed research lanes (as of 28 Sep), residue ledger |
| [lab-architecture/](lab-architecture/) | The test bench, the registry (one JSON record per test) and tests T200-T404 |
| [lab-architecture/ROOT_CAUSES_2026-11-10.md](lab-architecture/ROOT_CAUSES_2026-11-10.md) | "Creator decision archaeology": the reasoning behind each design choice |
| [atomic/](atomic/) | The base dataset: every rune, mark, word, line and page of LP located in the images |
| [cicada-official/](cicada-official/) | Official Cicada files 2012-2017 with manifest, PGP checks and byte-exact archives |
| [page-by-page-reading/](page-by-page-reading/) | Every page read as a reader and as a book analyst, plus a third pass as a historian of books (30 Dec) |
| [OMITTED.md](OMITTED.md) | What was left out of this repository and where to get it |

Two summary pages live on claude.ai (they are private to the owner and may not open for others): the overview "LP2 from above" (a copy is [lab-architecture/LP2_from_above.html](lab-architecture/LP2_from_above.html)) and the LP2 decision ledger.

## What is known about LP2

- **Cipher.** A random-looking shift mod 29 in reading order, plus a doublet-skip rule (the key avoids producing a doubled rune). No restarts. 12,956 runes, 2,896 words, 168 clauses, 604 lines. See [cipher-fingerprint/](cipher-fingerprint/) (T91, 109 cipher families against 44 features).
- **Frame.** 9 red section openings (rune counts 729, 1145, 1729, 1903, 1021, 1433, 1680, 3008, 308) plus AN END (s10) and PARABLE (s11). Plain sections 1, 5, 6, 9, 11; marked 2, 3, 4, 7, 8, 10. Only s5 (1,021) and s6 (1,433) have prime rune counts. The middle rune (6,478) sits on img 43.
- **Words.** Real English words whose order was changed before encryption: there is no sentence structure in s1-s6 or s7-s9. Whether the reorder is book-wide random or local is undecided (see step 12).
- **Step 12.** A single word-length peak at 12 words apart. It is present in LP1's solved plaintext, in LP2 sections 2, 3, 4 and 6 (0 of 500 shuffles reach it), and absent in Cicada's 10 signed plain messages, in hermetic texts (T383) and in weave orders (T388). The reorders that keep it are a fixed order inside blocks of 2, 3, 4, 6 or 12 words. No observation found so far tells a fixed 12-block order from a random scramble.
- **Layout.** 14 layout rules, with exceptions only in odd sections (img 17, 31, 40, 43, 56, 71). Drawings use only copy, left-right mirror, top-bottom flip, half turn and resize (16 links); no drawing link joins s1-5 with s7-9. s5 holds LP2's only top-bottom flips. Grey ink only on the last pages of s3-s6 and s9. See [lab-architecture/LAYOUT_RULES_2026-10-19.md](lab-architecture/LAYOUT_RULES_2026-10-19.md) and [lab-architecture/OPERATIONS_catalogue_2026-10-15.md](lab-architecture/OPERATIONS_catalogue_2026-10-15.md).
- **Separators.** Word dot; 3-dot comma (5 in LP2: img 22, 28, 37, 55, 63); 4-dot sentence mark; ornaments of 13, 10 and 23 dots built from three stamps (a=5, b=4, c=3).
- **Number block on img 32.** About 17 px of real extra space before row 4, the only number block in either book that does this; the base-60 page split is forced by space.
- **Cuneiform on img 50-56.** Two base-60 numbers: 17,13 = 1033 above and 55,1 = 3301 below (a reading already public elsewhere). They come right before the base-60 block of img 66-68.
- **Section titles** (T391-T392): word 2 is longer than word 1 by about 4 runes on average, on both halves, with the measure fixed before the run. Titles likely kept their word order.
- **Echoes.** An in-word lag-5 echo tied to word boundaries (104 vs a median of 78) and a lag-6 shortfall (32 vs 42) that is still unexplained.
- **Cicada OS disc (2013).** TinyCore 4.7.2; prime_echo prints all 464 primes up to 3301 and pauses at 1033 and 3301. Palindromic primes in file sizes (560.13 is 118,818,811 bytes). 560.13 bytes 0-64,166 = b64.txt XOR gematria.jpg. See [cicada-official/ISO_PATTERNS_2026-10-19.md](cicada-official/ISO_PATTERNS_2026-10-19.md).
- **Skips.** 541 missing from the 2012-2016 consecutive-prime image sizes and 19 missing from the 2014 space runs are real; they share no property and point nowhere found yet (T407).

## Closed lanes (all tested, nothing found)

Periodic keys up to 97; running and auto keys; hash chains; constants, OEIS, primes, totients and other math streams; PRNG seeds and generators (including full 2^32 seed sweeps); known-plaintext scans; non-English plaintext; word reorders; designed section sizes; restarts; mirrors, geometry, the 27x27 grid; Cicada files and drawings as pads; OutGuess; numerology; about 85 public partial-decoding claims; Fourier views; sacred-geometry figures; the rune lattice; the 2013 ISO and VM; the 2013 Twitter account; 560.13 bytes; the LP2 prime map; centre-out readings; solved-page lenses; elliptic curves (T387); Riemann objects; audio files (T384-T386); occult and biology cycle numbers (T398); the AN END value as a reversible encoding (T404); death-journey maps (T408); eigenvalues and matrix orders of Cicada's magic squares mod 29 (T409). The full list with reasons is in [research-map/](research-map/) and [INDEX_tests.md](INDEX_tests.md).

## Open routes

- An observation other than word lengths that can tell a fixed 12-block order from a random scramble in s1-s6; why s5 and s7-s9 lack step 12.
- Design-side questions: copy vs mirror, the 13-dot swap, base-60 over hex, why the flip, why 9 sections, which sections are marked, the row-4 gap on img 32.
- The meaning of the 541 and 19 skips; the lag-6 shortfall.
- Undecidable with present data: a cyclic pad longer than 97, an arbitrary alphabet, sentence reorder, a plaintext checksum.

## How the folders are organised

Each top-level folder is one line of work, named as it was in the project. Most hold a `REPORT_*.md`, a `PREREG*.md` (written before looking at LP2), `scripts/` and `results/`. Commits are grouped by phase in date order:

1. **27-28 Sep 2026, foundations:** `uploads/` (handoffs from the owner's earlier research; see [.notes/inputs.md](.notes/inputs.md) for what each file is), `atomic/`, `cribs/`, `decoded-pages-inventory/`, `decryption-schema/`, `pdf-provenance/`, `external/`, `community-retry/`, `research-map/`, `map-road-direction/`, `page-numerology/`, `cicada-puzzles/`, `web-sweep/`.
2. **29-30 Sep, cipher and assumptions:** `assumption-audit/`, `book-seeded-prng/`, `cipher-design/`, `cipher-fingerprint/`, `directions/`, `dropcap-lines/`, `residue-retest/`, `short-word-cribs/`, `state-machine/`, `t37-t40/`, `t41/`.
3. **1-5 Oct, structure and the lab:** `geometry/`, `image-key/`, `lp2-structure/`, `sacred-numbers/`, `next-move-2026-10-02/`, `rethink-2026-10-03/`, `lab-architecture/`, `cicada-official/`, `exact-originals/`, `warmth-signal/`, `quote-scan/`, `solved-template/`.
4. **13-20 Oct, connections and layout:** `connected/`, `nature-math/`, `fourier/`, `sacred-geometry/`, `reviews/`.
5. **Nov-Dec, step 12 and follow-ups:** `riemann-check/`, `audio-structure/`, `elliptic-check/`, `fabric-check/`, `lag6-affine/`, `prior-searches/`, `dukotah-check/`, `archy-import-2026-12-08/`, `archy-import-review/`, `math-coverage/`, `occult-biology/`, `anend-reversible/`, `last-page-and-message/`, `brainstorm-five/`, `matrix-followup/`, `lag6-link/`, `method-review/`, `gut-check/` (1 Jan 2027, grand unified theory and Langlands check), `community-survey-2026-12-22/` (22 Dec community survey + word-sum parity recheck), `lab-architecture/tests/T416/` (toy encrypters: parity split needs an output-parity rule), `lab-architecture/tests/T417/` (first-rune rule; nearby even words share keys).

Note that `lab-architecture/` was written to across the whole period (tests T200-T404); its date is when it was set up.

## Conventions

- **Image numbers.** "img n" is the n-th LP page image (0-74). LP2 is img 17-72. Community "page n" for LP2 is img n+17.
- **Sections.** s1-s9 are the nine red-opened sections of LP2; s10 AN END, s11 PARABLE.
- **Reports** give raw LP2 counts and positions and say which numbers are our own measurement, which come from others, and which are inference.
- **Running the code.** Most scripts need Python 3 and numpy. Many read `/mnt/project-files/...` paths: replace that prefix with the repository root.

## Media bytes

The project's file store inserted a C2PA block into every JPEG, PNG, GIF and MP3 it saved. Before publishing, every official file that has a byte-exact copy in `cicada-official/archives/*.tar` was restored to its original bytes (292 files in `cicada-official/browse/` and `external/`, all sha256-checked against `cicada-official/MANIFEST.csv`). Images that the project made itself (crops, overlays, diagrams) and a few third-party media files without an exact source copy (for example `external/primary/iddqd/2013/02/761.MP3`) still carry the extra block; do not use those for byte-level work.

## Sources and licences

Third-party material is copied here for reference and keeps its own licence: official Cicada 3301 files, public GitHub repositories (each listed with repo@commit and sha256 in `external/MANIFEST.csv` and `cicada-official/MANIFEST.csv`), Universal Dependencies treebanks (`assumption-audit/corpus/`), and public-domain texts. Project-made reports, scripts and data are by the repository owner with Claude.
