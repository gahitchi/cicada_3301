# Findings — FORUMS, WIKIS and Q&A lane (swept 2026-09-28)

Page numbering: "N.jpg" = LP2 image/page number (0.jpg–57.jpg); LP1 pages named by title/image (e.g. 06.jpg = "A Koan").
Overall result: forum/Q&A space outside the already-held corpus (uncovering-cicada export to 2026-08-19, cicadasolvers WP dump to 2026-08-19, boards.net 1-75, reddit) holds very little new LP-specific technical material. The main new material is post-export edits on cicadasolvers.com and a handful of claims/meta items.

---

### F-001 — cicadasolvers wiki: delimiter-typing added to LP1 transcriptions (Sept 2026)
- Source: https://www.cicadasolvers.com/wp-json/wp/v2/media?orderby=date&order=desc ; pages lp1/welcome-pilgrim, a-warning, a-koan, the-primes-are-sacred, welcome-pilgrim-2, liber-primus-page, intus (modified 2026-09-02..09-05)
- Author/date: CicadaSolvers wiki editors, 2026-09-02..05
- Category: meta-fact / observation-page
- Text: new glyph images uploaded 2026-09-05: "red11dot", "inlinered11dot", "redmiddot", "inlineredmiddot", "INLINEMIDDOT", "inlineblack4dot" — i.e. the wiki now distinguishes delimiter types (red vs black, "11-dot", "4-dot", middot) inline in LP1 texts. Welcome-Pilgrim page now shows "Deciphered Text (Diplomatic)" vs "(Delimited)"; note: "The two-dot delimiters appearing as ':' function roughly equivalent to commas".
- Pages: LP1 (00–16 images)
- Testable: yes — catalogue every delimiter glyph type/colour per page in LP1 and LP2 images and check whether the same typology occurs in the unsolved pages at positions consistent with punctuation (clause ends) — a structural crib.
- Already in corpus? no (the 2026-08 dump pre-dates these edits; corpus has delimiter/interpunct/middot pages but not these images or re-edited LP1 pages).

### F-002 — 15.jpg Number Square Reconstruction ("two phase transformation")
- Source: https://www.cicadasolvers.com/wiki/liber-primus/lp2/15-jpg/ (mod 2026-09-04); media /wp-content/uploads/2026/08/15jpg_full_two_phase_transformation.gif (uploaded 2026-08-22, 1365x2048)
- Category: observation-page / method-proposal
- Text: accordion "15.jpg Number Square Reconstruction" containing a full-resolution GIF "15jpg_full_two_phase_transformation.gif". Square page further reading: boards.net thread 35 (Fibonacci-prime spiral & Zeckendorf's theorem), fandom "Onion 7: numbers on page 15", reddit r/codes 4oz0fv, imgur LDLqgsW.
- Pages: 15.jpg (LP2)
- Testable: yes — download the GIF (www.cicadasolvers.com/wp-content/uploads/2026/08/15jpg_full_two_phase_transformation.gif) and compare its reconstructed square with the known 15.jpg square numbers.
- Already in corpus? no (GIF and accordion post-date dump).

### F-003 — A KOAN page (06.jpg) ends mid-word "HE ASKE"
- Source: https://www.cicadasolvers.com/wp-json/wp/v2/pages?slug=a-koan (mod 2026-09-02)
- Category: anomaly / observation-page
- Text: last line on 06.jpg transcription: "WHO ARE YOU WHO WISHES TO STUDY HERE" HE ASKE — the word ASKED is split across the page break.
- Pages: LP1 06.jpg / next image
- Testable: yes — confirms page breaks are not at word boundaries; relevant to whether LP2 page boundaries can split words (e.g. treat consecutive unsolved pages as a continuous stream for key/interrupter alignment).
- Already in corpus? yes (text present in cicadasolvers dump); logged as anomaly.

### F-004 — cicadasolvers LP2 page (2026-09-03): section scheme unchanged, restated
- Source: https://www.cicadasolvers.com/wiki/liber-primus/lp2/
- Category: meta-fact
- Text: "56.jpg and 57.jpg are solved, leaving 56 pages unsolved (0.jpg – 55.jpg)". Sections: 0-2 Sign post & Cross; 3-7 Spirals; 8-14 Branches; 15-22 Mobius; 23-26 Mayfly; 27-32 Wing & Tree; 33-39 Cuneiform; 40-53 Spiral Branches; 54-55 Spiral & Dead Tree; 56 Deep Web Hash; 57 Parable. Adds link to DEF CON 31 talk.
- Already in corpus? yes (sections); new: page list, DEF CON link.

### F-005 — DEF CON 31 talk slides by CicadaSolvers leads (unreached)
- Source: media.defcon.org ".../Taiiwo Artorias Puck TheClockworkBird - Cracking Cicada 3301 The Future of Collaborative Puzzle-Solving.pdf" (Aug 2023)
- Category: meta-fact (primary community source)
- Text: title only; slides could not be fetched (robots / curl 403).
- Testable: n/a — HIGH PRIORITY manual download; likely contains the Discord community's consolidated LP statistics / ruled-out methods.
- Already in corpus? unknown (not found by grep for "DEF CON 31"/"Cracking Cicada").

### F-006 — "2025 FF Rune League" results
- Source: https://www.cicadasolvers.com/fun/ (mod 2026-08-30), media runeleague25.jpg
- Category: meta-fact
- Text: CicadaSolvers "2025 FF Rune League Results" (image); page also hosts 3301-Interconnectedness.mp3.
- Testable: no (community activity). Already in corpus? no (image new).

### F-007 — Claimed solution: 0.jpg–2.jpg via Futhark + Bazeries cipher, key "liber primus"
- Source: https://cicada3301solvedcom.wordpress.com/2023/10/21/liber-primus-solved/
- Author/date: solver3301, 2023-10-21 (updated 2023-11-09)
- Category: claim-solution
- Text: method "Anglo-Saxon Futhark" transliteration then "Bazeries cipher" with keyphrase "liber primus"; claimed plaintext begins "congratulations you have found the first key the key to cicada is liber primus one of five books constructed to form a complete work..."; author's own caveat "This decipherment has not been verified... valid concerns about the accuracy", AI involvement.
- Pages: LP2 0.jpg, 1.jpg, 2.jpg
- Testable: yes — Bazeries = two-part (numeric key -> reversal groups + Polybius-type substitution); implement with key "LIBER PRIMUS" over the 29-rune alphabet / latin transliteration of 0-2.jpg and check if the claimed plaintext is reproducible; expect failure (plaintext looks LLM-generated).
- Already in corpus? partial — user "solver3301" appears in the fandom export (ns2 / export_cur_01640), but "Bazeries" does not occur anywhere in /external.

### F-008 — Attribution claims: MGO Visual Studios / Priory of Sion / sevens.exposed
- Source: https://cicada3301solvedcom.wordpress.com/feed/ ; 4chan /sci/ 16035077 (2024-02-20, warosu)
- Author/date: solver3301 2023-10-20 .. 2025-04-20; anonymous 2024-02-20
- Category: meta-fact (unverified claim)
- Text: Cicada/sevens.exposed "Deprogramming" videos attributed to "MGO Visual Studios", "a small italian media group with direct ties to several masonic organizations", "subsidiary of Prieure de Sion", "Grande Oriente d'Italia"; "Cercle Sigebert 4" logo in deprogramming video; March 2025 post names Arturo Tafoya (aka Lestat) and Thomas Schoenberger (music). Also: Priory sought "cryptographer capable of deciphering sacred runic parchments discovered in a crypt at the Church of Rennes Le Chateau". LP vs Priory "Spiritual Awareness" webpage "thematic and stylistic similarities".
- Testable: weakly — compare LP1 plaintext phrases with the Priory "Spiritual Awareness" text for verbatim reuse.
- Already in corpus? no ("MGO Visual", "Prieure" not found).

### F-009 — Google Analytics ID shared between old Cicada site and a CISO's personal site (claim)
- Source: https://news.ycombinator.com/item?id=37157750 (via hn.algolia items API)
- Author/date: IAmGraydon, 2023-08-17
- Category: meta-fact (unverified)
- Text: "They sloppily used a single Google Analytics ID on 2 sites, one of them being on an old version of the Cicada3301 site which had been snapshotted by archive.org before they realized their mistake and removed it. I was able to reverse search this ID and found it was also in use on the personal website of a cryptography/security expert who was the Chief Information Security Officer of a contractor who primarily does work for big three-letter agencies in the US. I contacted him on LinkedIn and he denied it". No writeup ("didn't want to dox"). Repliers: domain may have been a fan site.
- Testable: yes, in principle — scan Wayback captures of Cicada-era domains for "UA-" analytics IDs (web-archive lane).
- Already in corpus? no.

### F-010 — Early (Nov 2014) outside-forum post of LP page 1 transliteration
- Source: https://www.tapatalk.com/groups/crypto/liber-primus-t1073.html
- Author/date: Johnsmith, 2014-11-10
- Category: observation-page (historical)
- Text: "around 60 pages of this written in runic and when translated it looks allot like a crypt"; "there's no clue as to how its encrypted and its not one of the very obvious ones"; "those that did [solve] don't want to share"; page 1 given as "S-H-E--G-M-IA-F S-Y-E-NG-C. TH-J-G-AE F-J-OE"...
- Pages: "page 1" (probably an LP2 page, ambiguous)
- Testable: yes — match the transliteration to a page to see which transcription (and which rune->latin map) circulated in 2014; the "--" double hyphen may mark a double rune/delimiter.
- Already in corpus? no.

### F-011 — "Know This" magic square sums 1033 (restated on /sci/)
- Source: https://warosu.org/sci/thread/8664783 (2017-02-10)
- Category: observation-number
- Text: rows/columns sum to 1033, "the trace is also 1033"; 1033 is prime and 3301 reversed; paper linking magic squares to cryptography offered as key idea.
- Pages: LP1 "Know This" page (not LP2)
- Already in corpus? yes (1033/magic square on fandom export).

### F-012 — "Liber Primus Updates 2025" (fandom) — content as last seen
- Source: https://uncovering-cicada.fandom.com/wiki/Liber_Primus_Updates_2025 (live: 402); corpus rev 2025-08-19
- Category: observation-page (unverified claim)
- Text: "All pages of liberprimus appear to haven either encrypted outguess data or concealed outguess data." "the square and rectangle black dots are constant in position and shape they either represent data that is constant like a signed gpg key or are apart of an obfuscation technique." (image: Liberprimus 57 outguess.jpg)
- Testable: yes — run outguess -r on all 0-57.jpg and check the claimed constant black dots positions across pages.
- Already in corpus? yes; no later revision could be checked (fandom unreachable). Last corpus revision of any wiki page is 2026-08-19 (User blog:RadiantWallaby345/Potential new lead from 2024), so post-export window is only ~40 days.

### F-013 — Wiki gap: Talk:Liber_Primus_Unsolved_Pages exists but is not in the export
- Source: search index hit https://uncovering-cicada.fandom.com/wiki/Talk:Liber_Primus_Unsolved_Pages
- Category: meta-fact (corpus gap)
- Text: page exists (title only). Corpus _ns1.json allpages listing is truncated ("continue" token) and so are _ns2/_ns6; talk pages after "2016_Puzzle/@comment..." were not exported.
- Testable: n/a — re-run allpages with apcontinue for ns1/ns2/ns6 when fandom is reachable.
- Already in corpus? no.

### F-014 — Paid "full decipher" claim (scam-pattern)
- Source: https://warosu.org/sci/thread/11955665, 2020-07-30
- Category: claim-solution (no content)
- Text: "Remember that book? I deciphered and translated all of the 57 pages. Curious? 0.3301 BTC to: bc1qnjq4z76egl2gm6dm43xwt8mcvqsczdwvx2z442"
- Testable: no plaintext given. Already in corpus? no.

### F-015 — Third-party 2026 puzzle using "3301 = the unsolved first book"
- Source: https://warosu.org/sci/thread/17056775 (2026-09-18/19)
- Category: meta-fact (noise but recent)
- Text: "this address is full. you have 24 hours." Solver: "'The first book…unsolved' 3301, apparently referring to Cicada's Liber Primus"; 3624368 x 3301 x 10851 = 129821784671568 -> BTC privkey -> Solana 2CTCmmm2K33WVSrBhFEgSviqUxhFrJKdoXcLutqE8Qjy; "Astra won."
- Not LP content; logged so it is not mistaken for a Cicada event. Already in corpus? no.

### F-016 — "Infinity symbols in the Liber Primus" (/biz/)
- Source: https://warosu.org/biz/?task=search2&search_text=liber+primus post 50415974, 2022-07-18
- Category: observation-page (vague) 
- Text: "Notice the infinity symbols in the liber primus." (in context of ICP/Ethersec rumours)
- Testable: check LP images for lemniscate/figure-8 motifs (Mobius section 15-22 has Möbius strips). Probably refers to Möbius drawings. Already in corpus? no (phrase), concept yes.

### F-017 — LP attributed "12/21/2017 spike" prediction (/biz/)
- Source: warosu /biz/ post 7540959, 2018-02-10
- Category: claim (false/unsourced)
- Text: "I'm just repeating what's in the liber primus. Their other prediction about a big spike around 12/21/2017 came true, so I'm curious to see what happens in 2020." No such passage is known in solved LP text. Already in corpus? no.

### F-018 — "Odd images" when LP file opened in WordPad (/sci/)
- Source: https://warosu.org/sci/thread/10904085, 2019-08-20
- Category: anomaly (vague)
- Text: OP reports "odd images" viewing the file in WordPad (suggests embedded/stego data). No specifics.
- Testable: weakly (binary inspection of jpgs — already standard). Already in corpus? no.

### F-019 — "Gematria Primus, but the words have multiple ciphers applied" (/sci/)
- Source: warosu /sci/ 9882053, 2018-07-20
- Category: hint-interpretation (folk)
- Text: "there is a cipher called Gematria Primus, but the words have multiple ciphers applied to them" – asks whether frequency analysis works. Already in corpus? concept yes.

### F-020 — Joel Eriksson on primes 509, 503, 3301 (2012)
- Source: HN comment 6871192 (owarida), 2013-12-08
- Category: meta-fact (2012 puzzle)
- Text: "The primes in question = 509, 503 and 3301"; writeup clevcode.org/cicada-3301/. Already in corpus? likely (2012 walkthroughs).

### F-021 — Post-solve private math question (2012/13)
- Source: HN comment 8548954 (ameister14), 2014-11-03
- Category: meta-fact
- Text: "After you got a message on the e-mail account you made using TOR, you were asked a more complex mathematical question, and told not to tell anyone what it was, as they were tired of ircs and skype groups solving everything." Already in corpus? unknown.

### F-022 — 2004 MUMS puzzle hunt / Assange parallels
- Source: HN 40377039 (2024-05-16, ziddoap / onychomys), warosu /sci/ 16936315 (2026-03-27), /lit/ 24996019 (2026-01-05)
- Category: meta-fact (authorship theory)
- Text: parallels between Melbourne University Maths & Stats Society 2004 Puzzle Hunt ("Sleuth", "Cacophony") and Cicada: factoring, Caesar shifts, music notation, mystical narrative. Source article wondrousnet.blogspot.com/2022/11/cicada-3301-solution.html (blogs lane).
- Already in corpus? unknown.

### F-023 — boards.net forum status
- Source: https://cicada3301.boards.net/ (live 2026-09-28)
- Category: meta-fact
- Text: last activity 2024-05-07 ("Last to decode not first" by my_name; "Why is solving hard? Why so little information on failures?" by name); "How To Decrypt the Runes 3: The Vigenère cipher" 2024-03-24; "QR codes" seandraven 2023-12-12; "The Fibonacci-Prime-Spiral & Zeckendorf's Theorem" mortlach 2023-08-19. No new threads since corpus capture.
- Already in corpus? yes (boards_net_live threads 1-75).

### F-024 — other community sites checked
- liberprimus.webnode.page ("3301 - PRIMUS SOLVERS", 2023-01-19): tool list only; states "The only thing we know about the unsolved pages so far is the 'frequency analysis.'" — no claims.
- mortlach/Liber-Primus-Rune-Decrypting (GitHub; cloned): key-generator for f(plaintext,key) mod 29 with "all possible interrupters, gematria rotations and defined plaintext rune transpositions"; companion repos Liber-Primus-Crib-Assist, Is-It-Runeglish. Not in corpus MANIFEST — flag for code lane.
- scream314/cicada3301 (GitHub; cloned; last commit 2023-06-02): liber_primus.md (2052 lines; per-page keys, outguess, line-sum primes e.g. A WARNING lines 757*,1009*,691,353*,769*,911,1051,859,677), hints_never_used.md, pages_and_ciphers.md. Not in corpus MANIFEST — flag for code lane.
- Already in corpus? no (both repos).

### F-025 — Hacker News / Tildes / Lemmy / Something Awful / LessWrong / Kaggle: nothing LP-technical
- HN: ~65 Cicada stories 2013-2026, only 3 LP-mentioning comments (jtriangle 2024-02-05 "isn't anywhere near solved yet"; rmrfstar 2020; f47h3r 2018 sevens.exposed / 1711141131131.xyz / "Z 3301"). Tildes JoshuaJ 2023-06-22 generic. SA thread 3964635 (2019) no LP. Lemmy/LessWrong/Kaggle nothing.
