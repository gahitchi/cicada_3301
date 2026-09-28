# Every public claim to decode part of the unsolved Liber Primus, and what testing it found (2026-09-30)

Thread "full scrape of the internet", follow-up asked by the user on 2026-09-30: "sweep the internet for every possible theory on how to decode some parts … not the solution to everything, but the solution to some parts."

**Sources.** 49 claims from the web (`web/claims.jsonl`, W-001…W-049), 63 from the project's local corpus (`corpus/claims.jsonl`, K-001…K-063: boards.net and wiki captures, IRC, reddit dump, research repos), plus the claims already logged by the web sweep lanes (`../*/findings.md`) and the ones closed earlier in `research-map/` and `community-retry/`. After merging duplicates: **about 85 distinct claims**. 30 of them survive only as a reddit title (body removed by moderators, no comments) and cannot be tested.

**How claims were tested.** Each testable claim was run on exactly the span it names, with the key and operation it states, using the rune values from `atomic/runes.csv` (community "N.jpg" = LP2 page N = atomic image N+17). Output was scored by letter trigram models for English spelled letter by letter, English in the book's own spelling (TH, EO, NG, OE, AE, IA, EA as single runes), Old English (both spellings) and Latin (`scripts/pclib.py`, `score_multi`: 0 = random runes, 1 = ordinary text), following the Mathematical analysis thread's note that the letter-only detector misses book-spelled and Old English decodes. Every test has a null (shuffled page, random keys of the same length and alphabet, or random blocks) and, where a search was involved, a positive control. Scripts are in `scripts/`, outputs in `results/`.

**Bottom line.** No claim decodes any part of an unsolved page. Every claim that states its method fails on its own span. The failures fall into four groups:
- the key was computed from the guessed word, so the "decode" is the guess;
- a free choice made after looking (key length, block split, rotation, reading path) buys the fragments, and the same choice on shuffled runes buys as many;
- the stated operation cannot produce the claimed text;
- nothing was specified.

None of the 12 keys and keywords named in claims beats random keys on any page start, in any of the five language models.

---

## 1. Claims tested here

| # | Claim (who, when) | Part claimed | Test | Result | Verdict |
|---|---|---|---|---|---|
| 1 | "YOURSELF" (wetsand, boards.net 2016; W-001, K-001) | p0, first red word ᛋᚻᛖᚩᚷᛗᛡᚠ | The shifts 18,5,17,28,20,1,7,0 are exactly cipher − YOURSELF. Searched all 340,691 OEIS sequences mod 29 for that run (three sign/offset forms); control: the AN END key is found (12 sequences incl. A006093) | 0 hits (2.4 × 10⁻⁵ expected by chance) | **Tautological**: the key is the guess; no sequence produces it. `t_crib_keys_in_oeis` |
| 2 | "THINGS TO E… THIS KING" (Doro 2016; W-002, K-002) | p0 red runes, blocks 5/3/5, shifts −13,+13,−3,+13,−13 | Arithmetic reproduced: TH NG S T OE / TH I S C NG. "THINGS" needs an I that is not there; C is not K. Over all 1,024 keys in {±3,±13}⁵, none makes both blocks start with an English word; random block pairs manage it 0.4% of the time | Fails its own reading | **Misread**. `t_small_claims` |
| 3 | "DARWIN THE DIABLO" (Birdie 2016; W-005, K-003) | p0 red runes, Vigenère INTUS then "mirror" then "counting down" | Step 1 reproduces the posted row (C EA TH TH L N E P X J H…); step 2 (reverse gematria) gives D F Y Y H M I S X B L T I; step 3 is undefined and is where the words appear. INTUS as a key on every page start: rank 88/300 (letter model), 177/200 (all models) | Nothing after step 2 | **Unspecified final step, overfit**. `t_small_claims`, `t_keywords` |
| 4 | "C(K)NOW" (mavicmed 2020; R-046, K-018) | p15 red heading ᚠᚢᛚᛗ, key 24,21,17,12 (steps 3,4,5) | The same law continued (k = 27 − T(i+2)) over the heading and the next 190 runes | Noise after rune 4 | **Overfit** (4 runes fitted by a 3-parameter law). digest §2 |
| 5 | "IT'S" (Tweqx / anonymous wiki; W-003, K-013, K-016) | p35 apostrophe word ᛈᛖ'ᛏ, shifts 3,2,1 | Chance that one of 5 contractions × 2 signs gives a ±1 progression on a random 3-rune word: 2.3%. Continuing the progression 15…−11 across the neighbouring runes gives N R E H X A G T AE F TH [ITS] J S D D L M N R F N P H | P 0.023 and does not extend | **Chance-level crib** (logged as residue, see §4). `t_small_claims` |
| 6 | Harmonic key 2422826321411203 and its mirror: "TRUTH IS INSIDE" p33, "DIVINITY" p40, "HI" p1 (anonymous wiki 2026, AI-written; W-006, K-019) | p33, p40, p1, p20 | Key applied both signs, both orders, at the stated pages: no English anywhere (printed in results). As a key at every page start vs 150 random 16-digit keys | rank 80/150; mirror 127/150 | **False**: the stated outputs do not appear. `t_small_claims`, `t_numeric_keys` |
| 7 | Hill-climbed long keys: p0 key length 113 ("FLETH, HATHEN, THEON, DOETH", Old English), also 59, 83, 92; p2 key length 43 ("THE I IS I SAME AS THAT PILGRIM"); single Caesar shifts on p31, p44 (Wulfic 2026; C-023, K-027) | p0, p2, p31, p44 | Same hill-climber on the real page and on 20 shuffles of the page, under three models (letters, book spelling, Old English book spelling). Ranks of real among shuffles (0 = best): letters 2, 15, 13, 19, 1, 6, 4, 16; book spelling 11, 13, 8, **0**, 20, 1, 19, 17; Old English 7, 4, 7, 1, 12, 20, 16, 12 | The one rank-0 cell (p0, length 92, book spelling) was re-run with 100 shuffles: see §3 | **Overfit**: long keys buy the same "fragments" on shuffled runes. `t_periodic_hillclimb*`, `t_hc_p0_L92` |
| 8 | "DESTROY", "TRUTH", "WITHIN AND YOU" (emmanuel6474 "P20", 2026; C-014, K-026) | 812-rune "P20" section (matches no contiguous run of pages) | The upstream solver is not in the repository; its verifier only checks file hashes. Checked the evidence type: a random 3-step difference pattern matches some 4-rune English word 25% of the time (TRUTH is claimed from 3 differences in book spelling); a random 6-step pattern matches some 7-rune word with P 7 × 10⁻⁵ per trial, against an undisclosed number of trials over 177 units and many parameter families. "WITHIN AND YOU" is a phrase of the solved LP1 text | Not reproducible; evidence type is weak | **Unsupported**. `t_p20_differentials` |
| 9 | "TWENTY FOUR MONTHS WAS HERE …" (u/elvano124 via pastawithsaucehi 2026; C-025, K-025) | the p56 hash bytes (a solved page), byte % 29 × 7 | Ran the script's own formula: 64 bytes give 64 symbols (UUNGYHDEAX…). The claimed text is hundreds of letters, and even its first 64 letters cannot be an anagram of the output (4 R, 3 N, 2 W, 2 S … missing) | Impossible | **False**. `t_elvano` |
| 10 | "congratulations you have found the first key …" (solver3301 2023; F-007, K-024) | p0–2, Anglo-Saxon transliteration + Bazeries cipher, key "liber primus" | Any Bazeries variant is substitution + short-group reversal, so the first ~110 plaintext letters come from the first ~118 cipher letters. Those contain 20 distinct letters; the claim has 22. The author says ChatGPT produced the text | Impossible | **False** (caveat: an online transliterator could add K or V). `t_bazeries` |
| 11 | Atbash then Vigenère DANAD or MIDBV, "pages 1–73" ("53cr37-layer" fandom typosquat; W-009, K-029, C-017) | all pages | Scan at every page start vs 150 random 5-rune keys, all models | ranks 141 and 84 of 150 | **False** (and a crypto scam page). `t_atbash_vig` |
| 12 | Keywords from theories: ESSENCE / ECNESSE (K-031), CASSIOPEIA (K-033, R-004), INTUS (K-003), GENOME (R-006), LIBERPRIMUS (F-007), DEADTREE, FIVEDOTS, MAYFLY (R-011), both spellings | every page start, 4 modes (c−k, k−c, with and without literal F) | vs 200–300 random keys of equal length, letter model and all-model scorer | Best rank 6/200 (FIVEDOTS); all others inside the null | **Null**. `t_keywords*` |
| 13 | Numeric keys: 1,4,3,2 (W-016), 4443223213 (W-028 title) | every page start | vs 150 random digit keys | ranks 96 and 46 of 150 | **Null**. `t_numeric_keys` |
| 14 | "Page 32 is like the 2016 message" (u/ItsSofaKingGood 2018; W-015) | p32 | Longest run of matching word lengths between p32 and the message: 2 (letters) / 3 (book spelling); median over all pages 4 | p32 is below average | **No support**. `t_w015_skeleton` |

## 2. Claims already closed elsewhere in the project

| Claim | Where closed |
|---|---|
| 2retooz 27×27 grid, "AS I GO, THE WEATHER TURNS COLD" (p0–2) | community-retry §4 and map J7: every 3-rune word reachable ~12,000 ways |
| IACS → WRONG (p39) | map F5 (P 0.16 after correction) |
| Wulfic p18/p19 keys | map F6 (noise after rune 53 / 47) |
| Hill 2×2 over GF(29) with a reading-order change (Swedish paper 2026; W-011) | map J5 / T35 (no block repeats; Hill controls z ≈ 600) |
| Fibonacci mod 29 keystream on p8 (phyt 2016; K-007) | map B2, J3 |
| Running key from Gödel, Escher, Bach / I Am a Strange Loop (W-017) | map B5: no natural-language running key fits the IoC |
| Doublets as a hidden message, WWW → HTTP (mortlach; K-012) | map A5 |
| DJU-BEI repeat on p27/p55 (K-015) | map R8 (residue) |
| I/A one-rune-word cribs to recover the key (MaterialTree7641; K-036) | map B11, B12, J1 |
| p49–51 base-59/60 grid → 256 bytes (mortlach, Wizardblizzard1; K-009, K-010); 8-column transposition (K-011) | map J18 (Dukotah campaigns VII–XII); the bytes are data, not plaintext |
| Page 56 hash as a phone number, translator output (K-022, R-008) | solved page; not a decode |
| Zenodo "Final and Complete Translation" (Becker, Gemini, 2026) | contains only the known solved keys (L-013, C-031) |

## 3. Follow-up: p0 with key length 92

In test 7, p0 with a 92-value key ranked above all 20 shuffles under the book-spelling model (sample "…BEHOLY…"). Stated before re-running: pass only if the real page beats all 100 of a fresh set of shuffles (P < 0.01). **Result: null.** L92 ranks 57/100 (real −2.998, null max −2.833, null mean −2.981); L113 ranks 31/100. The rank-0 cell in test 7 was a small-null fluke. `results/t_hc_p0_L92.log`

## 4. What is left that is untested, and why

- **30 reddit claims known only by their titles** (W-020…W-049, K-038…K-062), for example "Page 0 (SOLVED)" (louiscavalcante 2024), LtDominator's "7.jpg solved … 15.jpg partially translated" series (2023), "decrypted page 12" (KeyReturn1674 2024), "54/55 red runes: Yggdrasil" (dmitryvishnevski 2025), "LOGOS EONICA" by a Mersenne-index shift, "octal-anatomy key" for pages 3–4, a key for 25/26.jpg, ChatGPT translations of 20–22. Bodies were removed by moderators and have no comments; reddit itself, Discord and pullpush are unreachable from here.
- **Plaintext with no method**: Gufe's p15 heading "FORK DEDUCED … ROMANA TO HALFMAN" (W-004, K-017); Naout3355's prose for 14.jpg and 22.jpg (W-007/8, K-020); channelled "translations" (W-012); Swimming_Meaning_424's "pagina 17" text (K-050). There is nothing to run. The per-rune differences of Gufe's pairs show no pattern.
- **Methods without a key**: wetsand's rune-selection keyword method (K-008), half-LTR/half-RTL reading of p1–2 (K-005), boustrophedon (K-004, partly H1), per-page offsets on 53/54 (K-034), word-pattern solving on p8/22/41 (K-035), prime GP sums of red titles (K-032, R-011: a crib filter, not a decode).
- **Sub-threshold residue from this round** (logged, as the user asked): the p35 "IT'S" 3,2,1 progression (P 0.023, does not extend); the FIVEDOTS keyword's best page (rank 6 of 200, P 0.03, p11, key−cipher with literal F).

## 5. Files

- `web/claims.jsonl`, `corpus/claims.jsonl`: every claim with source, span, method, key and claimed text.
- `scripts/pclib.py`: rune data access, letter and multi-language scorers. `scripts/t_*.py`: one script per test.
- `results/`: raw outputs.
