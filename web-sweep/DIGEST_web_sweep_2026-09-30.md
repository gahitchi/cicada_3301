# Web sweep for Liber Primus material: digest (2026-09-28 to 2026-09-30)

Thread "full scrape of the internet". Six lanes searched the open web; this file merges them, sorts every item against `research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md`, and records the checks run here. Lane files hold the detail and the verbatim quotes: `reddit/`, `forums/`, `blogs-media/`, `languages/`, `code-data/`, `social-video/` (each has `findings.md`, `sources.csv`, `BLOCKED.md`, `raw/`). Item IDs below (R-, F-, B-, L-, C-, S-) point into those files.

**Page numbering.** Community "N.jpg" for the unsolved part means LP2 page N (0-57) = atomic image N+17. LP1 images keep their own names (05.jpg, 10.jpg, 1033.jpg, 107.jpg...).

## 1. Coverage

| Lane | Items | Sources | Notes |
|---|---|---|---|
| Reddit (Arctic Shift + pullpush archive APIs) | 62 | 58 | All of r/CicadaSolvers 2020-04 to 2026-09 (posts and comments); r/cicada posts matching "jpg" (all years) and "liber" (2016-19, 2024-26) and all of Jul-Sep 2026; r/LiberPrimus, r/cicada3301, r/codes. Stopped by sustained 429s |
| Forums, wikis, Q&A | 25 | 68 | cicadasolvers.com WordPress API (edits after the corpus dump), HN (Algolia), warosu 4chan /sci/ /lit/ /biz/, Tapatalk, Lemmy, Tildes |
| Blogs, articles, books, papers | 43 | 96 | Substack, Medium, personal sites, news, Zenodo, ResearchGate, books (Kowatsch, Lundberg 2025) |
| Non-English | 19 | 70 | ~18 languages (ru, zh, ja, ko, de, pt, es, fr, pl, tr, fa, ar, he...) |
| Code and datasets | 31 | 197 | 177 repos cloned (GitHub + GitLab, all 53 cicada-solvers repos); 181 small files copied with repo@commit + sha256; every transcription diffed against PAGES.json |
| Social, video, chat | 22 | 66 | Bluesky, Mastodon, PeerTube, Steemit/Hive, Telegram previews, Discord directory, YouTube titles |

**Out of reach** (details in each BLOCKED.md): reddit.com itself and i.redd.it images; archive.org, web.archive.org, archive.ph; the uncovering-cicada fandom wiki (402, every mirror failed); Facebook (all front ends), X/Twitter (all mirrors), Instagram, TikTok, Threads, Tumblr; Discord (login); YouTube pages and transcripts; Stack Exchange, Quora; 4plebs, desuarchive and archived.moe (so no /x/ or /g/); zhihu, tieba, vk; Semantic Scholar, arXiv, CORE; media.defcon.org. The shared WebSearch budget (about 200 per session) ran out once, so some lanes fell short of their query targets; the reddit lane has resume URLs in `reddit/BLOCKED.md` (r/cicada 2020-23 "liber", the r/cicada comment sweep, 8 smaller subs).

**Things only the user can fetch** (in a browser, then upload): the DEF CON 31 CicadaSolvers slides ("Cracking Cicada 3301: The Future of Collaborative Puzzle-Solving", media.defcon.org); the Cicada Solvers Discord docs referred to on reddit (7he5haman's "magic diagonals" paper, R-002; the 2016/2017 GP-sum Fibonacci table, R-045; the Interconnectedness crab-canon thread, R-030); the fandom page Talk:Liber_Primus_Unsolved_Pages (F-013) and fandom edits after 2026-08-19; the Facebook group "Solve Liber Primus"; the Scribd document "Cicada Liber Primus Decryption With Visual".

**Bottom line.** No credible decryption of any unsolved page exists anywhere we could reach. No new authentic (PGP 7A35090F) Cicada message after April 2017 exists. No new rune transcription exists: every public transcription equals canon on all 13,136 LP2 runes. The value of the sweep is a set of measurements and observations, a few of which bear directly on the project's top open question (the redraw rule, research map §7 rank 1).

## 2. Checked in this thread

| Item | Claim | Result | File |
|---|---|---|---|
| L-001 / C-008 | ᛝᛠᚠᚾ at the same in-page offset (126) on LP2 22 and 28 | Real (3 occurrences: stream 575, 5501, 6887). The only 4-gram with 3 occurrences; ~0.7 expected, so chance. Same offset ~1 in 80. Word split differs between the two, which argues against "same key, same plaintext" | `CHECK_L001.md` |
| S-007 / C-011 / C-016 | Four base-60 cells on pages 49-51 misread (1L, 0L, 0l, 3i) | Every I/l cell in images 66-68 measured by glyph height (I 67 px, l 74 px): the corpus transcription is right everywhere. The claim targets an older transcription | `CHECK_S007_base60.md` |
| S-008 | 0.jpg is filled with a repeating "44440" byte pattern | True for LP2 0, 4 and 26. It is the Huffman coding of the blank margin under those images' own Huffman tables. CLOSED (explained) | `CHECK_S008_44440.md` |
| C-030 / R-049 | 10.jpg holds extra JPEGs | True: LP1 10.jpg = its own page (754,662 B) + byte-identical copies of 11, 12 and 13.jpg. Not in ANOMALIES.md. Harmless, but any test that used 10.jpg whole (pads, hashes, entropy) used three pages twice | code-data C-030 |
| C-010 | LP2 p24 rune 172 is ᚪ, not ᚫ (older transcriptions) | The atomic template match reads ᚫ (margin 0.055). Canon stands | here |
| C-015 | When a doublet would occur the key is redrawn, not the output nudged | Confirmed: c[i+1]−c[i] = +1 occurs 459 times vs 459 expected, so no pile-up at +1 (an output "+1 on collision" rule predicts ~800). d = −1: 431 (z −1.3). d = +2: 504 (z +2.1). Chi² over d = 1..28: 41.4 / 27 df (P ≈ 0.04) | here |
| C-017 | Mayfly, Wing/Tree and Hollow sections have about twice the doublet rate | Section counts 4, 6, 9, 0, 10, 11, 13, 12, 21 over segments 7-15: chi² 5.3 / 8 df. Chance | here |
| C-012 / C-020 / L-002 | Excess of equal runes at distance 5 inside words | Confirmed: in-word lag 5 = 104 of 2,105 (expected 72.6, z +3.69); lags 2-8 give z 0.13, 0.98, 1.83, **3.69**, −1.87, 0.95, −0.92. The whole-stream lag-5 z is only 1.53. The excess sits in words of 7+ runes (7: 4.4%, 8: 4.7%, 10: 7.7% vs 3.45%); ᛋ carries 11 of 104. ZzNible's correction over d = 2..12 gives P 0.0086. Found by searching, so treat as a strong residue, not a result | here |
| R-046 | LP2 p15 red title decrypts to C(K)NOW with key 24, 21, 17, 12 (differences 3, 4, 5...) | The same key law (k = 27 − T(i+2) mod 29) run on across the heading and the next 190 runes gives noise after the fourth rune. Four free runes fitted by a three-parameter rule: CLOSED (overfit); the law is a triangular-number key already inside lane B2 | here |
| B-034 / R-038 / R-050 | Dot groups on pages 7, 23, 33, 39, 56 | Seen in the images: 5 dots at the foot of p7 (end of section 3-7), at the head of p23 (start of 23-26) and after AN END on p56; 3 dots mid-page on p33 and p39, each followed by a new drop-cap section. So the dot groups are section dividers. Not every section break has one (none at 0, 3, 8, 15, 27, 54, 57) | here |
| R-044 | 56-57: runs summing to 3301 and 1033 side by side | Checked by the reddit lane on the standard transcription. This is established result E2 | reddit |
| R-011 | PARABLE = MAYFLY = 449, AN END = FIVE DOTS = 311, DEAD TREE = 491 | GP sums correct (reddit lane) | reddit |
| B-042 | Sum of the first 3301 repunits is prime (Knill) | Probable prime; 3301 is the smallest prime index with this (blogs lane) | blogs-media |

## 3. New leads for the "Mathematical analysis of unsolved pages" thread

Ranked by how directly they bear on the research map.

1. **Redraw rule evidence (map §7 rank 1, R1, R2).** Community measurements (anon5376 C-015, confirmed here) exclude the "output + 1 on collision" rule by the flat c-difference distribution and are consistent with key redraw / key advance on collision. anon5376 also finds the deficit the same within words (0.183), across "-" (0.238) and across "/" (0.228), which excludes per-word or per-line resets. aldegonde (C-020) notes the doublet rate fits (1/5)(1/29) with no free parameter (86 vs 89.3). Not closed anywhere; this narrows the model family for the rank-1 test. Also: LP2 p56 (AN END) has 2 doublets in 84 pairs (λ 0.56, P 0.11), weak evidence that the filter belongs to the unsolved text only.
2. **In-word lag-5 equality (new residue, z 3.69).** Three independent sources (ZzNible, aldegonde, farfromexact on page 16) found it. It lives inside long words, not in the stream. A per-word key with a period-5 component on part of the words, or aldegonde's "length-clocked walk" (an order-5 permutation stepped per word, C-020), would do this. Cheapest test: pre-register the in-word lag-5 rate on the half of the book not used by the finders (aldegonde says it is stable in both halves, so a fresh split is needed), then fit a mixture "fraction f of words period-5" (f ≈ 0.45 fits the rate if plaintext lag-5 letter coincidence is ~6.6%).
3. **DJU-BEI recurrence (R8) has company.** Sovi11 and aldegonde list further aligned repeats: BMRNM (gap 6,553), OUNWM (gap 1,031, a Cicada prime), OFLOENG (gap 4,992), IMNGYA / ᛁ-ᛗᛝᚣᚪ (gap 2,093, word-aligned). Repeated trigrams run +2.4σ (2,508 vs 2,433.5 ± 31.2). Worth checking whether the key difference at each pair is consistent with one generator state recurring.
4. **Pages that survive the LP1 "literal F" rule** (farfromexact, C-007). Under key = prime − 1 with a bare-F rule, only LP2 1 and 49 survive a per-page reset; under FIRFUMFERENFE, only 2, 15, 49, 53. Map J19 says LP2 as a whole has no literal-F excess, so this is a page-level check the map does not cover: p49 in both lists.
5. **Red-title GP sums as crib filters** (R-011, R-045). The Discord hypothesis is that red titles have prime GP sums and match the GP sum of the nearby artwork (MAYFLY = PARABLE, FIVE DOTS = AN END), predicting the p54 red title sums to 491 (DEAD TREE). Cheap crib filter for map §7 rank 6 (red headings as separately keyed units). Red_Rune_Cribs (cicada-solvers) has ready wordlists for the p54 title.
6. **15.jpg square closure** (R-001, checked here): the last two entries also fit. With 0-based prime indices, all 16 entries are |3301 − p(F)| for the 16 distinct Fibonacci numbers F = 0, 1, 2, 3, 5, …, 987: 3299, 3298, ..., 708, then 1206 = p(610) − 3301 = 4507 − 3301 and 4516 = p(987) − 3301 = 7817 − 3301 (4507 and 7817 are the 610th and 987th primes). Residue R14 listed 14 entries; the square is now a complete closed-form object whose sign flips exactly where the primes pass 3301. A candidate stream for the per-page crib test: the signed values 3301 − p(Fₙ), not their absolute values.
7. **56.jpg geometry** (R-003, R-027): the skipped index is 221 and the gap from the last rune line to the top dot is 221 px; the 56 dots equal the 7/23 dots flipped and shifted by 2 (the GP value of the skipped F); dot coordinates listed (685,544), (734,366), (921,612), (1230,320), (1428,384). Pixel-checkable in one step.
8. **Quoted passages** (map §7 rank 3): aldegonde (C-018) and optimisticninja (C-003) give per-page apostrophe and quote-mark positions (p4 ᛗᛉᛁ'ᚹ, p21 ᚫᚩ'ᚣ, p35 ᛈᛖ'ᛏ, p41 ᛉᛚᛄ'ᚳ; 14 quote marks = 7 nested spans). Cross-check against atomic/derived/quotes.json before the quotation test.

## 4. New facts and anomalies (logged as possibly intended)

- 5-dot and 3-dot groups are section dividers (section 2 above); dots on 7, 23 and 56 are also the mirror-axis set of residue R15.
- LP1 red spans end with ⁜, LP2 red spans with ⁕ (15/15 and 16/16, ZzNible C-012). LP1 has 30 two-dot ":" marks, LP2 none. LP1 30 double quotes vs LP2 14.
- LP2 has fewer 2-rune words (15.5% vs 24.1% in the solved text), longer sentences (73.6 vs 29.2 runes), and far fewer commas (0.31 vs 12.43 per 1,000 runes) (artwaste, S-005). Extends residue R10.
- Mayfly image: four black quadrilaterals bound a 58×58 square, with 17×29, 71×83, 55×67 rectangles; block distances 263, 283, 149 (7he5haman, R-006, R-016).
- 1033.jpg is 1327×1427: 132714271033 and 132714273301 are emirps; 2-px quadrant shifts, also reported on 55 and 57.jpg; adjusted area 1,889,603 prime (R-026).
- The three OpenPuff magic squares are symmetric under 180° rotation, centres 809, 331, 91, palindromic middle rows (B-038); each is said to hold a "magic diagonal" giving 3301 or 1033 (R-002, document not reachable).
- Other small oddities: page 33 dots have emirp areas (R-007); page 50 left and right flower ornaments differ in one detail (R-048); one stray ASCII character on 27.jpg is reported as the only non-rune in the body text (R-057).
- AN END hash split into four 32-character chunks starts with 3, 4, 2, 1 (R-058); the first eight hex digits of each printed line give base32 "gy3hoy2zizvuzvdb" + "rxxemt626fcwretk" (C-016).
- The Interconnectedness song is reported to be a crab canon (Cicada Solvers mod, 2025, R-030).
- The LP tree is a horizontally flipped copy of R. Neil Marshman's 2005 oak photograph near Earls Barton (R-019).
- gHOST3301 (unverified insider, 2019) says LP was made by many people so no one knows every step, that about 37 pages existed as PDFs before encryption, and that a plaintext template exists (B-029).
- Katayama 2026 (Zenodo / ResearchGate) argues Cicada's signatures use SHA-1; this matters for any future "signed" message, not for the past ones (B-031, S-016).

## 5. Already known or closed (no action)

Five-dot mirror geometry (R15), DJU-BEI (R8), the 15.jpg formula (R14), OutGuess 58,152-byte output (G1), Ghostscript rendering and ICC (G7), anti-aliased quotes (R19), 05.jpg trailer (G12), 3301/1033 on 56-57 (E2), doublet suppression (C2), flat statistics (A1), no period (A2), deep-web-hash candidate hunts (J14; also C-022, C-026), scream314 hints (known), PS number RSA (J18 area), MP3Stego on 761.mp3 (community false positive).

## 6. Claimed solutions (all fail or are unfalsifiable)

| Claim | Where | Verdict |
|---|---|---|
| 2retooz "AS I GO, THE WEATHER TURNS COLD" | corpus | Overfit (map J7) |
| solver3301: pages 0-2 = Bazeries, key "liber primus" → "congratulations you have found the first key..." | F-007 | Unverified, AI-assisted; monoalphabetic stages cannot produce LP2's flat, doublet-free statistics (C1, C2) |
| u/elvano124: (byte % 29 × 7) % 29 on 24/28/56/57 → "TWENTY FOUR MONTHS WAS HERE…" | C-025 | A fixed substitution; excluded by C1 and C2 |
| emmanuel6474 P20 partial words (WITHIN AND YOU, DESTROY, TRUTH) | C-014 | Heavily parameterised selectors fitted per unit; no blind line; overfit |
| Wulfic MASTER_TRACKER (key lengths 43, 113; "Caesar shifts" p31-54) | C-023 | Keys nearly as long as pages; overfit |
| R-046 CNOW on p15 | here | Overfit (section 2) |
| Zenodo "Final and Complete Translation" (Gemini, 2026) | L-013, C-031 | Contains only the known solved keys |
| /sci/ 2020 "all 57 pages deciphered" for 0.3301 BTC; "53cr37-layer" Solana page on the unc0vering-cicada fandom typosquat | F-014, C-017 | Scams |
| Cicada 3301 Metaverse LLC (Schoenberger), 2018 videos, Liber Secondus email, 2021 Moscow and 2024 SF posters | S-015, S-018, L-018 | No 7A35090F signature: not Cicada |

## 7. Suggested memory note

See project memory `web-sweep-2026-09`.
