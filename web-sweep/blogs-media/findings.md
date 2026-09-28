# Blogs / articles / books / academic lane: findings

Lane: blogs, journalism, podcasts, books, academic. Sweep date 2026-09-28.
Page numbering: "N.jpg" = LP image file name (LP1 0-16 + LP2 0-57 numbering as used by source), "LP2 pN" = second-set page. Where a source does not say, noted "numbering unclear".
"Already in corpus?" checked by case-insensitive grep over a concatenation of /mnt/project-files/external/{community,research-repos,ANOMALIES.md} text files plus the extracted reddit archive tarball.

---

### B-001
- Source: https://steemit.com/cicada3301/@j1337/cicada-3301-liber-primus-extra-notes-to-share
- Author/date: j1337, January 2019 (re-fetch 2026-09-30; earlier note said ~2018)
- Category: observation-page / hint-interpretation
- Text (near-verbatim via summarizer): "Five Dots: Appeared on pages 7, 23, and 56; linked to Portuguese military symbolism" [quinas]. "Reference to index 221: noted as a skip point" (in the 56.jpg prime-minus-one stream). "Number 72: sum of consecutive primes; connected to Kabbalistic significance (72 names of God)". Page 56 method: (cipher_rune - (prime - 1)) % 29, phi(p)=p-1. Frequency analysis on first 27 pages.
- Pages: 7, 23, 56 (numbering unclear; likely LP2 image numbers, 56 = "An End" page)
- Testable: yes. Check which pages carry five-dot (quincunx) marks in LP images; check whether index 221 is where the totient stream is skipped on 56.jpg (known F-skip style exception); 72 = sum of which consecutive primes (e.g. 5+7+11+13+17+19 = 72).
- Already in corpus? "j1337" no; five-dots-on-7/23/56 phrase: no hit for "five dots". Probably partly known (quincunx dots are discussed as section markers). Unknown.

### B-002
- Source: https://cmbsolver.com/2025/05/12/thoughts-on-runes/
- Author/date: cmbsolver, 2025-05-12
- Category: observation-page / anomaly
- Text: "Page 57 was a direct translation that transposed into runes" (Latin->rune round-trip passed); other solved sections failed round-trip unit tests because "in the Liber Primus, there are many times in which they do not use the combo character in the runic text" (e.g. writes two runes where a single digraph rune (TH/EO/NG/OE/AE/IA/EA) could have been used), giving length mismatches. Proposes (1) inconsistent conversion, (2) multi-stage Latin -> "Intermediary Rune Latin" (22-char) -> rune -> encryption, (3) conversion logic chosen to make word sums prime.
- Pages: solved LP1 pages and LP2 57.jpg (Parable)
- Testable: yes. Enumerate every place in solved plaintext where a digraph rune could have been used but two single runes appear; check whether the choice correlates with prime word sums / line sums. Applies to rune-choice ambiguity for unsolved pages.
- Already in corpus? cmbsolver name appears (111 hits, active in solver community); this specific post: unknown.

### B-003
- Source: https://cmbsolver.com/2025/09/21/does-any-of-3301-media-hash-out-to-whats-on-page-56/
- Author/date: cmbsolver, 2025-09-21
- Category: method-proposal (negative result)
- Text: "I converted all of the 3301 media in the scream314 repo ... to the byte arrays" and hashed with 14 512-bit algorithms: SHA-512, SHA3-512, Whirlpool, Blake, Blake2b, JH, Skein, Groestl, Keccak3, Streebog, FNV-1, FNV-1A, MD6, LSH. Result: no file hashes to the 56.jpg deep-web hash.
- Pages: LP2 56.jpg (An End, DWH)
- Testable: yes, already a negative result; useful exclusion (media files as-is, 14 algos).
- Already in corpus? unknown (not found by title).

### B-004
- Source: https://cmbsolver.com/2025/06/07/deep-web-hash-using-the-hex-values/
- Author/date: cmbsolver, 2025-06-07
- Category: method-proposal (negative result)
- Text: took the "3 hex strings presented during the countdown" (2014 onion countdown), converted to bytes, plus base-60 values (positions 40-53) mapped to 0-255, formed permutations ([1,2,3,4],[2,1,3,4]...; 24 arrays) and hashed: "None of these arrays by themselves hases out to the DWH."
- Pages: 56.jpg DWH
- Testable: done, negative.
- Already in corpus? unknown.

### B-005
- Source: https://cmbsolver.com/2025/07/27/binary-data-as-runes/
- Author/date: cmbsolver, 2025-07-27
- Category: method-proposal
- Text: thought experiment that LP2 could contain binary data encoded as runes; concludes "possible but I am leaning towards improbable"; byte values 0-255 would show up statistically.
- Pages: LP2 general
- Testable: weak.
- Already in corpus? unknown.

### B-006
- Source: https://cicada3301solvedcom.wordpress.com/2023/10/21/liber-primus-solved/
- Author/date: "solver3301", 2023-10-21
- Category: claim-solution (dubious)
- Text: claims runic text of pages 0.jpg, 1.jpg, 2.jpg, "translated" with an Anglo-Saxon Futhark rune translator (not Gematria Primus) and decrypted with the Bazeries cipher, keyphrase "liber primus", yields "congratulations you have found the first key...". Author's own caveat: "This decipherment has not been verified" and "the generally recommended decryption processes were not used, such as gematria primus."
- Pages: LP2 0.jpg-2.jpg (numbering as given)
- Testable: yes, cheaply: transliterate LP2 0-2 with GP, apply Bazeries (numeric key from "liber primus") and check for "CONGRATULATIONS". Expect failure (blog also claims to have identified Cicada as Priory of Sion etc.).
- Already in corpus? "Bazeries" 0 hits; "solver3301" 1 hit. Mostly new.

### B-007
- Source: https://connortumbleson.com/2024/12/23/the-cicada-3301-mystery-puzzle-3-solve-part-4/ and .../2024/06/03/...-part-3/ and .../2024/02/05/...-part-2/
- Author/date: Connor Tumbleson, 2024-02-05 / 2024-06-03 / 2024-12-23
- Category: meta-fact / observation-page (solved LP1 walkthrough)
- Text: Part 2: Welcome pages decrypted with Vigenere key DIVINITY with "shift-reset points at indices: 59, 95, 108, 170, 204, 205, 312, 523, 551, 578, 638" (manual breakpoints). Part 3: "Cicada always says 'stay true to the book'"; pages 6-9 koan via reversed GP then +3 shift; page 8 outguess -> "FOR THOSE WHO HAVE FALLEN BEHIND" ... "TO BELIEVE TRUTH IS TO DESTROY POSSIBILITY". Part 4: koan page key "firfumference" (C->F substitution) with "skip indexes 65 and 76"; page 16 magic square (434, 1311, 312, 278, 966 ...). "Approximately 60 of the book's 75 pages remained undecoded."
- Pages: LP1 pages (walkthrough numbering 3-16)
- Testable: yes (reproduce skip indices; the list 59,95,108,... = F-rune positions where key does not advance).
- Already in corpus? connortumbleson 13 hits (linked), specific quote "stay true to the book" 0 hits. Facts themselves known.

### B-008
- Source: https://www.fastcompany.com/3038719/what-its-like-to-be-on-the-inside-of-cicada-3301-the-internets-most-enigmatic-mystery
- Author/date: Fast Company, 2014-11 (interviewee "Tekknolagi")
- Category: meta-fact (media error)
- Text: "A page of runes from Carl Jung's book Liber Primus was found to have hidden clues." Also Tekknolagi: "I don't know and I don't know. That's the truth."
- Note: This is the likely origin of the widespread "Liber Primus = Jung's Red Book (Liber Novus / Liber Primus is the first part of Jung's Red Book)" conflation. Jung's Red Book indeed has a section titled "Liber Primus"; Cicada's LP title may deliberately echo it (hint-interpretation, untested).
- Pages: none
- Already in corpus? "Jung" 1 hit. Mostly new as a source note.

### B-009
- Source: https://davidkushner.com/article/cicada-solving-the-webs-deepest-mystery/ (Rolling Stone 2015 mirror)
- Author/date: David Kushner, Rolling Stone, Jan 2015
- Category: meta-fact
- Text: "Solvers, however, have spent the better part of a year stuck in the Cicada hole, trying to decipher 58 pages of runes." Marcus Wanner: "It's time to go public" / "Hopefully, Cicada won't be on my case." No LP-content quotes. VT Magazine (Summer 2015) quotes Wanner: drawn by "low-level file format and networking stuff, very minimal and clean", no LP details.
- Already in corpus? "Rolling Stone" 5 hits. Nothing new for LP.

### B-010
- Source: https://www.academia.edu/37375348/The_Mystery_of_Cicada_3301_Constructing_Gnosis_in_Cyberspace ; published version Brill, Gnosis: Journal of Gnostic Studies 6(1), 2021, pp.79ff, DOI 10.1163/2451859x-12340103
- Author/date: Filip Andjelkovic (Univ. of Toronto), 2021
- Category: meta-fact / hint-interpretation (academic)
- Text: reads LP as cyber-gnostic scripture; stresses the sole chapter title "intus" ("within"), "Journey deep within and you will arrive outside. Like the instar, it is only through going within that we may emerge"; documents "Cicadianism" (a group treating LP as canonical, enlightenment = being "wholly optimized and present as a portion of the Global Consciousness").
- Pages: LP1 (Intus, Some Wisdom, Koan)
- Testable: no (interpretive). Useful for interpretive framing of "within/outside" (maybe hint for reading direction / inside-out traversal).
- Already in corpus? Andjelkovic 0, Cicadianism 0. New.

### B-011
- Source: https://theconversation.com/cicada-3301-the-mystery-keeping-cryptologists-awake-at-night-21407 (Crossref DOI 10.64628/aa.dpukmvtmf)
- Author/date: Keith Martin (Royal Holloway), Jan 2014
- Category: meta-fact (academic commentary, pre-LP2); not fetched in full.
- Already in corpus? unknown.

### B-012
- Source: https://embeddedsw.net/doc/Openpuff_for_experts_Cicada_3301_recruitment_puzzle_2014.pdf
- Author/date: EmbeddedSW (OpenPuff author, Cosimo Oliboni), 2014
- Category: meta-fact (2014 walkthrough from the steg-tool vendor)
- Text: Onion 5 MP3 "his5u.mp3", title "Interconnectedness", artist "3301", duration 277.133 s, OpenPuff-hidden "magicsquares.txt" with three magic squares (orders 5, 5, 7) summing to 3301, 1033, 1033. Book cipher on Emerson "Self-Reliance and Other Essays" format paragraph:sentence:word:letter. Column transposition with 14 columns. Vigenere keys "welcome pilgrim to the" and "CIRCUMFERENCE". 432-bit RSA; cado-nfs.
- Pages: 2014 puzzle stages preceding/around LP1
- Testable: yes (order-7 magic square summing 1033 as a possible key/grid for LP2).
- Already in corpus? "embeddedsw" 0 hits; the magic squares themselves are known (1033 appears 323 times).

### B-013
- Source: https://cicada3301solvedcom.wordpress.com/ (posts 2023-10-20 .. 2025-04-20)
- Author/date: "solver3301"
- Category: meta-fact / hint-interpretation (low credibility)
- Text: claims Cicada = Priory of Sion related "legally registered masonic society"; attributes sevens.exposed "deprogramming" videos to Arturo Tafoya ("Lestat"); argues PGP-only verification is dogma, quoting LP "ADHERENCE - WE FOLLOW DOGMA ..." and "KWESTION ALL THINGS ...". Side-by-side "Liber Primus vs Priory of Sion 'Spiritual Awareness'" passages (WE PRESERVE THINGS BECAUSE WE BELIEVE WE ARE WEAK; LIKE THE INSTAR TUNNELING TO THE SURFACE...; WELCOME PILGRIM...) without citations.
- Testable: only via locating the Priory text; not a crypto lead.
- Already in corpus? Priory 0 hits. New but low value.

### B-014
- Source: https://hn.algolia.com (HN comments)
- Category: meta-fact
- Text: motohagiography, 2022-08-09: "I have a copy of the last Cicada code book in a box somewhere, as it looked like a forked fake path, but it's a kitschy bit of internet apocrypha." f47h3r 2018-09-05: "There's several groups still working on solving the Liber Primus from 2014." jtriangle 2024-02-05: "Liber Primus isn't anywhere near solved yet".
- Testable: no.
- Already in corpus? no.

### B-015
- Source: https://wondrousnet.blogspot.com/2022/11/cicada-3301-solution.html
- Author/date: wondrousnet, 2022-11 (HN posts 2023-03-30, 2024-05-16, 2026-03-09)
- Category: meta-fact (authorship theory)
- Text: argues Cicada 3301 derives from Julian Assange's Melbourne University Puzzle Hunt (2004-2005). No LP content.
- Already in corpus? wondrousnet 0; Assange 2 hits.

### B-016
- Source: https://medium.com/@gemini.humanmind/epiphany-pilgrimage-enlightenment-083035fb8628 and other 2025-2026 Medium posts (see sources.csv)
- Category: meta-fact
- Text: generic; nothing on unsolved pages. Medium tag "liber-primus" feed empty (2026-09-28).

### B-017
- Source: https://www.cicadasolvers.com/liber-primus/
- Category: meta-fact
- Text: "LP2 is the set of 58 pages that dropped all at once after LP1. The 58 pages are numbered 0.jpg - 57.jpg. 56.jpg and 57.jpg are solved, leaving 56 pages unsolved (0.jpg - 55.jpg)." LP1 subpages listed incl. "107.jpg, 167.jpg, 229.jpg" (the extra onion images) and per-page LP2 subpages 0.jpg..57.jpg.
- Already in corpus? cicadasolvers wp_pages captured in corpus (forums/cicadasolvers_com). Yes.

### B-018
- Source: https://zenodo.org/records/18199474 (parent concept 16789035; related 17942828)
- Author/date: Bruno Becker ("BECKER / OFFELLIA"), 2026 (v2, updated 2026-02-26)
- Category: claim-solution (dubious)
- Text: title "Final and Complete Translation of the Liber Primus( IA Gemini with Keys .txt )", description "CICADA 3301 Final and Complete Translation of the Liber Primus( IA Gemini with Keys .txt ). https://zenodo.org/records/17942828 3301 Brazil 2014_2026". 16 files: 3301_1..5.jpeg, deep_mind_learnings.jsonl, Fn_key.txt, GEMATRIA PRIMUS.txt, liber-primus__keys.txt, liber-primus__known-plain-text(-headlines).txt, liber-primus__transcription--master/sentences.txt, liber-primus__translation.txt (5589 bytes), metodo.txt, OFFELLIA.jpeg, OFFELLIA_..._TOTAL.py. keys.txt and metodo.txt as fetched are copies of the rtkd/iddqd solved-page key list ("+ 0.1 Polyalphabetic Substitution. Clear text F is not encrypted. Key: divinity (23,10,1,10,9,10,16,26)", "+ 0.5 ... firfumferenfe (0,10,4,0,1,19,0,18,4,18,9,0,18)", "+ 0.7" .. "+ 0.15" dashes = unsolved) plus summaries of solved pages. No new LP2 key visible.
- Pages: all (claimed)
- Testable: yes; read liber-primus__translation.txt and Fn_key.txt (not fetched: proxy 429) and check whether any LP2 page 0-55 decryption is claimed.
- Already in corpus? YES: /mnt/project-files/external/community/transcriptions/fetched/zenodo_18199474/record.json and research-repos/dukotah/ELIMINATION-LEDGER.md.

### B-019
- Source: https://docs.google.com/document/d/1fDqemZdDpYoTf80N1pV8HG1aTOb2LS2A765OtCkJjIM (linked from r/cicada post "The mirroressence hypothesis solving liber primus", u/Noctural23-Z_5, created_utc 1777237376 = 2026-04-26)
- Category: claim-solution / method-proposal (vague)
- Text: "The 'Mirror/Essence' Hypothesis: A Conceptual Framework for Liber Primus (Pages 1-74)": key "ESSENCE" reversed "AICNESE", "Applying the Mirror law (reversing the key to 'AICNESE') over the 74 pages"; "the book as a circular fractal - where the first and last pages reflect each other"; "the runic patterns stop being noise and start functioning as spatial coordinates". No plaintext given.
- Pages: "1-74" (whole LP, numbering of the 75 images)
- Testable: yes, trivially: Vigenere/Beaufort with ESSENCE and AICNESE (GP indices) over LP2; pair first/last pages. Expected negative.
- Already in corpus? no (AICNESE 0 hits).

### B-020
- Source: https://www.smart-gfx.com/en/post/cracking-the-code-debunking-the-myths-the-cicada-3301-mystery-solved
- Author/date: "Dora" (Smart-GFX), 2023-09-09
- Category: anomaly (odd claim) / meta-fact
- Text: "The organization's logo, as many had suspected, features a cicada specimen that until a few years ago was called 'Tosena Splendida,' particularly a Thai variant. How did we find this out? Well, it was a tutorial on page 23 of Liber Primus." Also: original stock photo online since September 2010 on 2 stock sites, same owner; recreates the logo in GIMP.
- Pages: "page 23" (numbering unclear; probably LP2 23.jpg or a loose phrase; no LP page is known to contain a tutorial; possibly mistranslation from Italian)
- Testable: check LP2 23.jpg (and LP1 page 23 in 75-image numbering) for anything cicada-species-related; likely nothing. Tosena splendida itself known (photo by Pascal Goetgheluck, in corpus).
- Already in corpus? Tosena yes (1 hit); "page 23" claim no.

### B-021
- Source: https://hn.algolia.com (comment objectIDs 37157750, 37166423)
- Author/date: IAmGraydon, 2023-08-17
- Category: meta-fact (authorship)
- Text: "I found and contacted the author of Cicada3301 some years ago. They sloppily used a single Google Analytics ID on 2 sites, one of them being on an old version of the Cicada3301 site which had been snapshotted by archive.org before they realized their mistake and removed it." / "I never did a writeup because it seemed to me that the theories may have been true that Cicada3301 was a government program ..."
- Testable: yes: inspect archive.org snapshots of 845145127.com / other Cicada clearnet sites for a UA- id and reverse-lookup. Not LP-direct.
- Already in corpus? partial (a reddit thread "cicadas_google_analytics" 2017 exists in corpus).

### B-022
- Source: https://connortumbleson.com/2021/02/15/the-cicada-3301-mystery-puzzle-3-part1/
- Author/date: Connor Tumbleson, 2021-02-15
- Category: meta-fact
- Text: 2014 chain: Emerson "Self Reliance" (1841) book code -> auqgnxjtvdbll3pv.onion; Blake collage; RSA "Crypt::RSA::ES::OAEP"; cu343l33nqaekrnw.onion growing hex, 3 MB bit-flipped file -> 3 JPEGs (A WARNING pages) -> XOR of the three outguess payloads -> transposition -> "GOOD WORK / ULTIMATE TRUTH IS THE ULTIMATE ILLUSION / JOIN US AT FV7LYUCMEOZZD5J4ONIO" (note: final 'n' of onion missing).
- Anomaly: missing 'N' in "ONIO" (Cicada typo or padding/column artefact) - small, logged since owner wants anomalies.
- Already in corpus? likely yes (standard).

### B-023
- Source: https://blog.threatstack.com/cicadas-security-part-2-when-a-verified-pgp-key-takes-you-on-a-trip-to-the-desert
- Author/date: Toni Noble, 2017-04-19
- Category: meta-fact
- Text: unsigned 2017 4chan /x/ post "35.285827, -115.68463 popfilesxuru7lsr.onion/~truth7/7111317192329.png" (Mojave Desert) not PGP-signed; Cicada key ID 7A35090F. No LP.
- Already in corpus? threatstack 0 hits; the 7111317192329 fake is likely in corpus via reddit.


---
## Continuation run (2026-09-30)

### B-024
- Source: https://infocondb.org/con/def-con/def-con-31/cracking-cicada-3301-the-future-of-collaborative-puzzle-solving ; https://forum.defcon.org/node/246097 ; video https://www.youtube.com/watch?v=EU1ftYdZkkI
- Author/date: Taiiwo, Artorias, Puck, TheClockworkBird (CicadaSolvers), DEF CON 31, 2023-08-10, 45 min
- Category: meta-fact
- Text: "This talk will explore the ongoing efforts of the CicadaSolvers community to solve Cicada3301's Liber Primus, a book of elder futhark runes [sic] and codes that has challenged cryptographers and puzzle-solvers since 2014." References cited: CicadaSolvers Discord and Wiki; "Previous DEF CON talk by community member Nox Populi"; an Ars Technica article on "their 2016 Tor research".
- Slides/video content: NOT obtained (media.defcon.org, scribd mirror, YouTube and transcript services all blocked, see BLOCKED.md). Only embed of the video is in corpus (cicadasolvers wp_pages_p2.json).
- Pages: none specific. Testable: n/a. Already in corpus? embed only (yes), content no.

### B-025
- Source: https://worklizard.com/cracking-the-code-of-cicada-3301/
- Author/date: WorkLizard (docuseries page), 2019-08-19
- Category: meta-fact
- Text: 4-episode documentary "Cracking the Code of Cicada 3301" (IMDb tt35608746). Ep.1: "Suddenly, more mysterious codes appeared - including a 58-page book of runes known as the 'Liber Primus.'" Ep.2: "a band of online collaborators - Marcus Wanner, Nox Populi, OneCool, Brother Box and Shadow Walker - try to decode the 'Liber Primus,' a 58-page book of runes that is key to solving Cicada."
- Note: solver handles OneCool, Brother Box, Shadow Walker named as LP decoders (could be searched in corpus for their LP notes).
- Already in corpus? unknown (worklizard 0 hits expected).

### B-026
- Source: https://gist.github.com/nkwgrbibtkfnsvsn/ecae0ac3acaf8e67df4087bf694b0d69
- Author/date: nkwgrbibtkfnsvsn, last activity 2023-01-08
- Category: meta-fact (credibility of a public figure)
- Text: "NoxPopuli is not a winner of 2012": argues the PGP message shown in Nox Populi's video "is not from Cicada 3301, but FOR Cicada 3301" (key ID 4D390ECF671DDEB1 extracted from the packet = recipient key), "SO IT IS A FAKE"; bonus: signature text allegedly copied from a wiki article.
- Relevance: weighs any LP claims attributed to Nox Populi. Testable: yes (pgpdump of the packet shown in the video).
- Already in corpus? unknown.

### B-027
- Source: https://ciphermuseum.com/ciphers/cicada-3301.html
- Category: meta-fact (media error)
- Text: "the first 19 pages of which have ever been decrypted"; "the Liber Primus rune system appears to be a custom Anglo-Saxon-styled runic encoding of English with an as-yet-unknown additional cipher layer". (19 is not the usual count; typical counts are LP1 16/17 images + LP2 56-57 solved.)
- Already in corpus? no.

### B-028
- Source: https://books.google.com/books/about/The_Complete_Liber_Primus.html?id=4XiptQEACAAJ
- Author/date: Antonio Kowatsch (ed.), CreateSpace, 2018, ISBN 9781987441260
- Category: meta-fact (book)
- Text: "This is the complete Liber Primus from the Cicada 3301 crypto puzzle. The additional pages from later stages are also included in chronological order. This book is primarily meant for decorative purposes due to the lack of embedded metadata." Page count 76 (i.e. roughly the 75 LP images + title/extra; no commentary).
- Relevance: print reproduction only; no analysis. Also listed: a newer book "Cicada 3301: Inside the Internet's Greatest Unsolved Puzzle - Codes, ... Unexplained" (Amazon UK ASIN B0FNW9SFJ2, ~2025) - page blocked by robots, content unknown.

### B-029
- Source: https://therealsamizdat.com/2019/08/30/cicada-files-ghost3301-interview/ (raw/samizdat_ghost3301_interview_2019.md)
- Author/date: gHOST3301 (Dustin757) interviewed by Esteban Trujillo de Gutierrez, 2019-08-19
- Category: claim (unverified insider claim) / hint-interpretation
- Text: LP created by many people so "not one person knows all the steps"; clear-text template existed "before it was translated over to runes"; "I have seen the .pdfs of the runes before, about 37 pages before they were encrypted" [24:37]; "page 56 and also page...seven (7)" connected to constellations [48:14]; "Unless you have a PGP signature, it's not legit".
- Pages: 56 and 7 (numbering unclear; 56 probably LP2 56.jpg; "7" could be LP2 7.jpg). "37 pages" of runes pre-encryption.
- Testable: weakly: look for star-map / constellation geometry in dot patterns of 7.jpg and 56.jpg (cf. B-001 five dots on 7/23/56 - same two pages!). Credibility low (self-proclaimed insider, no PGP).
- Already in corpus? unknown (gHOST3301 to grep).

### B-030
- Source: https://podcasts.apple.com/by/podcast/the-worlds-hardest-puzzle/id1654508940
- Author/date: Tommie Trelawny & Nicky Anderson, "The World's Hardest Puzzle" season 2 (~2024)
- Category: meta-fact (podcast)
- Text: Ep.4 "We Shall Await You There": "Tommie joins the Cicada Solvers Discord community to assess progress on the Liber Primus". Ep.6 "The Key is All Around You": Nicky contacts someone claiming to be Cicada's founder. Show notes contain no LP specifics.
- Already in corpus? unknown.

### B-031
- Source: https://zenodo.org/records/19244392 (also 19244391), DOI 10.5281/zenodo.19244391
- Author/date: Kaoru Aguilera Katayama, 2026-03-26
- Category: meta-fact (authentication; academic preprint)
- Text: "On the Forgery of Cicada 3301 PGP Signatures via SHA-1 Collision Attacks": "All verified Cicada 3301 PGP-signed messages employed SHA-1 as the digest algorithm" and are now "practically forgeable" after SHAttered (Feb 2017); suggests the timing of the final verified message (April 2017) may indicate Cicada's awareness of the weakness.
- Relevance: any post-2017 "signed" LP hint could in principle be a chosen-prefix forgery; also supports reading April 2017 message as a deliberate endpoint. Testable: check digest algo (hash algo id 2 = SHA-1) in all signed LP-era messages; check 2017 message.
- Already in corpus? no (19244391 0 hits expected).

### B-032
- Source: https://www.lemmi.no/p/cicada-3301 (LEMMiNO video source list)
- Category: meta-fact
- Text: source list dates "Liber Primus" Imgur upload as "May 3, 2014"; "In 2016, Cicada released another cryptic message which appear to encourage a closer examination of the Liber Primus" (2016-01-06, archived on InfoTomb).
- Note: May 3 2014 likely the date of the Imgur album of the LP images used by LEMMiNO, not the release date. Already in corpus? 2016 message yes; lemmi source list unknown.

### B-033
- Source: https://www.60out.com/blog/unsolved-mystery-cicada-3301-cypher ; https://esovitae.com/cicada-3301-deciphering-the-webs-greatest-mystery/ (Riley Tanaka, 2026-05-07)
- Category: meta-fact (generic 2025-26 journalism)
- Text: esovitae: "Most archives count it at 58 to 74 pages"; "uses a rotating set of cipher schemes, including Vigenere, Atbash, totient-based shifts, and what appear to be one-time-pad fragments"; "no community-wide consensus exists on whether the unsolved pages encode a continuous message or whether the keys themselves were intentionally withheld". 60out: generic.
- Testable: no. "one-time-pad fragments" is not a known community fact (possibly confusion with the running-key/'OTP' hypothesis).

### B-034
- Source: https://cmbsolver.com/liber-primus-viewer/
- Author/date: cmbsolver, viewer live 2026-09-30
- Category: observation-page (section structure)
- Text: section dropdown verbatim, in order: "Section 0-2", "Section 3-7", "Section 8-14", "Section 15-22", "Section 23-26", "Section 27-32", "Section 33-39", "Section 40-53", "Section 54-55", "Section 56", "Section 57" (11 sections; LP2 image numbers 0-57). Views: image, "Text with Line Breaks", "Text without Line Breaks", "Runeglish".
- Cross-link: B-001 (five dots on pages 7, 23, 56) and B-029 (gHOST: pages 56 and 7 "constellations"): 7 is the LAST page of section 3-7, 23 the FIRST of 23-26, 56 its own section. So the five-dot marks may sit at section boundaries, not arbitrary.
- Testable: yes; compare section starts/ends with where quincunx / section-end marks occur in the LP2 transcription; check section lengths (3,5,7,8,4,6,7,14,2,1,1 pages) for structure (3,5,7 are primes; 3+5+7=15).
- Already in corpus? section split is standard community knowledge (likely yes in transcription files); the viewer as a source: no.

### B-035
- Source: https://cmbsolver.com/2025/11/28/why-llms-wont-crack-hard-puzzles-and-what-theyre-actually-good-at/ ; https://cmbsolver.com/2025/10/26/list-of-skills-you-should-know/
- Author/date: cmbsolver, 2025-11-28 / 2025-10-26
- Category: meta-fact
- Text: "if you feed it the runes of Liber Primus and ask for a solution, it will produce something - likely wrong". No new LP observations. (Blog index checked 2026-09-30: no posts after 2025-11-28.)

### B-036
- Source: https://hn.algolia.com/api/v1/search?tags=comment,author_owarida&query=cicada (Joel Eriksson = HN "owarida")
- Author/date: owarida, 2013-12-08 (objectIDs 6871192, 6871258)
- Category: meta-fact
- Text: "The primes in question = 509, 503 and 3301. 509 and 503 was the width and height of the image." Points to clevcode write-up (2012). No LP content from Eriksson found in blogs; his clevcode write-up covers 2012 only (already in corpus). Also a Montreal Gazette article interviewed him (2013).
- Already in corpus? clevcode yes; HN comments unknown.

### B-037
- Source: search hit https://www.youtube.com/watch?v=_5jCATy9Yx0 "CicadaCast - Episode 02: TOR, The Deep Web Hash and Onion V2 ..."
- Category: meta-fact (podcast series pointer)
- Text: a "CicadaCast" podcast series exists with an episode on TOR, the deep web hash and onion v2 (relevant to whether the 56.jpg DWH page can still exist after onion v2 deprecation). Not fetched (YouTube 429); left to social-video lane.

### B-038
- Source: https://connortumbleson.com/2024/12/23/the-cicada-3301-mystery-puzzle-3-solve-part-4/ (raw/connortumbleson_puzzle3_part4_2024-12-23.md)
- Author/date: Connor Tumbleson, 2024-12-23
- Category: observation-number / anomaly (blog error) / meta-fact
- Text: gives the three OpenPuff magic squares (password "33011033", 50% bit selection) and labels both the 7x7 and second 5x5 "sum: 1103". Verified locally (2026-09-30): all rows/cols/diagonals of those two sum to 1033, the first 5x5 to 3301. So "1103" is the blog's typo (1103 is itself prime; 1033 reversed = 3301). Also verified: all three squares are 180-degree point-symmetric (a[i][j] = a[n-1-i][n-1-j]), centres 809 (5x5/3301), 331 (7x7), 91 (5x5/1033); middle row of each is a palindrome.
- Other facts: pages 10-13 from nested JPEGs at ut3qtzbrvs7dtvzp.onion; pages 14-16 after submitting the squares; "firfumferenfe" key with skip indexes 65 and 76; ky2khlqdf7qdznac.onion showed the full 75-page LP.
- Pages: LP1 (images 10-16 in his numbering)
- Testable: the symmetric-square structure is testable as a key pattern (e.g. use rows/cols of 7x7 as shift sequences over an LP2 section of 49-rune blocks). Already in corpus? the squares yes (1033 many hits); the symmetry/1103 typo note: unknown.

### B-039
- Source: https://www.uatrav.com/lifestyles/a-flyer-linked-the-uofa-to-one-of-the-internet-s-deepest-mysteries-14-years/article_28497ecb-e80d-4f33-abcd-3af8755a871b.html
- Author/date: Arkansas Traveler (UofA student paper), ~2026 ("14 years" after 2012 flyer)
- Category: meta-fact / solver interview
- Text: interviews Grant Kortfelt (WPI CS student, CicadaSolvers since 2019) and Tran Phuong (UALR cryptography professor). "The unsolved pages of the 'Liber Primus' are far more difficult than the solved pages"; Kortfelt's theory: "the Cicada organization made the 'Liber Primus' unsolvable to effectively end the puzzle"; "We're really grasping at straws". Last confirmed message April 4, 2017 [sic; usually cited as April 2017].
- Also: a 2012 flyer location at University of Arkansas (Fayetteville) is the article's hook.
- Already in corpus? no.

### B-040
- Source: https://harryman62979.blogspot.com/2021/05/seriously-25-truths-about-cicada-3301.html
- Category: meta-fact (SEO spam compilation)
- Text: "In the liber primus, 3301 left us four sets of instructions (possibly more that have yet to be discovered)"; "The gematria values themselves currently have not been useful in solving the liber primus". Scraped phrases; no original content.

### B-041
- Source: https://finance.yahoo.com/news/over-silence-mysterious-online-puzzle-220615265.html (syndicated news piece, Jan 2016)
- Category: cicada-primary-quote / meta-fact (solver quotes)
- Text: 2016-01-05 message: "Liber Primus is the way. Its words are the map, their meaning is the road, and their numbers are the direction." LP described as "a nearly-60-page book of runes". Solver quotes: Soulseekah: "[The] runes puzzles sucked, too many ways to interpret them, too many possibilities to hide data in them." Jordan Thompson: LP "felt like a slap in the face to those who thought they'd made it through"; later "I can't say [the runes are] solved yet, but this time I do only think it's a matter of time." Marcus Wanner: the runes "kinda flew in the face of" the rigorous design.
- Relevance: "their numbers are the direction" (words = map, meaning = road, numbers = direction) - the canonical hint; the quote is standard and in corpus. Solver quotes new.
- Already in corpus? 2016 message yes; quotes unknown.

### B-042
- Source: https://people.math.harvard.edu/~knill/various/darkweb/index.html
- Author/date: Oliver Knill (Harvard math), 2021-03-17
- Category: observation-number
- Text: "the sum of the first 3301 positive repunits is a 3301 prime number and this is the smallest prime for which this happens" [sic].
- Verified locally 2026-09-30: S(n) = sum_{k=1..n} R_k = (10^(n+1) - 10 - 9n)/81; S(3301) has exactly 3301 decimal digits and passes a base-3 Fermat test (probable prime). So the meaning of the claim: S(3301) is a 3301-digit (probable) prime, and 3301 is the smallest prime p with S(p) prime having p digits (local scan n=14..3301 with trial division + base-2 Fermat: only probable-prime hits are n=2497 (= 11*227, composite index) and n=3301; so 3301 is the smallest PRIME index, consistent with Knill. S(2497) and S(3301) have 2497 and 3301 digits).
- Relevance: a numeric property of 3301 (Cicada's number); possible reason for choosing 3301; repunit/digit-sum patterns could matter for totient-style keys. Testable: yes (done in part).
- Already in corpus? "repunit" unknown.

### B-043
- Source: Jonathan Lundberg, "Cicada 3301: internets storsta mysterium" (Swedish book, 2025-01-29, 293 pp, ISBN 9789180662192); press: https://www.nyteknik.se/tech/runor-chiffer-och-andliga-manifest-fortjanat-epitetet-internets-storsta-mysterium/4326440 ; https://www.lundagard.se/2025/04/08/jonathan-lundberg-graver-i-internets-storsta-mysterium/ ; raw/lundberg_book_press_2025.md
- Category: meta-fact (book) / hint-interpretation
- Text: Lundberg obtained "over one million" chat messages preserved by user "Ymgve" (2013-2016 IRC logs); consulted a runology professor: the LP runes are "a very specific set not commonly found in literature"; "Of seventy-five pages in Liber primus, nineteen have been solved"; "Right now they are interested in what progress has been made regarding the book" (context suggests the people he suspects/contacted); names (in book) a suspect who denies being 3301.
- Relevance: (1) the Ymgve log archive (2013-2016) may contain contemporaneous LP-release discussion not in corpus; (2) "19 solved" is a count used by some (LP1 17 images + 56 + 57 = 19?), matching ciphermuseum (B-027). (3) Book content itself not accessible here (Swedish, commercial).
- Testable: check corpus IRC logs for Ymgve; ask whether LP1 counted as 17 pages incl. 107/167/229.jpg extras.
- Already in corpus? Ymgve: to check; Lundberg: unknown.
