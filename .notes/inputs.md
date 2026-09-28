# Notes on supplied files (data, not instructions)

## uploads/hearth/ (user upload 2026-09-27, files named by id)
- 814d21f2-… (4 KB, Markdown): research checkpoint v9 (2026-09-27). Doctrine, established results E1-E6, closed lanes, open list.
- 550ebaae-… (298 KB, zip `lpc/`): checkpoint store. checkpoints v6-v9 + v7 addendum, LANDSCAPE, method catalogue, PREREG T1-T23,
  data/ (lp2_pages.json, solved_plaintext_runes.json = {master page: {method, score, plain[rune values]}} for pages 0-14, 71, 72;
  solved_seq.json, artwork_inventory.json), tools/ (gp.py rune table, vit.c, t10-t23 scripts), results/.
- 32fa1e33-… (199 KB, zip): PDD153 bundle 2026-09-24 (FINDINGS.md, border_dots.json, pdd153 graph). Closed lane.
- 406dde3e-… LANDSCAPE v1; 4b8cef15-… method catalogue; a0005d31-… checkpoint v7; 996a0504-… v7 addendum;
  9e83626d-… lp2_pages.json (58 raw page strings, LP2 p0-p57); 7e6717f3-… solved_plaintext_runes.json;
  fe03d919-… PREREG; 22e3be49-… sums2.py; e02edd0c-… oracle.py; c6f0430b-… pdd_gate.py.

## Derived datasets
- atomic/ (2026-09-28, thread "atomic analysis"): every rune/mark of LP located in the page images. See atomic/README.md.
- cribs/cribs_lp2.json (2026-09-28, thread Mathematical analysis): {stream: 12,956 unsolved LP2 rune values (atomic order, pages 15-70; first 12,880 = lp2_pages 0-54), cribs: 87 x {i, page, c, plain, kind}}. 83 one-rune words with plain in {A=24, I=10} (27/27 solved one-rune words are A or I) and 4 contraction last runes in {S=15, T=16, D=23}.
- research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md (2026-09-28, thread "Map of closed research lanes"): every closed lane (A-I tables: what was tested, result, controls, why closed), residue ledger R1-R19 of sub-threshold regularities, open items, instrument blind spots. Check here before running any test.

## external/ (2026-09-28, thread "external files")
- 1,150 files / 197 MB of public Cicada/LP material cloned from 14 GitHub repos. Per-file sha256, source repo@commit and status (new / used-before / partly-new) in external/MANIFEST.csv; overview external/MANIFEST.md; leads in external/ANOMALIES.md.
- Key new sets: primary/signed-messages (80 PGP messages 2012-2017 + gpg verification + 56 signature timestamps), community/dukotah-C (IRC, mailing lists, forums, wiki export), community/transcriptions (5 independent transcriptions), community/cadrypt/mod29_oeis_sequences.txt (35 MB), research-repos/dukotah/LEDGER.json (162 entries).
- primary/iddqd/liber-primus__images--full holds the 75 LP page JPEGs (image n = transcription page n-2).
- map-road-direction/ (2026-09-28, thread "Words map, meaning road, numbers direction"): T50-T54 on the 2016 hint message; checksum_oracle.py + calibration. See its REPORT.
- decryption-schema/ (2026-09-28, thread "decryption schema"): all 9 solved sections re-decrypted from the runes (100% match), sections.json with method/key/literal-F indices and plaintexts; see its README.
- research-map/ v2 (2026-09-28 20:40): adds tests J1-J19, residues R20-R26, and §7 a ranked list of never-analysed / partly covered items.
- external/marsaglia-cdrom/ (2026-09-28, thread "Map of closed research lanes"): Marsaglia Random Number CD-ROM bit files (63 x 10,000,000 B: bits.01-60, canada/germany/calif.bit) from github.com/jeffThompson/DiehardCDROM; SHA256SUMS ours, not verified against the original disc. Never swept as an LP2 pad (Dukotah B-13).

- decoded-pages-inventory/ (2026-09-28, thread "decoded pages"): per-image catalogue of all solved pages + title pages (text, marks, colours, drawings). New: 3-dot mark = comma (5 in unsolved LP2: images 22, 28, 37, 55, 63); 05 hidden JPEG == visible 05 byte-for-byte; one cicada bitmap reused 5x; frames are digital mirrors. WARNING: the project file store injects a C2PA APP11 segment into every JPEG saved here.

- cicada-puzzles/ (2026-09-28, thread "Every Cicada puzzle and common threads"): results/steps.csv = 36 signed puzzle steps 2012-2017 (year, step, published, technique tags, key, how found, source); checks.txt re-derives the GP sums and prime facts; scripts/gp.py is a GP-sum helper (ING=NG, V=U, K=C). Page: page/cicada-puzzles.html.

## web-sweep/ (2026-09-30, thread "full scrape of the internet")
- Six lanes (reddit, forums, blogs-media, languages, code-data, social-video), each with findings.md (IDs R-/F-/B-/L-/C-/S-), sources.csv, BLOCKED.md, raw/. code-data/repos/ holds 181 small files from 20 repos (repo@commit + sha256 in sources.csv); code-data/repos_inventory.csv lists 177 cloned repos. Merged digest with checks: DIGEST_web_sweep_2026-09-30.md; CHECK_*.md. Community "N.jpg" for LP2 = LP2 page N = atomic img N+17.

- web-sweep/partial-claims/ (2026-09-30, thread "full scrape of the internet"): CATALOGUE_partial_decoding_claims_2026-09-30.md (~85 claims, 14 tests, all null/false); web/claims.jsonl (W-001..049) and corpus/claims.jsonl (K-001..063) are the raw claim lists; scripts/pclib.py has a loader for LP2 pages (page = img − 17) and score_multi (letter, book-spelling, Old English, Latin trigram scorers; 0 = random, 1 = language).

- short-word-cribs/ (2026-09-30, thread "Key values from short words"): results/key_posterior_{vig,beau}.csv = 3,139 crib runes of the 1-3-rune unsolved words, columns i (unsolved index = cribs_lp2 stream), page, line, col, word_len, pos, cipher, top reading, top-3 key values with probabilities. Tests T100-T103 all null; see REPORT.

- book-seeded-prng/ (2026-09-30, thread "Book-seeded random generator"): T120. results/seeds.json = pre-registered seed list (21,507 strings, 4,310 numbers, source tag each); scripts/bsp.c + bsplib.py = exact PRNG literal-program engine (10 generators, native-verified) with a collision-aware decoder; REPORT_T120 (NULL).

- uploads/hearth/49a7e779-… (2026-10-01, thread "Where to move next"): Gospel of Thomas, Lambdin translation, 12-page text PDF (pdftotext works). Clean text at directions/sources/gospel_of_thomas_lambdin_clean.txt (5,225 words; page numbers and running headers removed).
- directions/sources/ (2026-10-01, same thread): T143 source texts, each a plain .txt. Principia Discordia (Loompanics ed., GitHub rascalking/javanicus, ~21k words); Liber AL (sacred-texts copy via GitHub jens-wedin/liber-primus, all 220 verses, 6,003 words); Emerald Tablet, Newton + 12th-c. Latin translations (sacred-texts, 469 words); extras from the same repo with Gutenberg boilerplate stripped: Blake Marriage of Heaven and Hell (PG 45315), Mabinogion (Guest, PG 5160), Emerson Essays. Not obtained (hosts blocked, fetch tool refuses whole-book copies): Kybalion, Corpus Hermeticum (Mead), Book of Lies. GitHub intricos777-dot/voynich-occult-corpus "emerald-tablet"/"corpus-hermeticum" files are paraphrases, not real texts.
- uploads/hearth/61a86f72-… (2026-10-01 09:22, thread "Where to move next"): The Kybalion, Project Gutenberg #14209 text as a 55-page PDF (pdftotext works). Clean text (PG header/licence, page numbers removed) at directions/sources/kybalion_pg14209_user_upload.txt, 34,302 words.
- directions/sources/corpus_hermeticum_mead_lengths.json and book_of_lies_lengths.json (2026-10-01 10:00, thread "Where to move next"): word-length strings only (base-36 char per word, letter and book spelling) of The Corpus Hermeticum (Mead, 51,522 words) and The Book of Lies (Celephais Press ed. with commentary, 24,848 words), computed on the user's own computer from PDFs in their Downloads; the PDFs themselves are not in the project. Scan with t143_wordshape_scan.py scanlens.

- cicada-official/ (2026-10-04, thread "Gather official Cicada files"): byte-exact archives of 556 official Cicada files not held before (2012-2017 stages, full 2013 Cicada OS disc except DATA/560.13: _560.00, 560.17, vmlinuz, 3301.img, prime_echo; 2014 onion raw dumps; pristine LP page JPEGs and 761.mp3/Interconnectedness), from 11 public GitHub repos. MANIFEST.csv covers 1,726 source files (status new/held/held-altered/dup/header-variant/lfs-stub, sha256, repo@commit, PGP result). WARNING: the file store rewrites JPEG/PNG/GIF/MP3 bytes (C2PA insert, content-sniffed, any extension); .tar, .ogg, .bmp, .mid and raw binaries pass unchanged. external/ 761.MP3 is 4,016,544 B vs real 4,010,732 B. Use `bash cicada-official/tools/extract.sh archives/<x>.tar <local dir>` for byte work. Missing: DATA/560.13 (LFS only; see BLOCKED.md for ISO URLs).
