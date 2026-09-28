# Reddit lane findings (Liber Primus web sweep)

Corpus note: the project holds only STATS of held reddit dumps (external/community/dukotah-C/reddit/HELD_DUMPS_STATS.json: r/cicada posts to 2026-08-09, comments to 2026-07-20; r/a2e7j6ic78h0j; r/cicada3301 1 post). The jsonl files themselves are NOT in /mnt/project-files, and r/CicadaSolvers is not covered at all. So r/cicada items are marked "held-dump (not present)" and r/CicadaSolvers items "no".
Page numbering: "N.jpg" = LP image number (0.jpg..74.jpg in the common 75-image set); "LP2 page" = unsolved-section page numbering, where stated.
Source URL form: https://www.reddit.com/r/<sub>/comments/<id>/ (reddit itself blocked; text retrieved via arctic-shift API).

## R-001
- Source: r/CicadaSolvers g00mzs — Artorias3301, 2020-04-12
- Category: observation-number / method-proposal
- Text: 15.jpg number square read as differences from 3301: red 3299 (only red and only prime entry, 3301-3299=2=P0); 3298->3 (P1), 3296->5 (P2) ... following the spiral of decreasing value gives prime ORDERS {0,1,2,3,5,8,13,21,34,55,89,144,233,377} (Fibonacci). "Anomalous completion": last two entries 1206 and 4516 break the pattern; using 3301+entry gives primes 4507, 7817 = prime orders 610, 987. References Mortlach calypne thread 80 (Fibonacci prime spiral / Zeckendorf).
- Pages: 15.jpg (number square)
- Testable: yes — check pi(3301-x) for each entry; check 4507/7817 prime indices.
- In corpus: unknown (Mortlach's boards.net analysis likely in boards.net captures)

## R-002
- Source: r/cicada 1lrwmb9 — itwasanexperience (= 7he5haman), 2025-07-04
- Category: observation-number / hint-interpretation
- Text: "each of the three magic squares has a hidden 'magic diagonal' which yields either a 3301 or 1033 value. There is a different transformation for each square's magic diagonal... Provide some substance to why we were asked to KNOW the squares (§4.1)... Explain why the squares have rotational symmetry (§4.6)... possible explanation for the WIDSOM 'typo' (§5.4)... why Onion 5 is brimming with numbers-and-their-reversal, even when the numbers are not emirps (§6)... entry point into the Onion 6 OutGuess four-square enigma (§9)... loose explanation for the three prime.jpg names at the end of LP1 (§10.6)... links to Post-2014 (§11)." Full document in the Cicada Solvers Discord solving-forum.
- Pages: magic-square pages (LP1 square, 2014 onion squares), WIDSOM page, end of LP1 prime-named jpgs
- Testable: yes — the image (not retrieved) gives the transformations; recompute diagonals.
- In corpus: held-dump (not present)

## R-003
- Source: r/CicadaSolvers mmdpj9 (comments) — 7he5haman, 2021-04-07
- Category: anomaly / observation-number
- Text: "Recall that index = 221 was 'skipped' when 56.jpg was decrypted... Turns out the distance from the bottom of the last line of runes to the top of the highest dot is exactly 221 pixels. The 'skipped' rune was an F (GP value = 2). Per the posted image, the dots in 56.jpg were shifted by 2 (after being flipped), when compared to the ones in 7 and 23.jpg. It's almost as if the dots are spelling out which rune would be skipped... the dots also having prime values (per the image), with one of them being the prominent 761."
- Pages: 7.jpg, 23.jpg, 56.jpg (5-dot patterns)
- Testable: yes — measure pixel distance in 56.jpg; compare dot coordinates across 7/23/56 (flip + shift 2).
- In corpus: unknown (not in held dumps; CicadaSolvers not covered)

## R-004
- Source: r/CicadaSolvers hipsi3 (+comments) — 7he5haman, 2020-06-30
- Category: observation-page / hint-interpretation
- Text: "The 5 dots look similar to the Cassiopeia constellation. (6th dot in the middle is the centroid of the other 5 dots.)" Comments: "the GP sum of 'cassiopeia' is 540, which is the number of degrees of a pentagon... Maybe 'Cassiopeia' is the key for that section?!"; star names Epsilon, Delta, Gamma (centroid), Kappa, Alpha, Beta "which, per GP, form three pairs of consecutive runes: K & G - 5th and 6th runes, B & E - 17th and 18th runes, D & A - 23rd and 24th runes". Classic_Bar: looks like a flipped simplified Big Dipper.
- Pages: 5-dot pages (7, 23, 56.jpg)
- Testable: yes — try CASSIOPEIA as Vigenere key on the sections after dot glyphs.
- In corpus: unknown

## R-005
- Source: r/CicadaSolvers gz53gc (+comments) — 7he5haman, 2020-06-08
- Category: anomaly
- Text: "The 'teeth' of the skipped F rune on page 56 appear to fit together" (image, colour-coded blues/yellows fit together; "the pattern repeats again from the second half of the top blue oval onwards"); "all three 'F' runes on that line have this property." Mr_Piggens: jagged edges could be rendering of rotated rectangles on pixel grid; Kreetcha: Bresenham's line algorithm; notes the skipped rune is the 56th rune on page 56.
- Pages: 56.jpg
- Testable: yes — compare pixel edge profiles of all F runes in LP images vs others.
- In corpus: unknown

## R-006
- Source: r/CicadaSolvers jsjf1r "Possible clue in final Mayfly image" (+comments) — 7he5haman, 2020-11-12
- Category: observation-page / anomaly
- Text: "The first image contains 4 black quadrilaterals which can be found in the bottom left of the Mayfly"; they bound a 58x58 square ("top left point of the top left square are (100,75)... bottom right point of the bottom right square are (158, 17)"); rectangles 17x29, 71x83, 55x67 (prime relationships); letters that anagram to "GENOME". Follow-up post jt6ays "More primes found in mayfly".
- Pages: final Mayfly image (end of LP, 2014 onion/ LP last image)
- Testable: yes — verify quadrilateral coordinates in the mayfly image; try GENOME as key.
- In corpus: unknown

## R-007
- Source: r/CicadaSolvers jzhizq "Some observations on the three dots in 33.jpg" — 7he5haman, 2020-11-23
- Category: observation-number
- Text: "The emirp areas of the 1st and 3rd dots is really cool IMO, but probably nothing more than a benign Easter Egg." Unique_Collection_78 (2023-08): "If you zoom in to the dots around each one is small straight lines and each side has different amounts".
- Pages: 33.jpg (three dots)
- Testable: yes — pixel-count dot areas.
- In corpus: unknown

## R-008
- Source: r/CicadaSolvers gmd9kk "So I found something cool with the deep web 'hash'" — 7he5haman, 2020-05-18 (selftext removed; comments)
- Category: observation-number
- Text (comments): the finding involves a number that appears as a phone number (Argentine code +54) — "2320503301" appears as a prime on a telephone directory site; abderra7mane: search "2320503403". 7he5haman: two theories — more clues in source material, or "hash" not meant literally.
- Pages: 56.jpg deep web hash
- Testable: weak.
- In corpus: unknown

## R-009
- Source: r/CicadaSolvers he2mhm "Possible Clue from Parable 1,595,277,641?" — N831Y, 2020-06-22
- Category: hint-interpretation
- Text: Unix timestamp 1595277641 (from audio poem / parable number) = "July 20th, 2020 – 20:40:41 UTC", noted near 2020 cicada emergence.
- Testable: date passed; meta only.
- In corpus: unknown

## R-010
- Source: r/CicadaSolvers gsm1dt "Page 15 Expanded Number Square" — LabiaLoveYaLabiaDont, 2020-05-29
- Category: observation-number
- Text: infographic (image only) expanding 15.jpg number square; "had to fix a few numbers... oddly... it didn't change the number totals at all."
- Pages: 15.jpg
- In corpus: unknown

## R-011
- Source: r/CicadaSolvers pw26t2 "GP sum observation" — 7he5haman, 2021-09-26
- Category: method-proposal / observation-number
- Text: "A theory that's currently hot in the discord server is the idea that the vast majority of red text section titles have a prime GP sum. 57.jpg: GP(PARABLE) = 449; 56.jpg: GP(AN END) = 311 ... (Something like an 80% reduction for the possible cribs for the 54.jpg red text, iirc.)" Observation: "GP(MAYFLY) = 449 = GP(PARABLE)"; "GP(FIVE DOTS) = 311 = GP(AN END)". Theory: artwork chosen to match header GP sums. "section 54-55.jpg ends with a (presumably) dead tree... GP(DEAD TREE) = 491, which is prime, so perhaps the GP sum for the red section title in 54.jpg has a GP sum of 491".
- Pages: 54.jpg, 55.jpg, 56.jpg, 57.jpg (red titles)
- Testable: yes — compute GP sums; constrain red-title cribs on unsolved sections to prime sums / 491.
- In corpus: unknown

## R-012
- Source: r/CicadaSolvers i06ybk "Noticed something neat in the 4 x 4 grid section" — 7he5haman, 2020-07-29
- Category: observation-number
- Text: "If you add all the GP values of the runes in that section, you get 96969 (3 x 32323). If you add all the GP indices, you get 26539 (a prime). And, if you add those two numbers together, you get 123508 (Fibonacci!)" [note: 123508 is not a Fibonacci number; 121393 and 196418 are — claim likely means something else or is wrong]
- Pages: section starting with 4x4 spiraling Fibonacci grid (15.jpg? — unsolved section with number square; the '4x4 grid section' in LP2)
- Testable: yes — recompute sums from transcription.
- In corpus: unknown

## R-013
- Source: r/CicadaSolvers kpowbt — Miserable-Freedom316, 2021-01-03 (gallery)
- Category: anomaly (unverified)
- Text: "When I darkened the pages of Liber Primus which contained red text I swear, I saw numbers. Like the ones found on the cover (1033 or 3301)."
- Testable: yes — levels/curves on red-text pages. Likely JPEG artefact.
- In corpus: unknown

## R-014
- Source: r/CicadaSolvers zn4e76 — [deleted], 2022-12-16
- Category: observation-page (title only)
- Text: title "p27,55: ᛞᛄᚢ-ᛒᛖᛁ" (selftext removed) — a hyphenated rune pair on page 27 and 55? 
- Testable: check hyphen positions in 27.jpg and 55.jpg for these runes.
- In corpus: unknown

## R-015
- Source: r/CicadaSolvers lzrgxi "Simple method to give every page a [Prime].jpg name", lxzkbo "Some measurements of 1033.jpg", jt6ays "More primes found in mayfly" — 7he5haman, 2020-2021 (image posts)
- Category: observation-number (images not retrieved)
- In corpus: unknown

## R-016
- Source: r/CicadaSolvers jt6ays "More primes found in mayfly" — 7he5haman, 2020-11-13 (raw/CicadaSolvers_jsjf1r_jt6ays_mayfly_7he5haman.txt)
- Category: observation-number
- Text: block distances in the mayfly: 263, 283, 149 (all prime); "149 and 263 have popped up previously in the Fibonacci Spiral in 15.jpg"; 149263283 = 13x149x263x293.
- Pages: mayfly image (57.jpg area / last LP image), 15.jpg
- Testable: yes (pixel measurement).
- In corpus: unknown

## R-017
- Source: r/CicadaSolvers gsm1dt comments — LabiaLoveYaLabiaDont, 2020-05-29
- Category: observation-page
- Text: "There are 7 lines of runes under the puzzle on page 15. Line 1 has 21, Line 2 has 17, Line 3 has 22, Line 4 has 23, Line 5 has 23, Line 6 has 22, Line 7 has 22... For a total of 150 runes (page number x 10). There are 34 single dots and one dot cluster." Word lengths "possibly": 4,2,5,4,5,6,5,6,3,3,9,7,3,5,8,2,4,2,2,5,3,5,4,8,4,4,3,3,2,1,4,6,4,3,6
- Pages: 15.jpg
- Testable: yes — recount from transcription (compare to iddqd/Dukotah transcription).
- In corpus: probably (transcriptions); the "150 = page x 10" remark unknown

## R-018
- Source: r/CicadaSolvers gpicvd "Coded Text on pages 49-51 Info" (+gq5bqn) — LabiaLoveYaLabiaDont / 7he5haman / Mr_Piggens, 2020-05-24/25
- Category: observation-number
- Text: "Starting on Page 49 and ending on Page 51 is a set of 'character groups' containing 2 alphanumeric numbers. There are 139 unique groups, but several repeated for a total of 256 groups." First groups "3N 3p 2I 36 1b 3v 26 33", last "1r 2c 2q 3o 30 0a 39 1K". 7he5haman: "I disagree that there are 139 unique value pairs... 161 (case sensitive) or 118 (case insensitive)"; "'1K' appearing 4 times". Mr_Piggens: 256 values -> base 256? gq5bqn: pure-number groups pattern "1,3,1,1,2,5,7,2,1,2,5".
- Pages: 49-51.jpg (the base-60 pair section)
- Testable: yes — recount; interpret as base-60 digit pairs (first char 0-3 = tens digit -> max 3x... consistent with base 60) — relates to web-sweep CHECK_S007_base60.md.
- In corpus: yes (data is in LP transcriptions); counts discussion unknown

## R-019
- Source: r/CicadaSolvers comments — CicadaSolversPuck (hk3wq9, 2020-07-02); 7he5haman (gfkrzq, 2020-05)
- Category: observation-number
- Text: "1,595,277,641 = product of gematria sums: 1259×1031×1229" (Parable number). 7he5haman: "17 and 13 in base 60 is 1033, 55 and 1 in base 60 is 3301"; "Gematria sum of 'Brookie', 'DeadTree' and 'jpg' are all prime: 197, 491 and 97". LabiaLoveYaLabiaDont: the tree image in LP is flipped horizontally from the original clipart (oak photo by R Neil Marshman, 9 Nov 2005, near Earls Barton, Northants; Wikipedia filtered versions 5 Feb 2006).
- Pages: tree image pages (dead tree, 32.jpg/54-55), cover
- In corpus: probably (Parable factorisation widely known); tree source unknown

## R-020
- Source: r/CicadaSolvers hqr8n7 "Encrypted Text EXTRACTED from 761.mp3 with MP3Stego" — re_s0urcery, 2020-07-14 (+comments)
- Category: claim-solution (false positive)
- Text: claims MP3Stego extraction from 761.mp3 and "3301 - Interconnectedness.mp3"; MrGermanpiano: "761.mp" with "Brendelia" and "instar"; "Interconnectedness.mp3" with "Cicada3301" and "emerge" (passwords). CicadaSolversPuck: "the idea is now widely considered a false positive and useless to solving".
- Testable: yes — rerun MP3Stego with those passwords.
- In corpus: unknown

## R-021
- Source: r/CicadaSolvers jm9ws9 comments — neinty_, 3301Archive, PerfectOrchestration, 2020-11-02
- Category: meta-fact / hint-interpretation
- Text: why key FIRFUMFERENFE: "Increase difficulty, indicate the skips on the Fs at 68+81 and shift of 3 used (C-F)"; "Gematria Primus does not contain a Q equivalent rune" (KW used).
- Pages: solved page with FIRFUMFERENFE key
- In corpus: yes (known)

## R-022
- Source: r/CicadaSolvers k1cgwl comments — questionable-intent, 2020-11-26; xchaosmods (g00mzs) 2020-07-07
- Category: observation-number
- Text: 15.jpg: "fibonnaci spiral starts on 3299...numbers all equal to |3301 - (Fib'th Prime)|"; xchaosmods: "Fib[x+2]=abs(3301-index(x)); next number is 9023". Perryman1138: "(7817 - 4509) - 9 = 3301" corrected to 4507.
- Pages: 15.jpg
- In corpus: yes (known solution of number square)

## R-023
- Source: r/CicadaSolvers i3b2z2 "Failed attempt: PS number as RSA n value" — thirdweald, 2020-08-03
- Category: method-proposal (documented failure)
- Text: n = PS number = 10412790658919985359827898739594318956404425106955675643739226952372682423852959081739834390370374475764863415203423499357108713631; p = 99554414790940424414351515490472769096534141749790794321708050837; q = 104593961812606247801193807142122161186583731774511103180935025763; tried e in {3,5,7,11,13,17,19,23,29,31,107,167,229,809,1033,3301,14341}; lists d values.
- Testable: yes (p*q check trivial); decrypt LP-as-numbers attempts.
- In corpus: probably (PS number factorisation known)

## R-024
- Source: r/CicadaSolvers o86myr "RSA encryption on 32.jpg?" — Thatpotatoisaspy, 2021-06-26
- Category: method-proposal
- Text: "two prime numbers that can be associated with page 32, as seen in ... r/cicada/comments/d7mr1z/page_32_the_dead_tree/ Is it possible that these could be used for RSA decryption?"
- Pages: 32.jpg (dead tree)
- Testable: yes — need the two primes from r/cicada d7mr1z.
- In corpus: held-dump for d7mr1z (not present)

## R-025
- Source: r/CicadaSolvers hrl3ud — md8686, 2020-07-15
- Category: observation-page (glyph forms)
- Text: rune glyphs "more largely inspired by the Tolkien Cirth script, particularly the Gondolinic Runes"; the X-with-vertical-bar grapheme (like Cyrillic Ж) "does not seem to appear in the same form in Futhorc"; "the ᛞ grapheme... smaller 'x' plus longer sides version that appears in Liber Primus".
- Testable: typographic comparison.
- In corpus: unknown

## R-026
- Source: r/CicadaSolvers lxzkbo "Some measurements of 1033.jpg" (comment) — 7he5haman, 2021-03-05
- Category: observation-number / anomaly
- Text: "Concatenate [width]&[height]&[1033] = 132714271033; this is an emirp - as is 132714273301! (image 1327x1427). The image labelled 'D' looks to have been shifted 2 pixels to the right. Such 'shifts' are present in other pages of the LP, for example 55.jpg, 57.jpg. Vertical ratios take the rough form [Prime]/100... Horizontal: minor emphasis on 2's and 5's. Some co-ordinates - notably (1033,1033) - are 'obscured' from view, due to image overlap. If you were to continue the shift pattern counter clockwise (B shifted 2 px left, A shifted down 2 px), the total area (excluding the blank/black pixels caused by shifts) would be 1889603, which is prime".
- Pages: 1033.jpg (LP1 image), 55.jpg, 57.jpg (2-pixel shifts)
- Testable: yes — check emirps; pixel-diff quadrants of 1033.jpg; look for 2-px shifts in 55/57.jpg.
- In corpus: unknown

## R-027
- Source: r/CicadaSolvers mukdbk "My failed search for the dots of 56.jpg in the graph of the totient function" — KyleStanley3, 2021-04-20
- Category: method-proposal (documented failure)
- Text: 56.jpg decryption shifts by totient of index; tried locating 5 dots on phi graph; dot coordinates given as (685,544), (734,366), (921,612), (1230,320), (1428,384).
- Pages: 56.jpg
- Testable: yes — dot pixel coords can be reverified.
- In corpus: unknown

## R-028
- Source: r/CicadaSolvers n4o3zl "The Curious Case of the 1231507051321 Pastebin" — 7he5haman, 2021-05-04 (post removed by mod: "no pgp = no cicada")
- Category: method-proposal
- Text: "the 3N 3p paired values in the 40-55.jpg section... are presented in 8 pairs per line so turning them into 8-digit binaries is something I will be exploring". Pastebin itself pointed to a known Twitter account (judged fan-made).
- Pages: the paired-value (base-60) pages (7he5haman says 40-55.jpg section; LabiaLove says 49-51)
- In corpus: unknown

## R-029
- Source: r/CicadaSolvers p2u83n comments — ItchyCartographer8, 2021-08-22
- Category: observation-page
- Text: "the decorative sketches left and right at each page... do mirror each other along the y-axis. they also mirror themselves along the x-axis if centred in the middle. some of those sketches appear on multiple pages, maybe a hint on what numbers should be grouped with what pages?"
- Pages: marginalia across LP
- Testable: yes — catalogue marginal ornaments per page and compare to section boundaries.
- In corpus: unknown

## R-030
- Source: r/CicadaSolvers 1m9w7j2 comment — CicadaSolversPuck (mod), 2025-07-28
- Category: meta-fact (NEW, 2025)
- Text: "...check out this thread, where the song was recently discovered to be a crab canon!" (re post "I found something sus in 'Interconnectedness' audio file"); Discord thread https://discord.com/channels/572330844056715284/1385421207108845598 (thread id dates ~June 2025).
- Pages: 3301 - Interconnectedness.mp3 (2014 audio), not LP pages
- Testable: yes — reverse the audio and compare with forward (crab canon = palindromic melody).
- In corpus: unknown (probably not)

## R-031
- Source: r/CicadaSolvers 1bk21c3 — CicadaSolversPuck, 2024-03-24
- Category: meta-fact
- Text: "we have fully moved over to r/cicada now" -> post-2024 solver activity is on r/cicada and Discord; r/CicadaSolvers has only ~47 comments 2023-2026.
- In corpus: n/a

## R-032
- Source: r/CicadaSolvers comments 2022-2023 — TheresOnlyOneInstant (zvkiad, 2022-12-26); vlamily (ocydg1, 2022-03-06)
- Category: claim (unverified)
- Text: "at least 2 outliers already decrypted 'unsolved' (hashed) pages" (reply anothergigglemonkey: "No new pages are decrypted."). vlamily: "As a person who owns a copy of the actual book, it is written in Gematria Primus, a mix between Elder and Younger Futhark."
- In corpus: unknown

## R-033
- Source: r/CicadaSolvers 1bwqq8c comments — Iam369AB / thesoderpop, 2025-08-10
- Category: meta (fake)
- Text: Iam369AB: 'echo "hello world" | gpg --verify Cicada_pubkey.asc # Firma válida de Cicada 3301 (key ID 7A35090F) PAG 74'; thesoderpop posts a PGP MESSAGE (hQIMA005Ds9nHd6xARAA...) encrypted to key 0x4D39 0ECF 671D DEB1 (not Cicada's signing key). Note: r/CicadaSolvers iwy2x1 (2020) title "#7A35090F #00AG9603" by aliberprimus (image).
- Testable: check recipient key id of the PGP message.
- In corpus: unknown

## R-034
- Source: r/cicada 5s1ae9 "What ever became of 'KNOW THIS'" — Robert_J_Emerson, 2017-02-04
- Category: observation-number
- Text: Two 5x5 number matrices from pages with identical "KNOW THIS" red runes but different numerical values documented. (Related: 5lkdf2 TrollSingularity 2017-01-02 quotes matrices "272 138 341 131 151 / 366 199 130 320 18..." and "434 1311 312 278 966 / 204 812 934 280 1071...")
- Pages: LP1 magic-square pages (KNOW THIS)
- In corpus: held-dump (not present); squares themselves in corpus

## R-035
- Source: r/cicada 9agrp4 — jpalenchar, 2018-08-26
- Category: anomaly / meta-fact
- Text: "only English in the 0.jpg page... is text Copyright Artifex Software 2011" (metadata/embedded string in 0.jpg, i.e. Ghostscript-produced).
- Pages: 0.jpg
- Testable: yes — strings/exif on 0.jpg.
- In corpus: unknown

## R-036
- Source: r/cicada 95ovu8 "runes not matching gematria" — KalshM, 2018-08-08
- Category: anomaly
- Text: "why do some runes in the pages of liber primus don't look the same as in gematria primus? what i am talking about in particular is rune number 6"
- Pages: GP table vs LP glyphs (rune #6 = C/K ᚳ)
- Testable: glyph comparison.
- In corpus: held-dump (not present)

## R-037
- Source: r/cicada 85bvu6 "High exposure levels" — Fellay, 2018-03-18; 8u7uoz "Jagged edges on runes" — Tacodude7729, 2018-06-27
- Category: anomaly
- Text: "When you take a page and crank up the exposure... some of the runes... become white... some runes that were identical... are different after the process." / "I noticed weird jagged edges on almost every rune... runes from each page are different... they very slightly change across pages."
- Testable: yes — glyph-level pixel comparison of identical runes across pages (could reveal per-rune hidden channel or rendering).
- In corpus: held-dump (not present)

## R-038
- Source: r/cicada 9qx5ej "Five Dots in Liber Primus" — academc, 2018-10-24; cs7j21 "Dice Cipher on Page 56" — stanmgk, 2019-08-18
- Category: method-proposal / observation-page
- Text: "dots in the bottom definitely look like Dice Cipher... there are some pages with these dots: 7 (QW), 23 (OY), 33, 39, 56 (TQ)... 5 dots... Bacon's Cipher... binary"
- Pages: 7, 23, 33, 39, 56.jpg
- Testable: yes.
- In corpus: held-dump (not present)

## R-039
- Source: r/cicada a506zo "Found sun shaped dots" — Sparfs, 2018-12-10; ct23ap "Faint decorative outlines" — pixarman, 2019-08-20
- Category: anomaly
- Text: "played a little with the image... 22.jpg and i Found this sun shaped dots hidden underneath"; "noticed a faint line... surround some of the decorative elements. I darkened the page and there is a definite outline... starbursts and dots within"
- Pages: 22.jpg; decorative elements generally
- Testable: yes — level adjustment.
- In corpus: held-dump (not present)

## R-040
- Source: r/cicada aix0iv "Pages 8-14 analysis" — sinisoul, 2019-01-23
- Category: observation-number
- Text: "40% of the section appears before the '7'... exactly 60% after... 1730 runes... only 3 prime factors: 2, 5, and 173... could partition into 10 chunks"
- Pages: 8-14.jpg section (the '7' marker)
- Testable: yes — count runes in 8-14.jpg.
- In corpus: held-dump (not present)

## R-041
- Source: r/cicada csiij7 "Spectrograms of old man pages" — HTHazard, 2019-08-19
- Category: anomaly
- Text: "dropped the four new jpg's... into Audacity... The first two have significant red banding and taps... no red at all on other pages"
- Pages: the "old man"/2019? four new jpgs (likely the 2019 images?) — unclear
- In corpus: held-dump (not present)

## R-042
- Source: r/cicada bl7ae3 "Word pattern theory" — lucasnribeiro, 2019-05-06
- Category: method-proposal
- Text: word-pattern constraint solving applied to rune translations; tests on pages 8, 22, 41 yield specific English words.
- In corpus: held-dump (not present)

## R-043
- Source: r/cicada 5on5wd "Page 16 Vigenere cipher" — Thatpotatoisaspy, 2017-01-18
- Category: observation-page
- Text: "what do the 13 dot and 4 dot symbols mean?" (page 16)
- Pages: 16.jpg
- In corpus: held-dump (not present)

## R-044
- Source: r/cicada 1m9lm2a "56-57.jpg: GP sums of 3301 and 1033 found next to each other" — itwasanexperience (7he5haman), 2025-07-26 (raw/cicada_1m9lm2a_56-57_GP_3301_1033.txt)
- Category: observation-number (NEW 2025)
- Text: "In 57.jpg, this run of 31 runes has a GP sum of 1033: WE MUST SHED OUR OWN CIRCUMFERENCES. F" (with an ad hoc F). "This run of 75 runes spanning the end of 56.jpg and the beginning of 57.jpg has a GP sum of 3301 when you ignore the skipped F from 56.jpg: IS THE DUTY OF EVERY PILGRIM TO SEEK OUT THIS PAGE. PARABLE LIKE THE INSTAR TUNNELING TO THE SURFACE." Two sets of 37 split by the period; lengths 31, 37, 37 all emirps; "might explain why the F is skipped in 56.jpg... the awkward phrasing of 'SEEK OUT'".
- Pages: 56.jpg, 57.jpg
- Testable: yes — compute GP sums directly (cheap). If true, supports "plaintext engineered to GP sums" hypothesis for unsolved pages.
- In corpus: held-dump (not present) — dump covers to 2026-08, but files not in project

## R-045
- Source: r/cicada 1ayybpp "Fibonacci sequence + 3301 found in GP sums of 2016 & 2017 messages" — 7he5haman, 2024-02-24
- Category: observation-number / method-proposal
- Text: "By moving the F from the very end of the 2016 message to the top of the 2016 message, the table can be extrapolated from the GP sums in the 2016 and 2017 messages. This ties together 3301 and the Fibonacci sequence... might help crack the LP, particularly 54-55.jpg". Word doc in Cicada Solvers Discord.
- Pages: 54-55.jpg (target); 2016/2017 PGP messages
- Testable: yes — compute GP sums of lines of the 2016 and 2017 signed messages.
- In corpus: held-dump (not present)

## R-046
- Source: r/cicada g80n06 — mavicmed, 2020-04-26 (raw saved)
- Category: method-proposal / observation-page
- Text: 15.jpg red runes ᚠᚢᛚᛗ-ᚪᛠᚣᛟᚪ. First word [0,1,20,19] minus key (24,21,17,12) = [5,9,3,7] = ᚳᚾᚩᚹ "C(K)NOW"; key differences 3,4,5. Second word [24,28,26,22,24] = [24,28,32,36,40] reflected (29-(x%29)) -> /4 = 6,7,8,9,10 continuing sequence; last ᚪ doesn't fit ("not encrypted or verification").
- Pages: 15.jpg red title
- Testable: yes — apply key pattern 24,21,17,12,... (decreasing by 3,4,5,6,...) to red title and the following text.
- In corpus: held-dump (not present)

## R-047
- Source: r/cicada rxo4vg — MaterialTree7641, 2022-01-06
- Category: method-proposal / observation-number
- Text: frequency analysis: solved Caesar/direct chapters look English; Vigenere chapters flatter; "Unresolved chapters... all runes seems to be used really uniformly... chapter 11 (the one that starts with the mobius sign, page 15.jpg) All runes are used more than 50 times (!!), and the ratio between the less and the most used runes is not nearly 2." "-" and "." don't follow rune distribution -> not involved in encryption; single-rune words -> "I" or "A" cribs to recover keystream F(i) for (±G(rune) ± F(i)) % 29. Suggests LFSR-based Vigenere (2012 paper).
- Pages: 15.jpg onwards (unsolved)
- Testable: yes.
- In corpus: held-dump (not present); ideas known

## R-048
- Source: r/cicada peydmy "Liber Primus Page 50" — anti-product, 2021-08-30 (+comments)
- Category: anomaly
- Text: "I was tidying up the column alignment for the text on Page 50 and when you do that something sort of pops out... 'The word 'runes' runs vertically down the fifth column.'" (mod: pareidolia). Much_Mammoth_1544: "What about the flowers on both sides it's almost exactly the same but there is one difference between it".
- Pages: 50.jpg (alphanumeric pair page)
- Testable: yes — align page 50 text; check column 5; diff left/right flower ornaments.
- In corpus: held-dump (not present)

## R-049
- Source: r/cicada j09o1m "10.jpg has multiple .jpg headers in the hex data" — jettits, 2020-09-26 (removed)
- Category: anomaly
- Text: title only: "10.jpg has multiple .jpg headers in the hex data" (probably embedded EXIF thumbnail).
- Pages: 10.jpg
- Testable: yes — scan for FFD8 markers.
- In corpus: held-dump (not present)

## R-050
- Source: r/cicada various 2019-2021 (query=jpg): cts01j begintheend1 2019-08-22; lrfs61 vita1ij 2021-02-24; d1i33v 1587421 2019-09-10; cuedvg phobo33s 2019-08-24; eh4qez mavicmed 2019-12-29; ednwcr mavicmed 2019-12-21; nh95zk mavicmed 2021-05-20; ctonqu HTHazard 2019-08-22; ctqe6t casey30005
- Category: observation-page (mixed)
- Text: "on the bottom of page 22, if you invert the page, then the dots on the next page appear" (cts01j); dots: "7.jpg-5 dots, 23.jpg-5 dots, 33.jpg-3 dots, 39.jpg-3 dots, 59.jpg-5 dots" (lrfs61); "numerical grids of Onion3 v3.jpg and 229.jpg... sum to 107 and 134... both reduced to 8" (d1i33v); page 15 numbers "708-1820-2472-2838-3038-3152" form exponential-function results (cuedvg); 56.jpg hash "broken into lines of different lengths" (eh4qez); "subtle elements whose pixel color is very close to the background" in LP images (ednwcr); "three crosses... not orthodox cross... Red runes... deciphered as direction signs" (nh95zk); "if you go to Jung's book, and go to page 229, it is the first page of Liber Primus" (ctonqu); "The longest words on page 43" (ctqe6t).
- Testable: several (image-level checks).
- In corpus: held-dump (not present)

## R-051
- Source: r/cicada 12j1evm "'Layered' primes in the 2016 message" (+comment) — 7he5haman, 2023-04-11; 12iei27 "Prime GP sums in the 2016 and 2017 messages" 2023-04-11
- Category: observation-number
- Text: "The indexes of the primes intrigue me; it's almost as if they're describing a sequence: 206 -> 2nd term: 6; 309 -> 3rd term: 9; 410 -> 4th term: 10. Interestingly, 6, 9, and 10 are also the 2nd, 3rd, and 4th semiprime numbers (OEIS A001358)".
- Pages: 2016/2017 messages (method relevance to LP)
- In corpus: held-dump (not present)

## R-052
- Source: r/cicada 1m9lm2a comments — itwasanexperience, 2025-07
- Category: observation-number
- Text: "The last 37 (well 38 but ignoring the F) consecutive runes from 56.jpg plus the next 37 consecutive runes from 57.jpg = 3301, and then the next 31 consecutive runes from 57.jpg = 1033"; thread notes "75 total ... runes (47 from 56.jpg, 27 from 57.jpg), matching the page count in LP1 and LP2" [summarizer paraphrase].
- Pages: 56-57.jpg
- In corpus: held-dump (not present)

## R-053
- Source: r/cicada lzrdds / r/CicadaSolvers lzrgxi "Simple method to give every page a [Prime].jpg name" — 7he5haman, 2021-03-07
- Category: method-proposal / observation-number
- Text: "107.jpg, 167.jpg, 229.jpg... Is there a way to give each page a unique [Prime].jpg name using a method that has some rationale behind it. It turns out that there is." CicadaSolversPuck: "wouldnt you expect this to happen since 11 is coprime with 75?" (method appears to involve multiplying by 11 mod 75 or similar; image not retrieved).
- Pages: all LP images; LP1 prime-named 107/167/229.jpg
- In corpus: held-dump (not present)

## R-054
- Source: r/LiberPrimus (18 posts total 2016-2020) — efp75q MrHundredand11 2019-12-26; others
- Category: hint-interpretation
- Text: "'Binah' translates as 'House of IN-Star', is numbered at 331, 167, 2+56"; "331 is the 67th Prime Number. In simple Gematria, BINH numbers at 67"; "There are 11 dots total. 5 down the Center, 3 on Right side and 3 on the Left side"; "On page 32 of the Liber Primus it has a blurry picture of a tree, and on page 56 it has a clean outline". 9bipeo title "272+272=544-151+151=301-138+138=276-18+2=36or 2036..." (numerology on KNOW THIS square).
- In corpus: unknown
- Note: r/cicada3301 has 1 post only (movie trailer spam).

## R-055
- Source: r/codes posts (query 'liber'): 96jaia "AES-key hidden in a magic square" (oscarpretzelguy, 2018-08-12); 8kt96g "Master Boot Record's crypto puzzle" (2018-05-20); bgnq7j "Cicada's cipher" (DeFreyno, 2019-04-24); 1v257kt (sdrowegnarts, 2026-07-21); 1uhisdr (tamatea_, 2026-06-28); 1und8oq (2026-07-02)
- Category: claim / method-proposal
- Text: 96jaia: "the key to the encryption is hidden somewhere in the following magic square, which can be found in Cicada's Liber Primus" (a third-party MBR puzzle using LP text/squares — not Cicada). bgnq7j: "There are 3 pages from Liber Primus... Ignore runes at the top and bottom." 1v257kt: "The two main books that need to be searched are GEB and I am a Strange Loop" (Hofstadter). 1uhisdr/1uhiy7t: "Cicada 3301's Liber Primus. The book is solved. Here is how. No keys. No secrets. Just instructions." (also posted r/CicadaSolvers).
- In corpus: unknown

## R-056
- Source: r/cicada 5o6kjz "Liber Primus Observations, visual pattern characteristics list" — WiccanK, 2017-01-15 (raw/cicada_5o6kjz_WiccanK_visual_pattern_list.txt)
- Category: observation-page (catalogue of anomalies)
- Text: page-level catalogue: 3-tiny-dot dividers on 5, 11, 20, 38, 46, 56; quotation-mark positions (p6 l10 - p7 l1; p22 l4-5; p40 l4-5, l9-11; p42 l3-6, p42 l6 - p43 l1; p53 l3-6); 13-red-dot matrices ×30 on 0,2,3(x3),6(x2),7(x2),14,15(x3),22,23,26,27,32,33(x3),39(x3),53,54,55,56(x2),57; 10-red-dot matrices 36, 38, 56; 23-red-dot matrix 57 end; black 13-dot matrix 7; "Random No. 7 line 8 of pg. 10"; random apostrophes p4 l8, p21 l2, p41 l10; "Half way mark is end of page 28"; 14 large red stanza initials on 0,3(x2),6,8,15,23,27,33(x2),39,40,54,56,57 spelling "S L P X L U M D NG IO F A AE P" = 16 21 14 21 2 19 24 22 28 1 25 26 16; page groupings by matching marginal symbols (0-2; 3-7; 8-14 or evens/odds; 24-26; 32,55; 33-39; 40-55; 53,55; 7,56; 33,39).
- Pages: many (image numbering 0-57)
- Testable: yes — verify each against images; the stanza-initial sequence and symbol groupings as section/key boundaries.
- In corpus: held-dump (not present); wiki may hold parts

## R-057
- Source: r/cicada agd01a "Liber Primus Quirks and Interpretations" — sinisoul, 2019-01-15
- Category: anomaly
- Text: "There is one stray ascii character near the middle of a section specifically on page 27 (full). It is the only case of a character that isn't a rune existing in body of the text." Also: Section 13 has missing punctuation ("very long sentence for the amount of runes"); missing section headers; base-29 idea from 2015/16 server code.
- Pages: 27.jpg (stray ASCII char)
- Testable: yes — inspect 27.jpg / transcription for non-rune glyph (cf. R-014 "p27,55: ᛞᛄᚢ-ᛒᛖᛁ").
- In corpus: held-dump (not present); transcriptions likely show it

## R-058
- Source: r/cicada 4nlha4 — binarez, 2016-06-11
- Category: anomaly / observation-number
- Text: 56.jpg hash line lengths 26,25,25,27,25; split into 4x32 chunks, first chars are 3,4,2,1 -> "If you look at the first char of each string, you see that they are 1, 2, 3 and 4." Suggests 4 MD5 hashes.
- Pages: 56.jpg
- Testable: yes (trivial check: chunks start 3,4,2,1 — true; significance debatable).
- In corpus: unknown

## R-059
- Source: r/cicada 6uz8t2 — technocast, 2017-08-20
- Category: method-proposal
- Text: "was wondering if the offset of image 55.jpg was applied to other pages but with a different offset. Like for example image 54.jpg has a offset -2 and then image 53.jpg has an offset of -3."
- Pages: 53-55.jpg
- Testable: yes (cheap brute force of per-page Caesar offsets — surely done).
- In corpus: held-dump (not present)

## R-060
- Source: r/cicada posts 2016-2019 via query=liber: 4fydff Lord_Giggles 2016-04-22; 7ifc0i breno16603 2017-12-08; 9j6owc JgarGaming 2018-09-26; 9paik0 Vello_chadnezzar 2018-10-19; ad9s0w rootfinlay 2019-01-06; a4szpa 33goed 2018-12-10; aatar1 pyztpl 2018-12-30; 9blirn Acyashe 2018-09-01; 5nqiem? (Gotosleepnathan per summary: page 4 numbers to ASCII)
- Category: observation-page / hint-interpretation
- Text: "page 57 translates pretty much directly to the old instar emergence text" (4fydff); "5 dots that appear on pages 7, 23 and 36(?)... pleiades" (7ifc0i); "Page 56 has constellation at bottom... Page 23 has same constellation upside down" (9j6owc); "Dots forming triangular shape in unsolved pages 0-3... ∵ because, ∴ therefore... 13 points" (9paik0); "Pages 24 & 73 dots identical to Salvator Mundi painting" (ad9s0w); "Page 55 bare oak tree... found original clip art image... exact same except details and flipped" (a4szpa); "Page 4 sequence: B=320, A=199, N=1033... 320×199×1033=65781440" (aatar1); "Cicada's key is 7A35090F... 7+A+3+5+9+F = 31" (9blirn).
- In corpus: held-dump (not present)

## R-061
- Source: r/cicada csfj5z — Nyr_madr, 2019-08-19 (+comment Frozen_Marmalade)
- Category: anomaly (file-level)
- Text: "Why does it say that the files are modified on the Sunday 11.01.2015 and then no. or page 23 was modified 11.01.2016?" "Why do different pages have different bit depth? They are either 24 or 8, and it is not related to color ie. the 8 comes up even on the colored pages. I first thought it might be a bit code 24=1 and 8=0 but nothing really comes out of it." Reply: discrepancies probably from different download sources.
- Pages: all LP jpgs (23.jpg date)
- Testable: yes — check original iddqd jpgs for bits-per-pixel (grayscale 8-bit vs 24-bit RGB) per page and look for pattern vs sections.
- In corpus: unknown (images are in corpus; the observation unknown)

## R-062
- Source: r/cicada cs7j21 "Dice Cipher on Page 56" — stanmgk, 2019-08-18
- Category: observation-page / method-proposal
- Text: "there are more pages with these dots: 7 (QW), 23 (OY), 33 (the last dot is a bit far on the right, it might be an E), 39 (same as 33, but smaller), 56 (TQ). Some small dots on page 22 as well (QGW)." "[These show up from page 40 to 55. Notice the lighter dots.]" Bacon cipher (5 dots = 5 bits) idea; hash possibly SHA-512, maybe IPv4 hash.
- Pages: 7, 22, 23, 33, 39, 40-55, 56.jpg
- Testable: yes — map dot patterns to dice/Bacon.
- In corpus: held-dump (not present)

## VERIFICATION NOTES (computed locally by this lane, Gematria Primus prime values, digraphs TH/EO/NG(ING)/OE/AE/IA/EA as one rune)
- R-011 confirmed: GP(PARABLE)=449=GP(MAYFLY); GP(AN END)=311=GP(FIVE DOTS); GP(DEAD TREE)=491 (prime); GP(CASSIOPEIA)=540 (R-004 confirmed); GP(BROOKIE)=197, GP(DEADTREE)=491, GP(JPG)=97 (R-019 confirmed).
- R-044 confirmed on plaintext spelling: "WE MUST SHED OUR OWN CIRCUMFERENCES" + F = 31 runes, sum 1033. "IS THE DUTY O(F) EVERY PILGRIM TO SEEK OUT THIS PAGE" (F dropped) = 37 runes, 1593; "PARABLE LIKE THE INSTAR TUNNELING TO THE SURFACE" = 37 runes, 1708; together 74 runes (75 with F), sum 3301. Exact rune spellings in the LP images should be re-checked (e.g. TUNNELING with NG/ING rune), but with the standard transcription the claim holds. Caveat: window endpoints were chosen post hoc (the extra F in the 1033 run is admitted "ad hoc").
- R-012: 123508 is NOT a Fibonacci number (F26=121393, F27=196418) — the claim as summarised is wrong or mis-transcribed.

## Coverage status (end of this run)
- r/CicadaSolvers: full post index (2020-04..2026-09) and ALL comments (chronological sweep) done. Posts since 2024 are all [removed]; sub officially moved to r/cicada in 2024-03 (R-031).
- r/cicada: query=jpg (2014-2026) and query=liber (2016-2019-08; 2024-2026) swept; 7he5haman/itwasanexperience posts fully listed; Jul-Sep 2026 listing done. Not done: query=liber 2020-06..2023, comment sweep (rate-limited, see BLOCKED.md).
- r/LiberPrimus (18 posts), r/cicada3301 (1 post), r/codes (query liber) done. Other subs not reached.
