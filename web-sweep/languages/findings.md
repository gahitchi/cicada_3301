# Findings — NON-ENGLISH SOURCES lane (languages)

Sweep date 2026-09-28. Languages covered by queries/fetches: Russian, Ukrainian, German, French, Spanish, Portuguese (BR), Italian, Polish, Turkish, Arabic, Persian, Hebrew, Chinese, Japanese, Korean, Vietnamese, Indonesian, Hindi. (~75 WebSearch queries before the session-wide 200-search budget ran out, ~60 fetches, 2 git clones.)

**Overall verdict:** Non-English web material on Liber Primus is almost entirely popular retelling of the English wiki. In this sweep I found no non-English community that works on LP2 in its own language with original technical results, apart from one Chinese GitHub lab (L-001) and small single-author theories. namu.wiki (Korean) has **no** LP section in the current revision or in revs r115/r149. It contrary to the brief's expectation. The zh/ru/he/fa Wikipedias could not be fetched ("cache-only"). ja/de/es/pt/fr Wikipedias have less LP detail than en-wiki.

Numbering: "LP2/n" = onion7/relikd page number 0–57, as in external/community/transcriptions/PAGES.json.

---

## L-001 — Cross-page 4-rune repeat ᛝᛠᚠᚾ at the same ordinal on LP2/22 and LP2/28
- Source: https://github.com/farfromexact/Cicada_3301 (reviews/attempt-004.md). Author farfromexact, 2026-09-13. Chinese. Raw copy: raw/zh_github_farfromexact_Cicada_3301_README_attempt004.md
- Category: anomaly / observation-page
- Original: 「按照预先固定的定位规则，选择跨页配对最多的一个四符文片段…得到 `ᛝᛠᚠᚾ`，序号 `[21,28,0,9]`… LP2/2，47..50 `ᛝᛠᚠᚾ` 行3；LP2/22，126..129 `ᛝᛠ-ᚠᚾ` 行6；LP2/28，126..129 `ᛝᛠᚠᚾ` 行6 … 第22页中间还有一个词分隔点… 第22、28页恰好同为ordinal126也没有登记独立位置统计」
- English: The most-repeated cross-page 4-rune fragment is ᛝᛠᚠᚾ (GP indices 21,28,0,9 = NG EA F N). It occurs on LP2/2 at zero-based rune ordinals 47–50 (image line 3), on LP2/22 at 126–129 (line 6, with a word separator inside: ᛝᛠ-ᚠᚾ) and on LP2/28 at 126–129 (line 6, no separator). Pages 22 and 28 have it at the same ordinal 126 on the same image line 6. The author found none of the three matches extends past 4 runes, and did not claim significance. Across the whole corpus there were 121 cross-page 4-rune repeats, inside the 91–133 range of the shuffle control.
- **I verified this against the corpus PAGES.json: pattern [21,28,0,9] occurs exactly at page 2 offset 47, page 22 offset 126 (page has 131 runes, so this is its last 5 runes), page 28 offset 126.**
- Testable: yes. Under a running-key/Vigenère-like stream that restarts at each page, equal ciphertext at equal page offset (126) on pages 22 and 28 would mean equal plaintext there if both pages used the same key. Test: C22−C28 at offsets near 126, and check whether page 22's separator lands on a word boundary that fits a crib. It includes an F at the third position (a possible interrupter).
- Already in corpus? The rune data is. This specific observation is not (no).

## L-002 — Structure tests (Chinese lab): LP2/16 has an excess of equal runes at distance 5
- Source: same repo, attempt-004.md
- Category: observation-page (statistical, weak)
- Original: 「A的20对…LP2/16，间隔5，共20对相等符文，Z=4.0014 … 家族内校正p 0.397 … 本轮没有依据把第16页、间隔5…升级为优先密钥搜索」; 「B … LP2/35，G=49.0717」
- English: On LP2/16 there are 20 pairs of identical runes at distance 5, where shuffles give about 8.7 (Z=4.0). After correcting for the 1,595 tests the family-wise p is 0.397, so it is not significant. The largest separator-dependence statistic was on LP2/35 (G=49.07, p=0.761).
- Testable: yes (period-5 check on LP2/16). Already in corpus? no.

## L-003 — Chinese lab: which pages survive the "plaintext-F not consuming key, per-page reset" DIVINITY-like model
- Source: same repo, STATE_HISTORY.md (H016-v3, 2026-09-14)
- Category: method-proposal (negative/inconclusive result)
- Original: 「逐页重置兼容 LP2/2、15、49、53，其余51页死亡；continuous 在 LP2/0零基位置5死亡 … 最强 LP2/53 maxT p=0.059」; H007: 「连续流在LP2/0 ordinal 235后死亡，逐页重置仅LP2/1和混合网格页LP2/49保留状态」
- English: With a periodic-plaintext finite-state model that resets per page, LP2/2, 15, 49 and 53 stay "compatible" and the other 51 pages are eliminated. The continuous-stream variant dies at LP2/0 position 5. In a different finite-state model (H007) only LP2/1 and the mixed-grid page LP2/49 keep state. The strongest single page was LP2/53 (p=0.059). The lab also reports negative results for 55 pages × 4 prime clocks (169 transforms), Berlekamp–Massey linear complexity (min order 40 > cap 16), PGL/affine transforms, and word-mask collisions.
- Testable: yes, the models are in src/lp_lab. Already in corpus? no (the repo is not in MANIFEST).

## L-004 — "Anti-aliased runes": some apostrophes and quotation marks in LP are anti-aliased, others are not
- Source: https://thiesgedaechtnispalast.wordpress.com/2018/10/06/3301/ (Jonas, 2018-10-06, German). Raw: raw/de_thiesgedaechtnispalast_2018-10-06.md
- Category: anomaly
- Original: "Außerdem gibt es ein Muster von „anti-aliased Runes“. … Einige der Apostrophe und Anführungszeichen im Buch verwenden diese, andere nicht."
- English: "There is also a pattern of 'anti-aliased runes'. Anti-aliasing is a way to render diagonal lines more smoothly on a screen. Some of the apostrophes and quotation marks in the book use it, others do not."
- Testable: yes, by pixel inspection of the original JPGs.
- Already in corpus? **yes** (cicadasolvers.com wp_pages notes: "Observe the anti-aliased quotation marks opening on line 2, closing on line 5"). This is a German restatement.

## L-005 — "The number 15 recurs throughout"
- Source: same German blog, 2018-10-06
- Category: observation-number (vague)
- Original: "Durchweg spielt die Zahl 15 eine große Rolle. Immer wieder taucht die Zahl in unterschiedlichsten Kontexten auf."
- English: "The number 15 plays a big role throughout; it keeps turning up in many different contexts." No examples are given. It probably echoes wiki notes (e.g. the 15-rune lines, page 15 layout).
- Testable: only if made concrete. Already in corpus? unknown (it is too vague to grep).

## L-006 — Twitter hex stream produced the Gematria Primus image (ja.wikipedia)
- Source: https://ja.wikipedia.org/wiki/シケイダ3301
- Category: meta-fact
- Original: 「このアカウントには、4分に1度の頻度(途中から2分に1度)で130桁の16進(hex)コードが、計955回ツイートされ、これを画像ファイルに変換すると『Gematria Primus』という表題のルーン文字の文字コード表が現れた。」
- English: "This account tweeted 130-digit hex codes 955 times, once every 4 minutes (later every 2 minutes). Converted to an image file, they showed a rune code table titled 'Gematria Primus'." Useful detail: 955 tweets × 65 bytes. The rate changed from 4 minutes to 2 minutes partway through.
- Testable: yes (reassemble from the twitter archive). Already in corpus? yes (1231507051321 appears in 33 corpus files).

## L-007 — 2016 hint quoted in Russian
- Source: habr.com/ru/companies/ruvds/articles/716260 (RUVDS, 2023)
- Category: cicada-primary-quote (translation)
- Original: "Путь лежит пустым; прозрение ищет посвящённых. Liber Primus — это путь. Его слова — карта, их значение — дорога, их цифры — направление."
- English back-translation of the known Jan 2016 message: "The path lies empty; epiphany seeks the devoted. Liber Primus is the way. Its words are the map, their meaning is the road, and their numbers are the direction." Nothing new. Already in corpus: yes.

## L-008 — Early German solver comment: key = primes − 1 mod 29 (May 2014)
- Source: scienceblogs.de/klausis-krypto-kolumne/2014/05/09/… comment #16, "masso", 2014-05-22. Raw: raw/de_scienceblogs_klausis-krypto-kolumne_digest.md
- Category: meta-fact (early independent report of the p56 method)
- Original: "Der Schlüssel (k) ist der modulo 29 der Primzahlsequenz minus 1, also 1,2,4,6,10…."
- English: "The key k is the prime sequence minus 1, mod 29: 1,2,4,6,10…" This is the known "AN END" (LP2/56) method, reported in German 8 days after the article. Already in corpus: method yes; this comment no.

## L-009 — Pi-Day 2016 countdown page (unsigned): rune word "seek", right-to-left runes, hex→PNG→QR→onion→MP3, Greek text on Hezarfen Ahmet Çelebi
- Source: scienceblogs.de 2016-03-15 article and comments (derHenne, Bilwis, StanE, DS20815, Jane Smith)
- Category: meta-fact (probable hoax. The article itself notes there was no PGP signature.)
- English: When the countdown expired it showed runes reading "seek" (read right-to-left) plus hex. The hex decoded to a PNG with a QR code pointing to a Tor service with a temporary MP3. Hidden links led to Greek text about the Ottoman flyer Hezarfen Ahmet Çelebi.
- Relevance to LP: low. It helps screen out fakes. Already in corpus? Not found by grep for "Hezarfen" (no).

## L-010 — Tolkien Cirth / Angerthas resemblance claim
- Source: same 2014-05-09 post, comments #54 Cavaliere 2015-02-07 and #64 Julian 2016-03-09
- Category: hint-interpretation (weak)
- Original: "zwergenrunen aus der herr der ringe...Angerthas"; "Zwergenrunen...Cirth"
- English: "The runes look like the dwarf runes from The Lord of the Rings (Angerthas/Cirth)." They are in fact Anglo-Saxon futhorc. Not testable. Corpus: unknown.

## L-011 — Kamchatka coordinates / IGDA / "wedontneedmorepeople" numerology (German comments 2014-2016)
- Source: same post, comments #18, #23, #47, #49-50, #69, #73
- Category: claim-solution (noise)
- Verbatim: "74996155389971 68197 68197 000 … 56.060131 156.779708" → "Oblast Kamtschatka Russland"; "+7 ist ja Rusland...wedon'tneedmorepeople.com"; "FACH IGDA".
- It is not tied to any LP page. Logged only so it is complete. Not testable against LP.

## L-012 — Portuguese (BR) GP-value difference hypothesis: EA−AE=8, OE−EO=42, 107−79=28 → mod 29 gives (8,13,28), "consecutive Fibonacci 8,13"
- Source: https://github.com/enzovgomes050712-maker/libus-prime-theory (author "Nink", 2026-09-28, Portuguese). Raw: raw/pt_github_libus-prime-theory_README.md
- Category: method-proposal
- Original: "EA=109, AE=101 … 109-101=8; OE=83, EO=41 … 83-41=42; … 107-79=28 … resultando no conjunto de diferenças: 8, 42, 28"; the author states the proposal "não pretende ter quebrado a cifra".
- English: The author proposes position-dependent rune weights plus GCD/mod-29 "geometric invariants" of page matrices. The "EO=41" is a 2-letter reading of ᛇ (EO/Æ, prime 41), OE=83, and so on. The supposed Fibonacci link is numerology over one small sample.
- Testable: only weakly (compute GCD/mod-29 invariants per page). Already in corpus? no.

## L-013 — Brazilian "Final and Complete Translation of the Liber Primus (IA Gemini with Keys)" on Zenodo
- Source: https://zenodo.org/records/18199474 (Bruno Becker, "3301 Brazil 2014_2026", created 2026-01-09, v2 2026-02-26)
- Category: claim-solution (**not supported**)
- English: The title claims a complete translation made with Gemini. The fetched files (metodo.txt, liber-primus__keys.txt) contain only the known solved-page methods: atbash, atbash+3, DIVINITY, FIRFUMFERENFE, primes−1, φ(prime), direct. They give no key or plaintext for any LP2 page 0–55.
- Testable: nothing new to test. Already in corpus: the content is, the record is not.

## L-014 — Page-count inconsistencies across language sources (meta)
- Category: meta-fact
- The counts vary widely: ru-wiki mirror "17 of 57 pages deciphered"; es-wiki "73 pages, only 17 deciphered"; Deutsches Spionagemuseum 2026 "74 pages, ~19 decrypted"; German blog 2018 "74 pages, 55 unsolved"; pikabu "58 pages"; JA note.com "74 pages, 17 solved, 57 unknown… magic squares, geometric figures"; jeuxvideo.com "more than 100 pages"; ja 2025 essay "about 70 image files".
- The consistent pair is LP1 16–17 solved pages + LP2 58 pages (56 unsolved in the brief's framing, 55 rune pages). Nothing new, but it is a warning: foreign-language counts are unreliable.

## L-015 — Belief among Chinese solvers that Cicada will "reawaken" once the book is fully decrypted
- Source: trueart.com/news/197254.html (利维坦 reprint, 2019)
- Category: hint-interpretation (community belief)
- Original: "或许（许多解谜者也深信）在整本书破译完全的那一天，cicada会再次苏醒"
- English: "Perhaps (and many solvers firmly believe this) on the day the whole book is decrypted, Cicada will wake again." This matches Stephan's comment on Schmeh's blog (2017-01-06): "I believe they still want people to finish the Liber Primus puzzle." Community belief, not testable.

## L-016 — Russian 2ch claim that LP "is about simulation / living in a loop", and that "they left gematria at the end"
- Source: https://2ch.life/zog/res/847859.html posts 850523 (2025-01-25) and 851753 (2025-01-29)
- Category: hint-interpretation (low quality)
- Original: "Почитай их Либер Примус. Он о симуляции и как понять, что ты живёшь в петле."; "Лол тут в конце буквально гематрию оставили"
- English: "Read their Liber Primus. It's about simulation and how to tell that you're living in a loop." / "Lol, they literally left the gematria at the end." (The gematria table is on the last page of the PDF compilations.) Not testable.

## L-017 — Assange-as-author thesis (Russian Habr, 2025)
- Source: https://habr.com/ru/articles/964624/ (JustStoryTeller, 2025-11-09)
- Category: meta-fact / attribution speculation
- English: The article argues Julian Assange designed Cicada because he wrote MUMS Puzzle Hunt 2004 puzzles (music-notation stego, prime factorisation, Caesar, Lewis Carroll). There is no LP content. It could be useful to anyone comparing puzzle style with MUMS 2004 puzzles. Corpus: unknown.

## L-018 — Street-poster "returns" in non-English regions (2021 Moscow, 2024 San Francisco reported by Japanese Twitter)
- Sources: pikabu 8402304 (WaffleBisc, 2021-08-11: Moscow Savyolovsky poster, QR → YouTube → coordinates, "see you 21 August"); togetter.com/li/2414052 (2024-08-06, @ymtk_g photos of SF posters; @Statusofhinnnyu expected 2024 because of the periodical-cicada brood emergence)
- Category: meta-fact. Neither had a PGP signature; treat both as unverified or imitations. Not LP-relevant.

## L-019 — Japanese / Korean / Persian / Arabic / Hebrew / Indonesian / Polish / Turkish / French / Spanish coverage
- Category: meta-fact (negative result)
- The pages fetched in these languages (note.com ×4, gogotrivia, togetter, ja-wiki, namu.wiki ×3 revisions + en.namu, dcinside, wykop ×2, ekşi sözlük ×2, jeuxvideo.com, douban ×2, pikabu ×6, habr ×7, dtf) had **no** LP-specific technical observation beyond the English wiki. They are listed in sources.csv so nobody needs to redo them.
