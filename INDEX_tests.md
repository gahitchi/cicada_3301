# Chronological index of tests

Generated from `lab-architecture/registry/records/*.json` (one record per test; 410 records, Sep-Nov 2026), sorted by date then test id. Tests from late November and December 2026 (T383-T408) are listed at the end from their own report folders.

Result labels: NULL = nothing found beyond chance; FACT = verified observation; STRUCTURE = non-random structure found; PARTIAL / CHANCE / EXPLAINED / RETRACTED / OVERFIT / NOT_RUN as named.

Records with origin `user prior research` or `community` are back-filled entries of earlier work by the user or the community, not new tests.


## 2026-08

| Date | Id | Test | Result | Report |
|---|---|---|---|---|
| 2026-08-31 | M-dukotah | Lanes closed only by Dukotah (map §3) | NULL | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |

## 2026-09

| Date | Id | Test | Result | Report |
|---|---|---|---|---|
| 2026-09-24 | T1 | Prime clause GP sums in the solved text | FACT |  |
| 2026-09-24 | T2 | Prime section sums in the solved text | NULL |  |
| 2026-09-24 | T3 | Prime word sums in the solved text | NULL |  |
| 2026-09-24 | T4 | 3301 windows within a page of the solved text | NULL |  |
| 2026-09-24 | T5 | 1033 windows within a page of the solved text | NULL |  |
| 2026-09-24 | T6 | Prime page sums in the solved text | NULL |  |
| 2026-09-24 | T7 | Word-aligned 3301/1033/761 windows in the solved stream | NULL |  |
| 2026-09-24 | T8 | Clause-aligned 3301/1033/761 windows in the solved stream | NULL |  |
| 2026-09-24 | T9 | Key-free clause parity of the unsolved text | NULL |  |
| 2026-09-24 | M-A7 | Human-made pad (D-01 generator fingerprint) | NULL |  |
| 2026-09-26 | T10 | Key restarts at a boundary, any key values | NULL |  |
| 2026-09-26 | T11 | Key = any f(S(i+o) mod m) for number sequences | NULL |  |
| 2026-09-26 | T12 | Skeleton stylometry: what kind of text is LP2 plaintext | FACT |  |
| 2026-09-26 | T12f | Letter-level spelling replicated in each third of LP2 | FACT |  |
| 2026-09-26 | T13 | Letter-level running key over Cicada-canon texts | NULL |  |
| 2026-09-26 | T14 | Text key + Cicada number stream (layered) | NULL |  |
| 2026-09-26 | T15 | Which letter-level spelling | FACT |  |
| 2026-09-26 | T16 | Ciphertext feedback / autokey, any function | NULL |  |
| 2026-09-26 | T17 | Artwork and Cicada numbers as PRNG seeds | NULL |  |
| 2026-09-26 | T17b | Phrases as PRNG seeds | NULL |  |
| 2026-09-26 | T18 | Published byte objects as pads (chain detector) | NOT_RUN |  |
| 2026-09-26 | T18b | Published pads, two-stage window scan (interim) | NULL |  |
| 2026-09-26 | T19 | Small seeds, 4 generators, page 0 | NULL |  |
| 2026-09-26 | T20 | Unix-second seeds, glibc, older detector | NULL |  |
| 2026-09-27 | T18v | Every published Cicada file as a pad, every offset | NULL |  |
| 2026-09-27 | T20v | Unix-second seeds, 10 generators, new instrument | NULL |  |
| 2026-09-27 | T21 | Small seeds, 10 generators, 59 stream starts | NULL |  |
| 2026-09-27 | T22 | Keyed crypto streams from published strings | NULL |  |
| 2026-09-27 | T23 | Mirrored and alternative reading orders | NULL |  |
| 2026-09-27 | T24 | Full 2^32 seeds, 5 generators, page 0 | NULL |  |
| 2026-09-28 | T24b | Full 2^32 seeds, PHP mt_rand and glibc, page 0 | NULL |  |
| 2026-09-28 | T25 | Digits of constants as keys | NULL |  |
| 2026-09-28 | T26 | Key set by word shape / one shift per word | NULL |  |
| 2026-09-28 | T27 | The book keys itself with its own runes | NULL |  |
| 2026-09-28 | T28 | Every phrase of the solved text as passphrase | NULL |  |
| 2026-09-28 | T29 | Surviving doublets as a hidden channel | NULL |  |
| 2026-09-28 | T30 | TeX/pgf generator seeds | NULL |  |
| 2026-09-28 | T30b | MINSTD / PostScript rand seeds | NULL |  |
| 2026-09-28 | T31 | Dukotah open leads + new-generator full sweeps | NULL |  |
| 2026-09-28 | T32 | Book-wide crib attack (87 cribs) | NULL |  |
| 2026-09-28 | T33-community | Twisted periodicity / GF(29) LFSR | NULL | [REPORT_community_retry_2026-09-28.md](community-retry/REPORT_community_retry_2026-09-28.md) |
| 2026-09-28 | T33-math | Per-page crib test following redraw drift | NULL |  |
| 2026-09-28 | T34-community | Key-free drift-following sequence-key test (local equal-residue pairs) | RETRACTED | [REPORT_community_retry_2026-09-28.md](community-retry/REPORT_community_retry_2026-09-28.md) |
| 2026-09-28 | T34b | 42 integer sequences as direct keys, skip-aware, at every page start | NULL | [REPORT_community_retry_2026-09-28.md](community-retry/REPORT_community_retry_2026-09-28.md) |
| 2026-09-28 | T35-community | Block ciphers in ECB (Hill n x n or any lookup), n = 2..6 | NULL | [REPORT_community_retry_2026-09-28.md](community-retry/REPORT_community_retry_2026-09-28.md) |
| 2026-09-28 | T35-math | Page-aligned depth test of the overlay lead (per-page key restart) | NULL |  |
| 2026-09-28 | T36-community | Word-level deterministic cipher (equal plaintext words give equal cipher words) | NULL | [REPORT_community_retry_2026-09-28.md](community-retry/REPORT_community_retry_2026-09-28.md) |
| 2026-09-28 | T37-community | Every OEIS sequence mod 29 with >= 64 terms as key, skip-aware | NULL | [REPORT_community_retry_2026-09-28.md](community-retry/REPORT_community_retry_2026-09-28.md) |
| 2026-09-28 | T40-numerology | Page counts vs prime, Fibonacci, 13, 17, cicada numbers, phi(page) | NULL | [REPORT_page_numerology_2026-09-28.md](page-numerology/REPORT_page_numerology_2026-09-28.md) |
| 2026-09-28 | T41-numerology | Clause-mark offsets and clause lengths vs number sets | NULL | [REPORT_page_numerology_2026-09-28.md](page-numerology/REPORT_page_numerology_2026-09-28.md) |
| 2026-09-28 | T42-numerology | Ciphertext clause and word gematria sums prime | NULL | [REPORT_page_numerology_2026-09-28.md](page-numerology/REPORT_page_numerology_2026-09-28.md) |
| 2026-09-28 | T43 | Ornament catalogue and gaps | FACT | [REPORT_page_numerology_2026-09-28.md](page-numerology/REPORT_page_numerology_2026-09-28.md) |
| 2026-09-28 | T44 | R14 page-15 grid as key (3301 - p_{F(n)+1}) | NOT_RUN | [REPORT_page_numerology_2026-09-28.md](page-numerology/REPORT_page_numerology_2026-09-28.md) |
| 2026-09-28 | T50 | Prime-clause checksum strength in the solved text | FACT | [REPORT_map_road_direction_2026-09-28.md](map-road-direction/REPORT_map_road_direction_2026-09-28.md) |
| 2026-09-28 | T51 | Prime-clause habit in Cicada's signed messages | NULL | [REPORT_map_road_direction_2026-09-28.md](map-road-direction/REPORT_map_road_direction_2026-09-28.md) |
| 2026-09-28 | T52 | Number blocks p3/p14/p30 as LP2 cipher word/clause GP sums | NULL | [REPORT_map_road_direction_2026-09-28.md](map-road-direction/REPORT_map_road_direction_2026-09-28.md) |
| 2026-09-28 | T53 | 'Their meaning is the road' as reading order (reasoning check) | NOT_RUN | [REPORT_map_road_direction_2026-09-28.md](map-road-direction/REPORT_map_road_direction_2026-09-28.md) |
| 2026-09-28 | T54 | 2016 message as a repeating key | NULL | [REPORT_map_road_direction_2026-09-28.md](map-road-direction/REPORT_map_road_direction_2026-09-28.md) |
| 2026-09-28 | T55 | Solved words' GP numbers and p3/p14/p30 squares as direct keys | NULL | [REPORT_map_road_direction_2026-09-28.md](map-road-direction/REPORT_map_road_direction_2026-09-28.md) |
| 2026-09-28 | T56 | Buddhist phrases, words and numbers as repeating keys | NULL | [REPORT_map_road_direction_2026-09-28.md](map-road-direction/REPORT_map_road_direction_2026-09-28.md) |
| 2026-09-28 | T57 | LP pages as the AN END hash preimage | NULL | [REPORT_map_road_direction_2026-09-28.md](map-road-direction/REPORT_map_road_direction_2026-09-28.md) |
| 2026-09-28 | T58 | Phrases from Taoist, Gnostic, Kabbalist, Hermetic... traditions as repeating keys | NULL | [REPORT_map_road_direction_2026-09-28.md](map-road-direction/REPORT_map_road_direction_2026-09-28.md) |
| 2026-09-28 | T59 | Agrippa's seven planetary magic squares as keys | NULL | [REPORT_map_road_direction_2026-09-28.md](map-road-direction/REPORT_map_road_direction_2026-09-28.md) |
| 2026-09-28 | T60 | LP1 key rule: every printed solved word as LP2's key | NULL | [REPORT_map_road_direction_2026-09-28.md](map-road-direction/REPORT_map_road_direction_2026-09-28.md) |
| 2026-09-28 | T61 | Acrostic / telestich in the solved text | NULL | [REPORT_map_road_direction_2026-09-28.md](map-road-direction/REPORT_map_road_direction_2026-09-28.md) |
| 2026-09-28 | T63 | AN END's method backwards: 41 T34b sequences reversed | NULL | [REPORT_map_road_direction_2026-09-28.md](map-road-direction/REPORT_map_road_direction_2026-09-28.md) |
| 2026-09-28 | T66 | p3/p14 squares' bare numbers as printed words or phrases | NULL | [REPORT_map_road_direction_2026-09-28.md](map-road-direction/REPORT_map_road_direction_2026-09-28.md) |
| 2026-09-28 | T67 | Squares read as rings and spirals as keys | NULL | [REPORT_map_road_direction_2026-09-28.md](map-road-direction/REPORT_map_road_direction_2026-09-28.md) |
| 2026-09-28 | M-A1 | Frequency / IoC flatness | FACT | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-A10 | Plaintext autokey | NULL | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-A11 | Homophonic substitution (D-03) | NULL | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-A12 | Classic hand ciphers and rotor machines | NULL | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-A13 | Repeated n-grams | NULL | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-A14 | Line-start glyph bias | EXPLAINED | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-A2 | Periodic key, any period | NULL | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-A3 | Doublet filter characterised | FACT | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-A4 | Survivor doublets as a rare plaintext letter | NULL | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-A6 | Survivors are transcription errors | FACT | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-A8 | Hidden higher-order structure (D-02) | NULL | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-C11 | Onion-server numbers as seeds (H-01) | NULL | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-C14 | Pre-project chat sweeps of weak generators | NULL | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-C8 | Py2.7 int(random()*29), full 2^32 (Dukotah R27) | NULL | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-D2 | Thematic passphrases through modern KDF/stream ciphers | NULL | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-D4 | Onion / hint strings through stretchers (H-01, F-02) | NULL | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-E2 | Dukotah public-pad sweep (R17, R28) | NULL | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-E3 | Cicada OS internal XOR (Part 10) | NULL |  |
| 2026-09-28 | M-E4 | Decimations of the 2013 leftovers (Part Q) | NULL |  |
| 2026-09-28 | M-E5 | Telnet hello XOR pads at offset 3301 | NULL |  |
| 2026-09-28 | M-E6 | 3301.iso boot scripts | EXPLAINED | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-G1 | OutGuess default key on LP2 images | EXPLAINED |  |
| 2026-09-28 | M-G10 | 2014 onion hex strings + pp49-51 as RSA | NULL | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-G11 | Transcription errors | FACT | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-G12 | Hidden JPEG after 05.jpg | FACT | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-G2 | OutGuess with passphrases | NULL |  |
| 2026-09-28 | M-G3 | Which images went through OutGuess | FACT | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-G4 | JPEG-domain stego in LP2 text regions | FACT | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-G5 | Glyph micro-spacing channel | NULL | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-G6 | Glyph-shape channel | NULL | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-G7 | Original PDF provenance | FACT | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-G8 | 761 MP3 spectrogram | NULL | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-G9 | Interconnectedness (2014) spectrogram | NULL | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-I1 | New authentic Cicada material since 2017 | NULL | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-I2 | AN END 'page that hashes to...' | NULL | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-I3 | Marsaglia random CD | NOT_RUN | [RESEARCH_MAP_closed_lanes_2026-09-28.md](research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md) |
| 2026-09-28 | M-J19 | LP1 literal-F rule in LP2 | FACT |  |
| 2026-09-28 | M-J7 | 2retooz 27x27 claim for pages 0-2 ('AS I GO, THE WEATHER TURNS COLD...') | OVERFIT |  |
| 2026-09-30 | T34-math | Marsaglia Random Number CD-ROM as a pad | NULL |  |
| 2026-09-30 | T36-math | In-word lag-5 excess and signed p15 grid key | PARTIAL |  |
| 2026-09-30 | T37-math | Per-word period-5 key | NULL |  |
| 2026-09-30 | T38 | LP2 quotes as quotations (word-shape vs 3.86M words) | NULL | [T38_T40_results.md](t37-t40/T38_T40_results.md) |
| 2026-09-30 | T39 | Red headings as key-restart points | PARTIAL |  |
| 2026-09-30 | T40-math | Adjudicator language/spelling recall and digraph-LM re-score | NULL | [T38_T40_results.md](t37-t40/T38_T40_results.md) |
| 2026-09-30 | T41-dropcaps | Red drop caps as pointers to decryption-relevant lines | NULL | [line_scores.json](dropcap-lines/line_scores.json) |
| 2026-09-30 | T41-math | Where the in-word lag-5 excess lives; position-locked word keys; in-word self-keying | NULL |  |
| 2026-09-30 | T42-math | Quotes as quotations, third pass (6.61M words + Cicada's own words) | NULL | [T42_quotes_second_corpus.md](t41/T42_quotes_second_corpus.md) |
| 2026-09-30 | T70 | PDTH composite closures vs all 29^3 keys (descriptive) | CHANCE | [REPORT_state_machine_2026-09-30.md](state-machine/REPORT_state_machine_2026-09-30.md) |
| 2026-09-30 | T71 | 48 closure shapes scored symmetrically (look-elsewhere for PDTH) | CHANCE | [REPORT_state_machine_2026-09-30.md](state-machine/REPORT_state_machine_2026-09-30.md) |
| 2026-09-30 | T72 | Three-dot 7:8 -> offset 15 rule transferred to img 50 | NULL | [REPORT_state_machine_2026-09-30.md](state-machine/REPORT_state_machine_2026-09-30.md) |
| 2026-09-30 | T73 | IACS -> WRONG on the canonical corpus | CHANCE | [REPORT_state_machine_2026-09-30.md](state-machine/REPORT_state_machine_2026-09-30.md) |
| 2026-09-30 | T74 | Review of user's checkpoint R5 (page-number loop) | CHANCE | [REPORT_R5_review_2026-09-30.md](state-machine/REPORT_R5_review_2026-09-30.md) |
| 2026-09-30 | T75 | What the two 7:8 three-dot figures select (5 readings) | NULL | [REPORT_T75_three_dot_rules_2026-09-30.md](state-machine/REPORT_T75_three_dot_rules_2026-09-30.md) |
| 2026-09-30 | T80 | Lag-142 feedback blip split-half replication | CHANCE | [REPORT_residue_retest_2026-09-30.md](residue-retest/REPORT_residue_retest_2026-09-30.md) |
| 2026-09-30 | T81 | Per-page under-dispersion: page specificity | CHANCE | [REPORT_residue_retest_2026-09-30.md](residue-retest/REPORT_residue_retest_2026-09-30.md) |
| 2026-09-30 | T82 | Repeated 5-grams with identical word split (DJU-BEI) | NULL | [REPORT_residue_retest_2026-09-30.md](residue-retest/REPORT_residue_retest_2026-09-30.md) |
| 2026-09-30 | T82b | Repeated 4-grams (not inside longer repeats) with identical word split | NULL | [REPORT_residue_retest_2026-09-30.md](residue-retest/REPORT_residue_retest_2026-09-30.md) |
| 2026-09-30 | T83 | Word-length skeleton vs solved text, letter-level respelling | EXPLAINED | [REPORT_residue_retest_2026-09-30.md](residue-retest/REPORT_residue_retest_2026-09-30.md) |
| 2026-09-30 | T84 | 3301 windows in the solved text: prime-target neighbourhood null | CHANCE | [REPORT_residue_retest_2026-09-30.md](residue-retest/REPORT_residue_retest_2026-09-30.md) |
| 2026-09-30 | T85 | Double/triple cumulative key via IoC of 2nd/3rd differences | NULL | [REPORT_residue_retest_2026-09-30.md](residue-retest/REPORT_residue_retest_2026-09-30.md) |
| 2026-09-30 | T86 | phi(page) mod 29 on held-out pages and fresh counts | CHANCE | [REPORT_residue_retest_2026-09-30.md](residue-retest/REPORT_residue_retest_2026-09-30.md) |
| 2026-09-30 | T87 | Fibonacci key periods 34/55/89 as lag equality | NULL | [REPORT_residue_retest_2026-09-30.md](residue-retest/REPORT_residue_retest_2026-09-30.md) |
| 2026-09-30 | T88 | 39/40 seam rule on other carriers | CHANCE | [REPORT_residue_retest_2026-09-30.md](residue-retest/REPORT_residue_retest_2026-09-30.md) |
| 2026-09-30 | T89 | Contraction key progression at the other apostrophe words | NULL | [REPORT_residue_retest_2026-09-30.md](residue-retest/REPORT_residue_retest_2026-09-30.md) |
| 2026-09-30 | T90 | Lag-1 difference chi2 split-half | CHANCE | [REPORT_residue_retest_2026-09-30.md](residue-retest/REPORT_residue_retest_2026-09-30.md) |
| 2026-09-30 | T91 | Cipher-construction fingerprint matrix (109 constructions x 44 features) | FACT | [REPORT_T91_cipher_fingerprint_2026-09-30.md](cipher-fingerprint/REPORT_T91_cipher_fingerprint_2026-09-30.md) |
| 2026-09-30 | T92 | Prime/totient streams with rule-aware beam decoder | NULL | [REPORT_T92_prime_streams_rule_aware_2026-09-30.md](cipher-fingerprint/REPORT_T92_prime_streams_rule_aware_2026-09-30.md) |
| 2026-09-30 | T93 | Collision-check representation (rune identity vs letters/bytes) | FACT | [REPORT_T93_collision_representation_2026-09-30.md](cipher-fingerprint/REPORT_T93_collision_representation_2026-09-30.md) |
| 2026-09-30 | T94 | Doublet escape vs key value at short-word cribs | NULL | [REPORT_T94_escape_vs_key_2026-09-30.md](cipher-fingerprint/REPORT_T94_escape_vs_key_2026-09-30.md) |
| 2026-09-30 | T95 | Surviving doublets on a block grid | NULL | [REPORT_T95_doublet_blocks_2026-09-30.md](cipher-fingerprint/REPORT_T95_doublet_blocks_2026-09-30.md) |
| 2026-09-30 | T100 | Key-value skew at short-word crib runes | NULL | [REPORT_short_word_cribs_2026-09-30.md](short-word-cribs/REPORT_short_word_cribs_2026-09-30.md) |
| 2026-09-30 | T101 | Local key relations at short-word cribs (autokey / any f) | NULL | [REPORT_short_word_cribs_2026-09-30.md](short-word-cribs/REPORT_short_word_cribs_2026-09-30.md) |
| 2026-09-30 | T102 | Key = affine(column / line / rune index) | NULL | [REPORT_short_word_cribs_2026-09-30.md](short-word-cribs/REPORT_short_word_cribs_2026-09-30.md) |
| 2026-09-30 | T103 | Key = a*s[n]+b for number sequences with redraw-drift DP | NULL | [REPORT_short_word_cribs_2026-09-30.md](short-word-cribs/REPORT_short_word_cribs_2026-09-30.md) |
| 2026-09-30 | T110 | Which plaintext language and collision rule fit the word lengths | FACT | [REPORT_T110-T112_2026-09-30.md](assumption-audit/REPORT_T110-T112_2026-09-30.md) |
| 2026-09-30 | T111 | Key reuse at any lag, drift-aware and exact | NULL | [REPORT_T110-T112_2026-09-30.md](assumption-audit/REPORT_T110-T112_2026-09-30.md) |
| 2026-09-30 | T112 | Prime/totient key space with order-free detectors | NULL | [REPORT_T110-T112_2026-09-30.md](assumption-audit/REPORT_T110-T112_2026-09-30.md) |
| 2026-09-30 | T120 | Book/message seeds x 10 PRNGs as literal cipher programs | NULL | [REPORT_T120_book_seeded_prng_2026-09-30.md](book-seeded-prng/REPORT_T120_book_seeded_prng_2026-09-30.md) |
| 2026-09-30 | T122 | Rest of 2^32 page-0 seeds, coin-aware | NOT_RUN |  |
| 2026-09-30 | T130 | Keyed 2010s crypto streams with the exact skip rule | NULL | [REPORT_T130_crypto_streams_skip_rule_2026-09-30.md](cipher-design/REPORT_T130_crypto_streams_skip_rule_2026-09-30.md) |
| 2026-09-30 | T131 | Layered cipher: book keyword inner Vigenere or outer mixed alphabet | NULL | [REPORT_T131_layered_book_keys_2026-09-30.md](cipher-design/REPORT_T131_layered_book_keys_2026-09-30.md) |
| 2026-09-30 | T140 | Pages 49-51 payload as key, and reverse reading direction for T120/T130 | NULL | [DIRECTIONS_where_to_move_2026-09-30.md](directions/DIRECTIONS_where_to_move_2026-09-30.md) |
| 2026-09-30 | T141 | Lattice recovery of drand48 state from exact key values (feasibility) | FACT | [DIRECTIONS_where_to_move_2026-09-30.md](directions/DIRECTIONS_where_to_move_2026-09-30.md) |
| 2026-09-30 | T142 | Page-3 heading crib AN INSTRUCTION -> LCG state recovery | NULL | [DIRECTIONS_where_to_move_2026-09-30.md](directions/DIRECTIONS_where_to_move_2026-09-30.md) |

## 2026-10

| Date | Id | Test | Result | Report |
|---|---|---|---|---|
| 2026-10-01 | T121 | Coin-aware page-0 sweep: seeds < 2^24 and Unix seconds 2012-2016 | NULL | [REPORT_T121_default_seeds_coin_aware_2026-10-01.md](book-seeded-prng/REPORT_T121_default_seeds_coin_aware_2026-10-01.md) |
| 2026-10-01 | T143 | Word-shape known-plaintext scan vs user source texts | NULL |  |
| 2026-10-01 | T144 | Shared p55/p68 quote opening (5,7,2,3,4) as a shared phrase | NULL | [t144](directions/t144/) |
| 2026-10-01 | T145 | Reversed encryption direction for T92, T131, T112 | NULL | [t145](directions/t145/) |
| 2026-10-01 | T146 | Do the logged leads converge on shared places? | NULL | [t146](directions/t146/) |
| 2026-10-01 | T147 | Two-ended decoder for the T151 mirrored key | NULL | [t147](directions/t147/) |
| 2026-10-01 | T150 | Is the 1-in-5 doublet escape a counting rule? | NULL | [REPORT_sacred_numbers_2026-10-01.md](sacred-numbers/REPORT_sacred_numbers_2026-10-01.md) |
| 2026-10-01 | T151 | Mirrored key over the whole book (beginning and end) | CHANCE | [REPORT_sacred_numbers_2026-10-01.md](sacred-numbers/REPORT_sacred_numbers_2026-10-01.md) |
| 2026-10-01 | T151c | Mirrored key per page and per section (known centre) | NULL | [REPORT_sacred_numbers_2026-10-01.md](sacred-numbers/REPORT_sacred_numbers_2026-10-01.md) |
| 2026-10-01 | T152 | Sacred arithmetic streams under the exact skip rule | NULL | [REPORT_sacred_numbers_2026-10-01.md](sacred-numbers/REPORT_sacred_numbers_2026-10-01.md) |
| 2026-10-01 | T153 | Cicada numbers as stride or modulus of the prime stream | NULL | [REPORT_sacred_numbers_2026-10-01.md](sacred-numbers/REPORT_sacred_numbers_2026-10-01.md) |
| 2026-10-01 | T160 | Same-spot page template and mirror keys | NULL | [REPORT_geometry_2026-10-01.md](geometry/REPORT_geometry_2026-10-01.md) |
| 2026-10-01 | T161 | Key = f(row) + g(column) | NULL | [REPORT_geometry_2026-10-01.md](geometry/REPORT_geometry_2026-10-01.md) |
| 2026-10-01 | T162 | Tiled 2-D key (column mod a, line mod b) | EXPLAINED | [REPORT_geometry_2026-10-01.md](geometry/REPORT_geometry_2026-10-01.md) |
| 2026-10-01 | T163 | Known number streams along geometric paths | NULL | [REPORT_geometry_2026-10-01.md](geometry/REPORT_geometry_2026-10-01.md) |
| 2026-10-01 | T164 | Rings, sectors and diagonals on the page | NULL | [REPORT_geometry_2026-10-01.md](geometry/REPORT_geometry_2026-10-01.md) |
| 2026-10-01 | T165 | Generators reseeded at every printed line | NULL | [REPORT_geometry_2026-10-01.md](geometry/REPORT_geometry_2026-10-01.md) |
| 2026-10-01 | T166 | What makes line-start runes different (R29) | EXPLAINED | [REPORT_geometry_2026-10-01.md](geometry/REPORT_geometry_2026-10-01.md) |
| 2026-10-01 | T170 | LP2 word lengths have no English word order | FACT | [REPORT_T170-T172_production_pipeline_2026-10-01.md](lp2-structure/REPORT_T170-T172_production_pipeline_2026-10-01.md) |
| 2026-10-01 | T171 | Per-word algebraic keys (progressive, affine, quadratic, substitution) | NULL | [REPORT_T170-T172_production_pipeline_2026-10-01.md](lp2-structure/REPORT_T170-T172_production_pipeline_2026-10-01.md) |
| 2026-10-01 | T172 | Fixed-lag word transposition | NULL | [REPORT_T170-T172_production_pipeline_2026-10-01.md](lp2-structure/REPORT_T170-T172_production_pipeline_2026-10-01.md) |
| 2026-10-01 | T173 | Simple word reorderings restoring English order | NULL | [REPORT_T170-T172_production_pipeline_2026-10-01.md](lp2-structure/REPORT_T170-T172_production_pipeline_2026-10-01.md) |
| 2026-10-01 | T174 | Order-free bag-of-lengths scan of 10 source texts | NULL | [REPORT_T170-T172_production_pipeline_2026-10-01.md](lp2-structure/REPORT_T170-T172_production_pipeline_2026-10-01.md) |
| 2026-10-01 | T175 | Number-driven word reorderings incl. Cicada numbers | NULL | [REPORT_T170-T172_production_pipeline_2026-10-01.md](lp2-structure/REPORT_T170-T172_production_pipeline_2026-10-01.md) |
| 2026-10-01 | T176 | Clause composition: real shuffled words vs decoy breaks | NULL | [REPORT_T170-T172_production_pipeline_2026-10-01.md](lp2-structure/REPORT_T170-T172_production_pipeline_2026-10-01.md) |
| 2026-10-01 | T177 | Do LP2 word lengths carry a message? | CHANCE | [REPORT_T170-T172_production_pipeline_2026-10-01.md](lp2-structure/REPORT_T170-T172_production_pipeline_2026-10-01.md) |
| 2026-10-01 | U-r8-handoff-review | Review of the user's R8 handoff (R7 page-size selector) | NULL |  |
| 2026-10-02 | T180 | LP2 drawings as key source (raster pads and drawing-derived seeds) | NULL | [REPORT_T180_drawings_as_key_2026-10-02.md](image-key/REPORT_T180_drawings_as_key_2026-10-02.md) |
| 2026-10-02 | T181 | Picture words as keys of the red headings | NULL | [REPORT_T180_drawings_as_key_2026-10-02.md](image-key/REPORT_T180_drawings_as_key_2026-10-02.md) |
| 2026-10-02 | T182 | Stage phrases as generator / crypto passwords | NULL | [REPORT_T180_drawings_as_key_2026-10-02.md](image-key/REPORT_T180_drawings_as_key_2026-10-02.md) |
| 2026-10-02 | T183 | Heading cribs through generator state recovery (31,823 guesses) | NULL | [REPORT_T180_drawings_as_key_2026-10-02.md](image-key/REPORT_T180_drawings_as_key_2026-10-02.md) |
| 2026-10-02 | T184 | AN END hash preimage from in-book material and held files | NULL | [REPORT_T184_anend_preimage_2026-10-02.md](image-key/t184/REPORT_T184_anend_preimage_2026-10-02.md) |
| 2026-10-02 | T185 | Mersenne Twister full seeds restarting at red headings | NULL | [REPORT_T185_mt_heading_seeds_2026-10-02.md](image-key/t185/REPORT_T185_mt_heading_seeds_2026-10-02.md) |
| 2026-10-02 | T190 | Math and book streams behind a secret rune alphabet | NULL | [REPORT_T190_and_where_to_move_2026-10-02.md](next-move-2026-10-02/REPORT_T190_and_where_to_move_2026-10-02.md) |
| 2026-10-02 | T191 | Meaningful word reorders: keyed columnar, rail fence, double columnar | NULL | [REPORT_T191_meaningful_word_reorders_2026-10-02.md](next-move-2026-10-02/REPORT_T191_meaningful_word_reorders_2026-10-02.md) |
| 2026-10-02 | U-cicadaos-pads-2013-review | 2013 CicadaOS pads through a skip-aware decoder (R10 top priority) - coverage review | NULL |  |
| 2026-10-02 | U-lost-page-web-check | Web check for claims of a lost or missing LP page | NULL | [REPORT_lost_page_claims_2026-10-02.md](web-sweep/lost-page/REPORT_lost_page_claims_2026-10-02.md) |
| 2026-10-02 | U-r10-handoff-review | Review of the user's R10 handoff | NULL |  |
| 2026-10-03 | T192 | Style drift: is there a real text behind LP2's words? | FACT | [RETHINK_where_to_search_2026-10-03.md](rethink-2026-10-03/RETHINK_where_to_search_2026-10-03.md) |
| 2026-10-03 | T193 | Shuffle all words then encrypt with one seeded generator | NOT_RUN |  |
| 2026-10-03 | T194 | Two key draws per rune (per-rune affine) from a book-seeded generator | NOT_RUN |  |
| 2026-10-03 | T200 | Python 3 MT, all 32-bit seeds, coin drawn every loop test (cm3), page 0 | NULL | [result.json](lab-architecture/tests/T200/result.json) |
| 2026-10-03 | T201 | Held Cicada files as a pad starting at any LP2 rune | NULL | [result.json](lab-architecture/tests/T201/result.json) |
| 2026-10-03 | T202 | Math key streams with a multiplier (k = a*term + b) from any term at any rune, with the skip rule | NULL | [result.json](lab-architecture/tests/T202/result.json) |
| 2026-10-03 | T210 | Key stretch reused once under skip-rule drift (local alignment) | PARTIAL | [result.json](lab-architecture/tests/T210/result.json) |
| 2026-10-03 | T211 | Math key streams from any term at any rune, with the skip rule (local alignment) | NULL | [result.json](lab-architecture/tests/T211/result.json) |
| 2026-10-04 | T203 | The solved book (LP1 ciphertext, key stream, plaintext) as the key from any point, k = a*x + b, skip rule | NULL | [result.json](lab-architecture/tests/T203/result.json) |
| 2026-10-04 | T204 | Own assumptions on how the skip rule and key were made, decided key-free from LP2 itself | NULL | [test.py](lab-architecture/tests/T204/test.py) |
| 2026-10-04 | T205 | Whole key from a decimal digit stream, skip coin = next digit (own assumption from the 0.2 escape rate) | NULL | [result.json](lab-architecture/tests/T205/result.json) |
| 2026-10-04 | T206 | Whole key from a hex digit stream, skip coin = next hex digit (own assumption from the 0.19 escape rate) | NULL | [result.json](lab-architecture/tests/T206/result.json) |
| 2026-10-04 | T207 | Own assumptions on how doubled runes were avoided (filler rune, letter swap, card deck) and encryption order | PARTIAL | [test.py](lab-architecture/tests/T207/test.py) |
| 2026-10-04 | T208 | Hash chains of every book phrase as hex-digit key and coin (own assumption, completes T206) | NULL | [result.json](lab-architecture/tests/T208/result.json) |
| 2026-10-04 | T209 | Each word keyed by the hash of the previous plaintext word (own assumption, plaintext-feedback hash key) | NULL | [prereg.md](lab-architecture/tests/T209/prereg.md) |
| 2026-10-04 | T220 | The book chains itself: each page/section keyed by a hash of what comes right before it (own assumption) | NULL | [prereg.md](lab-architecture/tests/T220/prereg.md) |
| 2026-10-04 | T221 | Each red heading is the password of the text under it (own assumption) | NULL | [test.py](lab-architecture/tests/T221/test.py) |
| 2026-10-04 | T222 | Same key pattern restarted at every word with a per-word offset (own assumption from the in-word lag-5 residue) | NULL | [test.py](lab-architecture/tests/T222/test.py) |
| 2026-10-04 | T223 | Each picture stage restarts the same key at its red drop cap (own assumption from the drop-cap/picture alignment) | NULL | [test.py](lab-architecture/tests/T223/test.py) |
| 2026-10-04 | T224 | Shared key restarted at each drop cap, shifted by stage index or by the drop-cap rune (own assumption) | NULL | [test.py](lab-architecture/tests/T224/test.py) |
| 2026-10-04 | T225 | LP2 keyed by its own printed runes from elsewhere in LP2 (own assumption) | NULL | [test.py](lab-architecture/tests/T225/test.py) |
| 2026-10-04 | T226 | Cicada's own random-looking published bytes are the pad (own assumption) | NULL | [test.py](lab-architecture/tests/T226/test.py) |
| 2026-10-04 | T227 | R8 same-split 5-gram repeats are two spots read with the same key stretch (own assumption) | NULL | [test.py](lab-architecture/tests/T227/test.py) |
| 2026-10-04 | T228 | Balanced key (shuffled 29-card deck, or no-repeat key) explains the T222 flatness (own assumption) | NULL | [test.py](lab-architecture/tests/T228/test.py) |
| 2026-10-04 | T229 | Diagnosis of the T222 flatness: plain dispersion of ciphertext differences (key-free) | NULL | [test.py](lab-architecture/tests/T229/test.py) |
| 2026-10-04 | T230 | Key is a two-tap additive recurrence mod 29 (lagged Fibonacci), taps up to 40, under the skip rule (own assumption, gap G7) | NULL | [test.py](lab-architecture/tests/T230/test.py) |
| 2026-10-04 | T231 | LP2 keeps LP1's interrupter convention (plaintext F left unencrypted, key not advanced) (own assumption) | NULL | [result.json](lab-architecture/tests/T231/result.json) |
| 2026-10-04 | T232 | The escape (kept doublet) rate changes by picture stage or page (own assumption: stage-dependent coin) | NULL | [result.json](lab-architecture/tests/T232/result.json) |
| 2026-10-04 | T233 | Official Cicada files new to the project (byte-exact archives) as the pad | NULL | [tier1.py](lab-architecture/tests/T233/tier1.py) |
| 2026-10-04 | T234 | T220 re-run on byte-exact LP page images, and each page image's raw bytes as that page's pad (own assumption) | NULL | [test.py](lab-architecture/tests/T234/test.py) |
| 2026-10-04 | T235 | The 19 questions of Cicada's 2013 fourth onion as LP2 key material (hash of X, and running key) | NULL | [test.py](lab-architecture/tests/T235/test.py) |
| 2026-10-04 | T236 | 27x27 map of LP2 runes 1-729: '2z/3z totient fork' of three-generator motifs (user hand-off) - whole-procedure null | NULL | [prereg.md](lab-architecture/tests/T236/prereg.md) |
| 2026-10-04 | T237 | Position (tabula) key k = R[row] + K[col] on fixed grids: section 1 as 27x27/9x81/81x9, printed lines with shared or per-page column key | NULL | [prereg.md](lab-architecture/tests/T237/prereg.md) |
| 2026-10-04 | T239 | Cyclic reused pad of length P (729, 1024) under the skip rule: HMM-EM decryption attack (power check only) | NULL | [prereg.md](lab-architecture/tests/T239/prereg.md) |
| 2026-10-05 | T238 | One key stream shared by every unit (page, drop-cap section, clause, printed line) with a per-unit shift, under the skip rule: drift-HMM EM decryption attack | NULL | [prereg.md](lab-architecture/tests/T238/prereg.md) |
| 2026-10-05 | T250 | Shared key per page + per-page shift with the plaintext letter law learned (any language / plaintext substitution): power check | NULL | [prereg.md](lab-architecture/tests/T250/prereg.md) |
| 2026-10-05 | T251 | 13 red-drop-cap sections share one key restarted at each drop cap with an arbitrary per-section shift: word-scored depth attack on section heads | NULL | [prereg.md](lab-architecture/tests/T251/prereg.md) |
| 2026-10-05 | T252 | Cyclic pad (P=729) via shared pass heads with unknown starts, word-scored Gibbs: power check | NULL | [prereg.md](lab-architecture/tests/T252/prereg.md) |
| 2026-10-05 | T253 | Section 1 as a 27x27 (9x81, 81x9) square: grid key R[row]+K[col] plus a transposed plaintext reading (8 orders) | NULL | [prereg.md](lab-architecture/tests/T253/prereg.md) |
| 2026-10-05 | T254 | Key restarted at each of the 13 LP2 picture-run starts with any per-run shift: word-scored depth attack on run heads | NULL | [prereg.md](lab-architecture/tests/T254/prereg.md) |
| 2026-10-05 | T255 | Which construction of LP2's visible word layer fits: ordered prose, words shuffled in sentences, in blocks, globally, or random marks | FACT | [T255/](lab-architecture/tests/T255/) |
| 2026-10-05 | T256 | LP2's punctuation layer is real-text punctuation: double quotes sit beside clause marks | FACT | [result_quotes.json](lab-architecture/tests/T256/result_quotes.json) |
| 2026-10-05 | T257 | Does any part of LP2 read like ordered prose? Per-segment A vs shuffled likelihood ratio | NULL | [result_sections.json](lab-architecture/tests/T257/result_sections.json) |
| 2026-10-05 | T258 | LP2's 4 apostrophes all sit one rune before a word end: word breaks are real word boundaries, not decoys | FACT | [result.json](lab-architecture/tests/T258/result.json) |
| 2026-10-05 | T259 | Were LP2's real words reordered by a whole-book columnar transposition (2-60 columns)? | NULL | [result.json](lab-architecture/tests/T259/result.json) |
| 2026-10-05 | T260 | One key restarted at the 9 LP2 red-opening pages (and with run 8 split at page 68), any per-run shift: word-scored depth attack | NULL | [T260/](lab-architecture/tests/T260/) |
| 2026-10-05 | T261 | Do LP2's cipher statistics change at the 9 red-opening pages? | NULL | [result.json](lab-architecture/tests/T261/result.json) |
| 2026-10-05 | T262 | Red-opening rule: in the solved book every cipher run starts on a page whose first line is red | FACT | [REPORT_red_opening_rule_2026-10-05.md](solved-template/REPORT_red_opening_rule_2026-10-05.md) |
| 2026-10-05 | T263 | Could a deterministic in-sentence word sort (alphabetical, gematria, letter value) explain LP2's lost word order? | NULL | [result.json](lab-architecture/tests/T263/result.json) |
| 2026-10-05 | T264 | Does any local word order survive in LP2? Repeated word-length n-grams vs shuffles | NULL | [result.json](lab-architecture/tests/T264/result.json) |
| 2026-10-05 | T265 | Were LP2's words shuffled inside each sentence or across the whole book? | PARTIAL | [result.json](lab-architecture/tests/T265/result.json) |
| 2026-10-12 | T266 | Is each LP2 sentence a shuffled sentence (same bag of word lengths) from some Gutenberg book? | NULL | [T266/](lab-architecture/tests/T266/) |
| 2026-10-12 | T267 | Do the lab's decoders cover the skip_by_two loop (a discard burns two key values)? | FACT | [T267/](lab-architecture/tests/T267/) |
| 2026-10-12 | T270 | Does LP2's sequence of sentence sizes (words per sentence) occur in any Gutenberg book? | NULL | [result.json](lab-architecture/tests/T270/result.json) |
| 2026-10-12 | T271 | Was LP2's word shuffle done inside each red-opening run, or across the whole book? | NULL | [result.json](lab-architecture/tests/T271/result.json) |
| 2026-10-12 | T272 | Is LP2's slightly too-even word-length mix the trace of a systematic reorder (columnar, decimation)? | NULL | [result.json](lab-architecture/tests/T272/result.json) |
| 2026-10-12 | T273 | Were LP2's red headings left out of the word shuffle (heading-like word lengths)? | NULL |  |
| 2026-10-12 | T274 | Where are words split across lines: at syllables (typesetter saw the plaintext) or anywhere? | NULL |  |
| 2026-10-12 | T275 | Were the 9 red-opening runs cut to designed word counts? | NULL | [result.json](lab-architecture/tests/T275/result.json) |
| 2026-10-12 | T276 | Red-opening pages and red headings sit on sentence boundaries; headings are their own short sentences | FACT | [result.json](lab-architecture/tests/T275/result.json) |
| 2026-10-12 | T277 | Did the shuffle leave sentence-first words or quoted words in place (anchors)? | NULL | [result.json](lab-architecture/tests/T277/result.json) |
| 2026-10-12 | T278 | Were the sentences reordered too (consecutive sentence sizes)? | NULL | [T278/](lab-architecture/tests/T278/) |
| 2026-10-13 | T280 | Linked shuffle: does each word's successor sit at a rule-set far place? | NULL | [result.json](lab-architecture/tests/T280/result.json) |
| 2026-10-13 | T281 | Two-step shuffle chains on the real LP2 | NULL | [T281/](lab-architecture/tests/T281/) |
| 2026-10-13 | T282 | Sacred-parameter shuffle chains of up to 3 steps | NULL | [T282/](lab-architecture/tests/T282/) |
| 2026-10-14 | T283 | Sentence frames from above: sizes, ticks, headings; whose writing | FACT | [T283/](lab-architecture/tests/T283/) |
| 2026-10-14 | T284 | Do specific words stand in for commas? Word-length surplus check | NULL | [result.json](lab-architecture/tests/T284/result.json) |
| 2026-10-14 | T285 | Why LP2 has too few 2-rune words: deleted words or joined words? | PARTIAL | [short_result.json](lab-architecture/tests/T284/short_result.json) |
| 2026-10-14 | T286 | LP2 openings from above: the nine section starts, commas, numeral 7 and list on one map | FACT | [openings_map.md](lab-architecture/tests/T286/openings_map.md) |
| 2026-10-15 | T287 | Route-dependent frequency view of LP2 (8 page routes + 2D offset map) | NULL |  |
| 2026-10-15 | T288 | 2D FFT of LP2 page images and traced drawings | NULL |  |
| 2026-10-15 | T289 | LP2's explicit numbers used as drawing instructions | NULL |  |
| 2026-10-15 | T290 | Red ink layer of LP2 mapped in RGB | STRUCTURE | [REPORT.md](lab-architecture/tests/T290/REPORT.md) |
| 2026-10-15 | T291 | What sets section junctions 2/3 and 8/9 apart | STRUCTURE |  |
| 2026-10-15 | T292 | Red layer on the solved LP1 pages read through plaintext, matched to LP2 | STRUCTURE |  |
| 2026-10-15 | T293 | LP2 number material as its own layer | STRUCTURE |  |
| 2026-10-15 | T294 | LP2 halves A (img 17-44) and B (45-72) element by element | STRUCTURE |  |
| 2026-10-15 | T295 | LP2 pictures as a layer, against red layer, number pairs, section kinds | STRUCTURE |  |
| 2026-10-15 | T296 | What unframed sections 4 and 6 share | STRUCTURE |  |
| 2026-10-15 | T297 | Page fill: lines per page against the layout | NULL |  |
| 2026-10-15 | T298 | Red closing lines of LP2 vs LP1 red lines: word-length shapes | NULL |  |
| 2026-10-15 | T299 | Five seconds-long lead checks L1-L5 from the layer map (Everything connected thread) | PARTIAL |  |
| 2026-10-15 | T300 | Ornament grammar: dot counts and shapes, LP2 vs solved LP1 template | STRUCTURE |  |
| 2026-10-15 | T301 | Solved end pages (AN END, PARABLE) ornaments; 10-dot pair LP1 vs LP2 | STRUCTURE |  |
| 2026-10-15 | T302 | AN END and PARABLE pages read in LP2 layout grammar | STRUCTURE |  |
| 2026-10-15 | T303 | LP2 frame rules on AN END and PARABLE plaintext | STRUCTURE |  |
| 2026-10-15 | T304 | Five-dot marks and 13-dot grid variant checked by eye | NULL |  |
| 2026-10-15 | T305 | Number blocks end without an ornament (LP1, end pages, LP2) | STRUCTURE |  |
| 2026-10-15 | T306 | How AN END and PARABLE were enciphered vs LP2 skip rule | FACT |  |
| 2026-10-15 | T307 | PARABLE insect vs LP2 closing cicadas | NULL |  |
| 2026-10-15 | T308 | Drawing motifs by section kind | STRUCTURE |  |
| 2026-10-15 | T309 | Large round dot groups across all page images | STRUCTURE |  |
| 2026-10-15 | T310 | Plain-section insects in reading order | STRUCTURE |  |
| 2026-10-15 | T311 | Dot figures exact positions and flips | STRUCTURE |  |
| 2026-10-15 | T312 | Drawing key points as pointers into the text grid | NULL | [T312/](lab-architecture/tests/T312/) |
| 2026-10-15 | T313 | Altered first-of-run art copies (img 17, 20, 25, 42) | NULL | [T313/](lab-architecture/tests/T313/) |
| 2026-10-15 | T314 | Drawing part counts and ink tones | NULL | [T314/](lab-architecture/tests/T314/) |
| 2026-10-15 | T315 | Drawing shapes as simple functions | NULL | [T315/](lab-architecture/tests/T315/) |
| 2026-10-15 | T316 | Drawing proportions and mirror axes | STRUCTURE | [T316/](lab-architecture/tests/T316/) |
| 2026-10-17 | SG1 | Classic sacred-geometry figures in page layout and drawings | NULL | [REPORT_SG1_2026-10-17.md](sacred-geometry/REPORT_SG1_2026-10-17.md) |
| 2026-10-17 | SG2 | Ornament column grammar | STRUCTURE | [REPORT_SG2_2026-10-17.md](sacred-geometry/REPORT_SG2_2026-10-17.md) |
| 2026-10-19 | T317 | Picture placement in unframed sections 4 and 6 | PARTIAL |  |
| 2026-10-19 | T318 | Rune centres on a lattice | NULL | [T318/](lab-architecture/tests/T318/) |
| 2026-10-19 | T319 | Section first/last pages as layout templates | STRUCTURE | [T319/](lab-architecture/tests/T319/) |
| 2026-10-19 | T320 | 244 px as a vertical layout unit | STRUCTURE |  |
| 2026-10-19 | T321 | LP1 openings as layout template | NULL |  |
| 2026-10-19 | T322 | Text amount on T319 layout-matched pages | NULL |  |
| 2026-10-19 | T323 | LP2 layout rule set applied to every page | STRUCTURE | [LAYOUT_RULES_2026-10-19.md](lab-architecture/LAYOUT_RULES_2026-10-19.md) |
| 2026-10-19 | T324 | The six T323 layout exceptions in detail | STRUCTURE | [T324/](lab-architecture/tests/T324/) |
| 2026-10-19 | T325 | Lag-5 echo and half-A word-length lag 12 vs layout units | NULL | [T325/](lab-architecture/tests/T325/) |
| 2026-10-19 | ISO1 | ISO patterns (observation) | NULL | [ISO_PATTERNS_2026-10-19.md](cicada-official/ISO_PATTERNS_2026-10-19.md) |
| 2026-10-19 | LR2-1 | Leads round 2: reversal | NULL | [LEADS_round2_2026-10-19.md](connected/LEADS_round2_2026-10-19.md) |
| 2026-10-19 | LR2-2 | Leads round 2 follow-up: base-60 block vs img 32 block | NULL | [LEADS_round2_2026-10-19.md](connected/LEADS_round2_2026-10-19.md) |
| 2026-10-20 | T326 | Short-word deficit: location and mechanism | NULL | [T326/](lab-architecture/tests/T326/) |
| 2026-10-20 | T327 | In-word lag-5 echo: every instance, shared traits, operation check | PARTIAL | [T327/](lab-architecture/tests/T327/) |
| 2026-10-20 | T328 | Lag 5/6 in-word pattern by word length, start position and half | PARTIAL |  |
| 2026-10-20 | T330 | Odd vs even sections in the text | NULL | [T330/](lab-architecture/tests/T330/) |
| 2026-10-20 | T331 | Where the s3/s4 word-start lag-5 pairs sit; first=last rune words | NULL |  |
| 2026-10-20 | T332 | Copies and mirrors in the word-length sequence | CHANCE | [T332/](lab-architecture/tests/T332/) |
| 2026-10-20 | T333 | Clause word counts per section | NULL |  |
| 2026-10-20 | T334 | Lines per page and line edges | NULL |  |
| 2026-10-20 | T335 | Word dots as pixels | NULL | [T335/](lab-architecture/tests/T335/) |
| 2026-10-20 | T336 | Words cut at line ends | FACT | [T336/](lab-architecture/tests/T336/) |
| 2026-10-20 | T337 | Where the word-length lag-12 pattern switches off | RETRACTED | [T337/](lab-architecture/tests/T337/) |
| 2026-10-20 | T338 | Word-length palindrome at the book middle | CHANCE |  |
| 2026-10-20 | T339 | Text measures by drawing group | NULL | [T339/](lab-architecture/tests/T339/) |
| 2026-10-20 | T340 | Word-length lag profile 1-40 per group | STRUCTURE |  |
| 2026-10-20 | T341 | Step 12 by section; change point vs section-order shuffles | EXPLAINED |  |
| 2026-10-20 | T342 | What drives step 12 in s1-s6 | STRUCTURE | [T342/](lab-architecture/tests/T342/) |
| 2026-10-20 | T343 | A 12-word grid column? | NULL |  |
| 2026-10-20 | T344 | Long-word pairs at lags 1-60 | NULL |  |
| 2026-10-20 | T345 | Step 12 around the red titles | PARTIAL | [T345/](lab-architecture/tests/T345/) |
| 2026-10-20 | T346 | Grey ink in RGB on all LP2 pages | FACT | [T346/](lab-architecture/tests/T346/) |
| 2026-10-20 | T347 | Grey sits on section last pages | FACT |  |
| 2026-10-20 | T348 | Do step-12 pairs line up on the page? | NULL |  |
| 2026-10-20 | T349 | Exact scale between the two grey trees | NULL | [T349/](lab-architecture/tests/T349/) |
| 2026-10-20 | T350 | Section last pages as one chain of operations | STRUCTURE |  |
| 2026-10-20 | T351 | Hotspot overlay of special pages | EXPLAINED | [T351/](lab-architecture/tests/T351/) |
| 2026-10-20 | T352 | Why s4 and s6 have no frames | STRUCTURE |  |
| 2026-10-20 | T353 | Exact deviations of img 17, 31, 56 | NULL |  |
| 2026-10-20 | ISO2 | Byte pattern search through DATA/560.13 | NULL |  |
| 2026-10-20 | ISO3 | Boot image vs stock TinyCore byte match | FACT |  |
| 2026-10-20 | ISO4 | Disc vs stock TinyCore 4.7.7 (section 12) | FACT | [ISO_PATTERNS_2026-10-19.md](cicada-official/ISO_PATTERNS_2026-10-19.md) |
| 2026-10-20 | ISO5 | Primes across all official Cicada material 2012-2017 (section 13) | STRUCTURE | [ISO_PATTERNS_2026-10-19.md](cicada-official/ISO_PATTERNS_2026-10-19.md) |
| 2026-10-20 | ISO6 | Correction: 560.13/560.17 used by the 2013 phone stage (13.6) | FACT | [ISO_PATTERNS_2026-10-19.md](cicada-official/ISO_PATTERNS_2026-10-19.md) |
| 2026-10-20 | OV-C10 | Systematic layout matching over all 15 contiguous splits | STRUCTURE | [OVERNIGHT_2026-10-20.md](connected/OVERNIGHT_2026-10-20.md) |
| 2026-10-20 | OV-C1a | Comma rule on LP1 (template) | STRUCTURE | [OVERNIGHT_2026-10-20.md](connected/OVERNIGHT_2026-10-20.md) |
| 2026-10-20 | OV-C1b | Red title then long sentence on LP1 | STRUCTURE | [OVERNIGHT_2026-10-20.md](connected/OVERNIGHT_2026-10-20.md) |
| 2026-10-20 | OV-C1c | Old curiosities with the s6 cut | NULL | [OVERNIGHT_2026-10-20.md](connected/OVERNIGHT_2026-10-20.md) |
| 2026-10-20 | OV-C2a | 10-dot ornament identical in both books | FACT | [OVERNIGHT_2026-10-20.md](connected/OVERNIGHT_2026-10-20.md) |
| 2026-10-20 | OV-C2b | LP1 five-dot mark on ornament columns | CHANCE | [OVERNIGHT_2026-10-20.md](connected/OVERNIGHT_2026-10-20.md) |
| 2026-10-20 | OV-C3 | Layout templates cross groups, figure operations stay inside (first pass) | RETRACTED | [OVERNIGHT_2026-10-20.md](connected/OVERNIGHT_2026-10-20.md) |
| 2026-10-20 | OV-C4 | LP1 layout/drawing split (template) | STRUCTURE | [OVERNIGHT_2026-10-20.md](connected/OVERNIGHT_2026-10-20.md) |
| 2026-10-20 | OV-C5 | End pages draw on both groups | STRUCTURE | [OVERNIGHT_2026-10-20.md](connected/OVERNIGHT_2026-10-20.md) |
| 2026-10-20 | OV-C6 | Rune midpoint and the s6 switch | FACT | [OVERNIGHT_2026-10-20.md](connected/OVERNIGHT_2026-10-20.md) |
| 2026-10-20 | OV-C7 | Insects climb the page in G1 | EXPLAINED | [OVERNIGHT_2026-10-20.md](connected/OVERNIGHT_2026-10-20.md) |
| 2026-10-20 | OV-C8a | Frames vs text column; why s4/s6 unframed | NULL | [OVERNIGHT_2026-10-20.md](connected/OVERNIGHT_2026-10-20.md) |
| 2026-10-20 | OV-C8bc | Symmetric operations keep the page centre | PARTIAL | [OVERNIGHT_2026-10-20.md](connected/OVERNIGHT_2026-10-20.md) |
| 2026-10-20 | OV-C9a | 10 named layout templates all cross groups | RETRACTED | [OVERNIGHT_2026-10-20.md](connected/OVERNIGHT_2026-10-20.md) |
| 2026-10-20 | OV-C9b | Reflection axes per group | RETRACTED | [OVERNIGHT_2026-10-20.md](connected/OVERNIGHT_2026-10-20.md) |
| 2026-10-20 | PRIMES1 | Primes across the whole work (map + LP2 gap leads) | NULL | [PRIMES_map_2026-10-19.md](connected/PRIMES_map_2026-10-19.md) |
| 2026-10-20 | SG3 | Transform graph batch 1: new drawing transforms | STRUCTURE | [TRANSFORM_GRAPH_2026-10-20.md](sacred-geometry/TRANSFORM_GRAPH_2026-10-20.md) |
| 2026-10-20 | ST1 | Centre-out / ends-in word orders; mirror about the book centre; middle; prime counts | NULL | [STATEMENTS_as_lenses_2026-10-20.md](solved-template/statements/STATEMENTS_as_lenses_2026-10-20.md) |
| 2026-10-20 | ST2 | Circumference, the I, instar heights, unenciphered material | NULL | [STATEMENTS_as_lenses_2026-10-20.md](solved-template/statements/STATEMENTS_as_lenses_2026-10-20.md) |
| 2026-10-20 | ST3 | Where LP1 names its methods; end pages echo WELCOME | STRUCTURE | [STATEMENTS_as_lenses_2026-10-20.md](solved-template/statements/STATEMENTS_as_lenses_2026-10-20.md) |
| 2026-10-20 | ST4 | Prime sentence sizes; centred lines | PARTIAL | [STATEMENTS_as_lenses_2026-10-20.md](solved-template/statements/STATEMENTS_as_lenses_2026-10-20.md) |
| 2026-10-20 | ST5 | "AN INSTRUCTION" lens on sentence lengths | NULL | [STATEMENTS_as_lenses_2026-10-20.md](solved-template/statements/STATEMENTS_as_lenses_2026-10-20.md) |
| 2026-10-29 | T354 | In-word lag-5 echo vs shifted word boundaries | STRUCTURE | [T354/](lab-architecture/tests/T354/) |
| 2026-10-29 | T355 | LP1 control for the boundary-shift test, per method | NULL | [T355/](lab-architecture/tests/T355/) |

## 2026-11

| Date | Id | Test | Result | Report |
|---|---|---|---|---|
| 2026-11-10 | T356 | Where the escaped doublets sit | NULL | [T356/](lab-architecture/tests/T356/) |
| 2026-11-10 | T357 | Doublet leak condition sweep | NULL | [T357/](lab-architecture/tests/T357/) |
| 2026-11-10 | T358 | Lag-5 anatomy: full in-word difference table | PARTIAL | [T358/](lab-architecture/tests/T358/) |
| 2026-11-10 | T359 | Reach of the word scramble (quotes, commas, list items, titles, sentences, paragraphs, sections) | NULL | [T359/](lab-architecture/tests/T359/) |
| 2026-11-10 | T360 | Distance-5 equal excess vs difference-19 shortfall: same words or sections? | NULL | [T360/](lab-architecture/tests/T360/) |
| 2026-11-10 | T361 | Equal to the rune two back, book-wide and at the 86 leaks | NULL |  |
| 2026-11-11 | T362 | Doublet leaks by word place vs LP1 plaintext doubling | NULL |  |
| 2026-11-11 | T363 | Lag-5 echo pairs by word length, word place, line place | PARTIAL |  |
| 2026-11-11 | T364 | img 43 and 56: filled to the brim? | FACT |  |
| 2026-11-11 | T365 | 541 and 19 as LP2 positions (pre-registered list) | NULL |  |
| 2026-11-11 | T366 | Lag-5 echo across line breaks: tied to real breaks? | PARTIAL | [T366/](lab-architecture/tests/T366/) |
| 2026-11-11 | T367 | Rune deletion as the cause of the lag-5 echo (LP1 plaintext stand-in) | NULL | [T367/](lab-architecture/tests/T367/) |
| 2026-11-11 | T368 | Odd-section exceptions: what each is, shared property? | NULL | [T368/](lab-architecture/tests/T368/) |
| 2026-11-11 | T369 | Anatomy of the line-break tie (in-word vs any, columns, 2D grid) | PARTIAL | [T369/](lab-architecture/tests/T369/) |
| 2026-11-11 | T370 | Section-table column agreement: s5/s6-line pairing vs all pairings | NULL | [T370/](lab-architecture/tests/T370/) |
| 2026-11-11 | T371 | s9 vines vs s8 run (2014.tar pixels) | FACT | [T371/](lab-architecture/tests/T371/) |
| 2026-11-11 | T372 | Fair test of the s5 mirror pairing (pre-registered coding) | PARTIAL | [T372/](lab-architecture/tests/T372/) |
| 2026-11-11 | T373 | Step-12 fingerprint vs word-dealing procedures (LP1 plaintext stand-in) | PARTIAL | [T373/](lab-architecture/tests/T373/) |
| 2026-11-11 | T374 | Fixed reorder inside 12-word blocks as the s1-s6 word-order rule | PARTIAL | [T374/](lab-architecture/tests/T374/) |
| 2026-11-11 | T375 | Power: recover a planted fixed 12-block reorder from word lengths | NULL | [T375/](lab-architecture/tests/T375/) |
| 2026-11-11 | T376 | Sentence ends and commas mod 12 words, s1-s6 vs s7-s9 | NULL | [T376/](lab-architecture/tests/T376/) |
| 2026-11-11 | T377 | Scramble evidence split by group s1-s6 vs s7-s9 | NULL | [T377/](lab-architecture/tests/T377/) |
| 2026-11-11 | T378 | Words per sentence: LP2 groups vs LP1 as is and fixed-12-reordered | NULL | [T378/](lab-architecture/tests/T378/) |
| 2026-11-11 | T379 | Where step 12 lives in LP1 plaintext | PARTIAL | [T379/](lab-architecture/tests/T379/) |
| 2026-11-11 | T380 | Step 12 in Cicadas own signed messages; LP1 clause cadence | PARTIAL | [T380/](lab-architecture/tests/T380/) |
| 2026-11-11 | T381 | LP1 step 12 up close: pairs, residue, every-12th rows, layout | NULL | [T381/](lab-architecture/tests/T381/) |
| 2026-11-11 | T382 | Apostrophes vs quote spans (distance in words) | NULL | [T382/](lab-architecture/tests/T382/) |

## undated

| Date | Id | Test | Result | Report |
|---|---|---|---|---|
| undated | M-B13 | Keys as word-length skeleton (quoted or repeated passage) | NULL |  |
| undated | M-B3 | Prime/totient streams from section starts (direct subtraction) | NULL |  |
| undated | M-B5 | Natural-language running key, any text (IoC argument) | NULL |  |
| undated | M-B6 | Progressive (cumulative) text key | NULL |  |
| undated | M-F1 | PDD153 key PDTH is special | CHANCE |  |
| undated | M-F10 | Mayfly and cuneiform sets share phi = 384 -> PDD78 | CHANCE |  |
| undated | M-F15 | I+NG spelling tuned for primes | RETRACTED |  |
| undated | M-F16 | Page-level gematria sums of lines/pages as primes (unsolved) | NULL |  |
| undated | M-F17 | Border circles as a page-varying stream | FACT |  |
| undated | M-F18 | Tree raster (p32, p55) as a convolution kernel | NULL |  |
| undated | M-F19 | Numbered list 1-5 (p51-53) as a 'WE...' crib | NULL |  |
| undated | M-F2 | PDD153 pointer-graph shape | CHANCE |  |
| undated | M-F3 | Page self-addresses, seams, Moebius endpoints | CHANCE |  |
| undated | M-F4 | Named-state landings and chains with P/M/T steps | CHANCE |  |
| undated | M-F5 | IACS -> WRONG on p39 | CHANCE |  |
| undated | M-F6 | Wulfic p18/p19 hill-climbed keys | OVERFIT |  |
| undated | M-F7 | p15 grid readings (grey 3299, READ ROAD, LEFT/40) | CHANCE |  |
| undated | M-F8 | p53 red partition fingerprints | CHANCE |  |
| undated | M-F9 | Five-dot clause fold, LEFT pair, bookend 1021 | CHANCE |  |
| undated | M-H2 | Transposition after the doublet filter (vertical neighbours) | NULL |  |
| undated | M-J16 | PGP signature timestamps as numbers | NULL |  |
| undated | M-J17 | TheronEagle word-length repeat [6,7,6,3,6,4,3,3] | NULL |  |
| undated | M-J18 | pp49-51 base-60 payload | NULL |  |

## 2026-11 and 2026-12 (after the registry, from report folders)

Test ids from T399 on were claimed by more than one thread on 8 Dec, so the same number can name two tests; the folder tells them apart.

| Date | Id | Test | Result | Report |
|---|---|---|---|---|
| 2026-11-27 | T-RH | Riemann objects (pi, li, R, psi, theta, mu, Mertens, zeta zeros) on LP printed numbers | NULL | [REPORT_2026-11-27.md](riemann-check/REPORT_2026-11-27.md) |
| 2026-11-28 | T383 | Hermetic texts (Kybalion, Corpus Hermeticum, Pymander, Book of the Law, Emerald Tablet): word-length step 12 | NULL | [T383/](lab-architecture/tests/T383/) |
| 2026-12-02 | T384 | Cicada official audio files: structure | NULL | [REPORT_T384_audio_2026-12-02.md](audio-structure/REPORT_T384_audio_2026-12-02.md) |
| 2026-12-02 | T385 | Audio waveforms | NULL | [REPORT_T385_wave_2026-12-02.md](audio-structure/REPORT_T385_wave_2026-12-02.md) |
| 2026-12-02 | T386 | Audio melody | NULL | [REPORT_T386_melody_2026-12-02.md](audio-structure/REPORT_T386_melody_2026-12-02.md) |
| 2026-12-04 | T387 | LP numbers as elliptic-curve parameters | NULL | [REPORT_T387_elliptic_2026-12-04.md](elliptic-check/REPORT_T387_elliptic_2026-12-04.md) |
| 2026-12-04 | T388 | "LP as fabric": 59 weave orders on s1-s6 | NULL | [REPORT_T388_fabric_2026-12-04.md](fabric-check/REPORT_T388_fabric_2026-12-04.md) |
| 2026-12-04 | - | Affine in-word lag-6 relation | PARTIAL | [REPORT_lag6_affine_2026-12-04.md](lag6-affine/REPORT_lag6_affine_2026-12-04.md) |
| 2026-12-04 | - | Prior public key searches (PHP/glibc/MSVC seeds) | review | [PRIOR_PUBLIC_KEY_SEARCHES_2026-12-04.md](prior-searches/PRIOR_PUBLIC_KEY_SEARCHES_2026-12-04.md) |
| 2026-12-04 | - | Review of the user's research archive | review | [ARCHIVE_2026-12-04_review.md](reviews/ARCHIVE_2026-12-04_review.md) |
| 2026-12-07 | T389 | Dukotah #33: vine flowers (img 57-72) | FACT | [REPORT_T389](dukotah-check/REPORT_T389_vine_flowers_2026-12-07.md) |
| 2026-12-07 | T390 | Doublet gap correlation | PARTIAL (half A only) | [REPORT_T390](dukotah-check/REPORT_T390_doublet_gaps_2026-12-07.md) |
| 2026-12-07 | T391 | Section titles: word 2 longer than word 1 | STRUCTURE | [REPORT_T391](dukotah-check/REPORT_T391_section_openings_2026-12-07.md) |
| 2026-12-08 | T392 | Title short-then-long, measure frozen in advance | STRUCTURE | [REPORT_T392](dukotah-check/REPORT_T392_title_order_2026-12-08.md) |
| 2026-12-08 | T393 | Does the 12-cycle restart at section starts? | PARTIAL | [REPORT_T393](dukotah-check/REPORT_T393_step12_section_grid_2026-12-08.md) |
| 2026-12-08 | T394 | Title phase | see report | [REPORT_T394](dukotah-check/REPORT_T394_title_phase_2026-12-08.md) |
| 2026-12-08 | T395 | s4-s6 second measure | see report | [REPORT_T395](dukotah-check/REPORT_T395_s4s6_second_measure_2026-12-08.md) |
| 2026-12-08 | T396 | Archy import: S rune in lag-5 echoes | NULL (fails halves) | [REPORT_T396](archy-import-review/REPORT_T396_2026-12-08.md) |
| 2026-12-08 | T397 | Dukotah P8 "no structure" vs in-word lag 5 | see report | [archy-import-review/](archy-import-review/) |
| 2026-12-08 | T398 | Occult and cicada/mayfly biology numbers as predictions | NULL | [REPORT_T398](occult-biology/REPORT_T398_2026-12-08.md) |
| 2026-12-08 | T399-T401 | Math coverage grid: run sizes, doublet gaps, opening pages vs number families | NULL | [REPORT_T399-T401](math-coverage/REPORT_T399-T401.md), [grid](math-coverage/COVERAGE_GRID_2026-12-08.md) |
| 2026-12-08 | T402 | Base-60/hex number block as bytes | NULL | [REPORT_T402](math-coverage/REPORT_T402.md) |
| 2026-12-08 | T399-T404 (Dukotah thread) | Joint change point, echo/affine co-location, drift shape, punctuation in marked sections, s9 continuation, lag-6 localisation | see reports | [dukotah-check/](dukotah-check/) |
| 2026-12-08 | T403 | Word-length drift as local-vs-random scramble test | NULL (control fails) | [REPORT](lab-architecture/tests/T403/REPORT.md) |
| 2026-12-08 | T404 | AN END value as reversible encoding (158 decoders) | NULL | [REPORT_T404](anend-reversible/REPORT_T404_2026-12-08.md) |
| 2026-12-08 | - | Last page (PARABLE) and the 2017 "beware false paths" message | see report | [REPORT](last-page-and-message/REPORT_2026-12-08.md) |
| 2026-12-08 | T406-T408 | Five brainstorm angles: doublet constraints, titles, P.S./cookies, 541/19 pointers, death-journey maps | NULL | [brainstorm-five/](brainstorm-five/) |
| 2026-12-08 | T409 | Review of the owner's matrix follow-up bundle: eigenvalues, matrix orders and intertwiners of Cicada's magic squares mod 29 | NULL | [REPORT_T409](matrix-followup/REPORT_T409_2026-12-08.md) |
| 2026-12-15 | T410 | Lag-6 equality shortfall vs affine excess c'=(24-2c): same pairs or relocation? | NULL | [REPORT_T410](lag6-link/REPORT_T410_2026-12-15.md) |
| 2026-12-15 | review | Method review: what to keep, what to change, which results to rerun | REVIEW | [REVIEW_method](method-review/REVIEW_method_2026-12-15.md) |
| 2026-12-15 | T411 | Pipeline null: can T359 tell a fixed 12-block reorder from a book-wide shuffle? | FACT (T359 unpowered: 28/300) | [REPORT](lab-architecture/tests/T411/REPORT.md) |
| 2026-12-15 | T412 | Power of T261/T232 (restarts), T394 (title phase), T278 (sentence order) | FACT (T278 underpowered; restarts untestable) | [REPORT](lab-architecture/tests/T412/REPORT.md) |
| 2026-12-15 | T413 | Section-table zero-exception rules vs chance | CHANCE | [REPORT](lab-architecture/tests/T412/REPORT.md) |
| 2026-12-15 | T414 | s5 mirror vs chance (family of 2 pairings) | PARTIAL (17/1000) | [REPORT](lab-architecture/tests/T412/REPORT.md) |
| 2026-12-30 | T422 | One toy encrypter against all 12 LP2 fingerprints (new standard null: bench/machine.py) | PARTIAL (32-33 of 33 cells; blind to the plaintext) | [REPORT](lab-architecture/tests/T422/REPORT.md) |
| 2026-12-30 | T423 | Leftover weak hints vs the T422 machine | PARTIAL (3 made by the machine, 1 still a hint, 3 not made) | [REPORT](lab-architecture/tests/T423/REPORT.md) |
| 2026-12-30 | T424 | Earlier Cicada puzzles as hints on the encoding (transpositions, bits, prime sums, Atbash, self-key) | NULL (resemblances only) | [REPORT](lab-architecture/tests/T424/REPORT.md) |
| 2026-12-30 | T425 | Drifting redraw rule vs the long stretches without doublets | NULL (mild drift underpowered) | [REPORT](lab-architecture/tests/T425/REPORT.md) |
| 2026-12-30 | T430 | One seeded program behind shuffle and key (T193 preparation, no sweep) | FACT (right seed not recognisable in s7-s9; full sweep not recommended) | [REPORT](lab-architecture/tests/T430/REPORT.md) |
| 2026-12-30 | T426 | LP2's fingerprints in the solved pages | PARTIAL (no redraw in LP1; December fingerprints underpowered) | [REPORT](lab-architecture/tests/T426/REPORT.md) |
| 2026-12-30 | T427 | What decides a word's even/odd class; is the flag needed? | NULL for 8 of 9 predictors; flag not needed, final check is | [REPORT](lab-architecture/tests/T427/REPORT.md) |
| 2026-12-30 | T435 | Closing pictures vs the room left under the text on section last pages | NULL (not fitted; seven cases, a lean) | [REPORT](lab-architecture/tests/T435/REPORT.md) |
| 2026-12-30 | T436 | CicadaSolvers claim: key copied or mirrored from red-heading ends (zones img 17-24, 35-41, 56-57) | NULL (heading ends ordinary; 1,000-rune plants found 10/10) | [REPORT](lab-architecture/tests/T436/REPORT.md) |
| 2026-12-30 | T437 | PDD153 operator on rune differences (index and prime forms) vs all 3-rune keys | NULL | [REPORT](lab-architecture/tests/T436/REPORT.md) |
| 2027-01-01 | T438 | Grand unified theory dimensions and Langlands objects on LP's printed numbers | NULL | [REPORT](gut-check/REPORT_T438-T439_2027-01-01.md) |
| 2027-01-01 | T439 | Multiplicative characters mod 29 on LP2 runes | NULL (lag links on 4% of runes found 20/20; other measures without control) | [REPORT](gut-check/REPORT_T438-T439_2027-01-01.md) |
| 2026-12-31 | T428 | Fewest rules that still fit; can FLAG and KEEP be told apart? | PARTIAL (4-rule version fits; FLAG/KEEP not separable) | [REPORT](lab-architecture/tests/T428/REPORT.md) |
| 2027-01-01 | T429 | Copied from 5 back, or better of two drafts? (closes the machine work) | UNTESTABLE blind; seen count leans to copying | [REPORT](lab-architecture/tests/T429/REPORT.md) |
