# Social media / video / chat lane: findings

Lane: Facebook, X/Twitter, Bluesky, Mastodon, Threads, Tumblr, Instagram, TikTok, YouTube, PeerTube, Twitch, Discord, Telegram, Pinterest, plus Steemit/Hive/Ecency (blockchain social) where streamers post show notes.
Fetched 2026-09-28. Most platforms are behind robots.txt or login walls for WebFetch (see BLOCKED.md). The session-wide WebSearch budget (200 calls, shared with the other lanes) ran out after about 26 of this lane's searches, so later discovery used only open APIs: the Bluesky AppView, Mastodon tag timelines, SepiaSearch/PeerTube and noembed.
Page numbering: "pNN" follows the source's own usage; where it is the 0-57 image number this is stated.

---

## S-001 — Doublet suppression and full statistics profile (Bluesky → artwaste.land)
- Source: Bluesky post at://did:plc:4h3fgzpqf6vjeusqu2js2qcp/app.bsky.feed.post/3mufrwnjyb62v (@artwaste.land, 2026-08-31); article https://artwaste.land/strata/liber-primus-measured/ ("last verified 24 August 2026")
- Category: observation-number / method-proposal (exclusion)
- Text: "Its 12,956 unsolved runes depart from noise one way only: a rune follows itself 86 times where chance says 447. That rules out every Vigenere-style reading, in seven languages." Article: "a rune is followed by itself 86 times in 12,955 chances. Shuffle the very same runes and it happens about 447 times"; "chi-square 26.4 on 28 degrees of freedom"; "No key length from 2 to 150 does better than a text with no message in it"; Vigenere family excluded "at 9.8 standard deviations", affine "at 6.3"; periodic keys up to period 2600 excluded.
- Pages: LP2 pages 0-55 (their numbering)
- Testable: yes. Recount the doublets on the corpus transcription (expected 86 of 12,955).
- Already in corpus: partly. Doublet suppression is well known (see research-repos/dukotah/ELIMINATION-LEDGER.md). The exact numbers and the method below are new. Full text in raw/artwaste_land_liber-primus-measured.md.

## S-002 — Language floors for repeat suppression (artwaste.land)
- Same source as S-001. Category: observation-number
- Text: minimum letter-step repeat rate for each plaintext language: "Modern English 1.81%, Middle English 1.61%, Latin 1.26%, Italian 1.02%, Spanish 1.01%, German 1.00%, Dutch 1.00%". LP2 is 0.664%, which "still leaves the book 3.8 standard deviations under the floor" in the weakest case.
- Testable: yes. The argument holds for any additive cipher whose key never repeats a step of zero. Worth checking against Latin in particular, whose floor is the lowest.
- Already in corpus: unknown (the numbers are probably new)

## S-003 — Red crib on p53 is not Vigenere under 73,193 keys (artwaste.land)
- Category: method-proposal (negative result). Text: "The 51-rune red passage (p53) tested against 73,193 dictionary rune-keys, every phase, both interrupter hypotheses: not a Vigenere under any of" those.
- Pages: "p53" (their numbering, image number assumed)
- Testable: yes. Rerun the test with the corpus dictionary.
- Already in corpus: unknown

## S-004 — Controls place LP2 in the one-time-pad class (artwaste.land)
- Category: observation-number. Sigma scores from their test battery: English 110.6; Vigenere with key length 20: 73.8; key length 300: 68.2; running key 2.2; OTP 2.0; **Liber Primus 2.3**. "The unsolved Liber Primus sits in the same statistical class as a one-time pad."
- Testable: yes (verify.mjs is named, but the code was not found)
- Already in corpus: the conclusion yes (ELIMINATION-LEDGER mentions OTP); the battery itself is unknown

## S-005 — Word-length and punctuation anomalies (artwaste.land)
- Category: anomaly. Two-rune words make up 15.5% of LP2 against 24.1% in the known plaintext. LP2 has "73.6 runes to a sentence" against 29.2 in the book's own prose, and "0.31 commas per thousand runes against 12.43".
- Meaning: the word dividers and punctuation of LP2 do not look like the solved pages' prose. Either the plaintext is a different kind of text or the dividers and punctuation are themselves enciphered or shuffled.
- Testable: yes, from the corpus transcription
- Already in corpus: unknown

## S-006 — Page images were rendered by Ghostscript, not scanned (artwaste.land)
- Category: meta-fact / anomaly. All 58 pages share "one quantisation table and one ICC profile", the "Artifex Software sRGB ICC Profile", which points to rendering from a PDF with Ghostscript. 236 of 13,867 glyphs are red. "not one of the twelve distinct unsolved shapes matches any of" the red headings of the solved pages. There are "132 distinct sizes and 1,014 distinct exact bitmaps".
- Testable: yes (exiftool / JPEG DQT on primary/iddqd images)
- Already in corpus: partly (Ghostscript is noted in research-repos/dukotah/GAPS-G.md and the wiki export)

## S-007 — Transcription errors in the base-60 grids, pages 49-51 (artwaste.land)
- Category: observation-page. Four tokens are said to be mistranscribed: "p49 row 5 `1L` and row 6 `0L` ... p50 row 10 `0l` and p51 row 7 `3i`" (L versus l, 3 versus i and similar).
- Pages: 49, 50, 51 (image numbers, the hex/base-60 grid pages)
- Testable: yes. Compare these cells with the images and the corpus transcriptions.
- Already in corpus: unknown. **High priority**, because it concerns the transcription itself.

## S-008 — Image 0.jpg has a different filler byte pattern (Steemit, j1337)
- Source: https://steemit.com/cicada3301/@j1337/cicada-3301-secret-rooms-quantum-encryption-and-liber-primus (about 2019)
- Category: anomaly
- Text: "0.jpg appears to have 44440 repeating as filling values (44 44 04 44 40 44 44 04...) while all others seem to have 0 instead"
- Pages: image 0 (LP2 page 0, the first unsolved-section image in the 2014 set)
- **Tested here (2026-09-29), partly confirmed.** I searched the hex of every file in primary/iddqd/liber-primus__images--full (00-74, the full-LP numbering) for the hex run "444404444044". It appears only in **17.jpg (3154 times), 21.jpg (2956) and 43.jpg (5237)**. Full-numbering 17.jpg is LP2 image 0 (assuming the 58 unsolved pages are full 17-74), so j1337's "0.jpg" matches. But the claim that "all others" lack the pattern is wrong: LP2 images 4 (full 21) and 26 (full 43) have it too. The pattern is probably the coded form of a flat area in the JPEG scan data, so pages 17, 21 and 43 may share an encoder setting or background fill that the others lack. Worth comparing their DQT tables and backgrounds.
- Side observation from the same check: full-numbering 05.jpg has 72,700 bytes after its EOI marker, and the tail ends in "...01004649464a1000e0ffd8ff", which is a JPEG header written backwards (a reversed JPEG is appended). This is probably the known 2014 reversed-image trick. Check it against ANOMALIES.md.
- Already in corpus: the claim is not ("44440" appears only in cadrypt/mod29_oeis_sequences.txt, which is unrelated)

## S-009 — Hidden AES key in a magic square (Steemit, j1337)
- Same source. Category: claim-solution (speculative)
- Text: "The key is hidden somewhere in this square, and not in a different place of Liber Primus". "we need to find a 16, 24 or 32 character long key somewhere in this square which cracks the AES encryption". Also: the runes "don't match any of the actual futhark alphabets, which had 16, 24 or 33 runes".
- Pages: the magic-square page (not identified; likely the 3301/1033 square)
- Testable: weakly. It assumes an AES layer, and there is no ciphertext blob to test against.
- Already in corpus: no (j1337 is not in the corpus)

## S-010 — Steemit notes on LP frequency, keys and totient (j1337, 2019-01-24)
- Source: https://steemit.com/cicada3301/@j1337/cicada-3301-liber-primus-extra-notes-to-share
- Category: meta-fact. Restates the solved "AN END" page decryption (formula `(page - ((key % 29) - offset)) % 29`). Frequencies "e-13.3%, a-11.4%" (of the solved text). Leads: the five-dot tattoo and Portuguese heraldry, 1729 (Hardy-Ramanujan), the I Ching / King Wen sequence.
- Already in corpus: the content is known; the post is not

## S-011 — "The Compass Cipher - Cicada 3301 - Liber Primus" (YouTube, The Hasbeen)
- Source: https://www.youtube.com/watch?v=38b7OVrbGoI (shared on Bluesky by ni-rah.com, 2026-04-05)
- Category: method-proposal (content unreachable). The title and channel came from noembed. The description and transcript could not be reached (YouTube watch pages returned 429).
- Already in corpus: the uncovering-cicada wiki export mentions "Compass Cipher" (export_cur_00000.xml). This is probably the same idea, but the video is not in the corpus.

## S-012 — CicadaCast (official CicadaSolvers podcast) episodes
- Sources: https://www.youtube.com/watch?v=Seej1Kq5c20 "Cicada 3301: Cracking The Liber Primus After 10 Years" (CicadaCast, channel UC2iQwBZlMrZVHsA0Jx0hcvA); https://www.youtube.com/watch?v=_5jCATy9Yx0 "CicadaCast - Episode 02: TOR, The Deep Web Hash and Onion V2 Deprecation"; playlist PL2mziOCk6AUGiQtkAyxx70pusLjmjS2Fn
- Category: meta-fact. Episode 02 covers what the move from Tor onion v2 to v3 means for the p56 deep-web hash search: v2 addresses are no longer reachable, so the "page that hashes to" may now be unreachable. Content not reachable.
- Already in corpus: CicadaCast is mentioned in the corpus (community/archives/TIMELINE.json and the cicadasolvers wp_pages); the transcripts are not in the corpus.

## S-013 — DEF CON 31 talk by the CicadaSolvers leads
- Sources: https://forum.defcon.org/node/246097; PeerTube re-host https://peertube.eqver.se/w/856npwnGSvwAp6BDvU8nkQ (2518 s, uploaded 2026-07-24, no captions); YouTube EU1ftYdZkkI; slides PDF on media.defcon.org (unreachable)
- Category: meta-fact. Abstract: "the ongoing efforts of the CicadaSolvers community to solve Cicada3301's Liber Primus, a book of elder futhark runes and codes that has challenged cryptographers and puzzle-solvers since 2014". Speakers: Taiiwo (founding member), Artorias (creator of CicadaSolvers.com, CicadaCast co-host), Puck, TheClockworkBird. Given 2023-08-10 at 11:30.
- Already in corpus: only as a mention in the cicadasolvers wp_pages. **The slides and transcript are a gap.** Another lane or a session with PDF access should fetch the slides PDF.

## S-014 — CicadaSolvers Discord: public facts
- Source: https://discord.com/servers/cicadasolvers-572330844056715284
- Category: meta-fact. "the largest group currently engaged in cracking the Cicada 3301 Puzzle"; 11,168 members (1,255 online) on 2026-09-28; created 2019-04-29; "regular solving sessions". No public message export was found. 3301archive.com has a "Voice Session Archives" page (Discord voice solving sessions), but its DNS did not resolve for the fetcher.
- Already in corpus: the server ID appears in the wiki export

## S-015 — Claimed "Cicada 3301" organisation after 2017: Cicada 3301 Metaverse LLC / Thomas Schoenberger
- Sources: https://www.cicada3301official.com/ (with /pages/founders-statement.html and /pages/discord-notice.html); Ecency posts by titusfrost (interviews with "Thomas Schoenberger - Cicada 3301 Creator")
- Category: cicada-primary-quote (CLAIMED, NOT AUTHENTIC)
- Text: the Founder's Statement is signed "Thomas A. Schoenberger", dated 2023-03-03: "Cicada 3301 started out as a series of puzzles that allow people to take a pilgrimage of sorts." The Discord notice says the "Cicada 3301 Discord server" closes on 2026-03-01 because of Discord's age verification. The site calls itself "Officially recognized and endorsed by Cicada 3301 Metaverse LLC. Utah, USA." There are also token sites cicada3301token.com and cicada3301global.com. Statements dated 2023-07-14 and 2024-09-01 exist only as PDFs, which I did not fetch.
- Authenticity: **no PGP signature and no key 7A35090F anywhere on the site**. Treat as unauthenticated. The organisation does not mention the LP.
- Already in corpus: Schoenberger and "Metaverse" appear in research-repos/dukotah/ELIMINATION-LEDGER.md and TIMELINE.json; the site itself does not.

## S-016 — Signatures from 7A35090F may now be forgeable (SHA-1)
- Source: https://www.researchgate.net/publication/403192960 (Kaoru Aguilera Katayama, 2026-03-26)
- Category: meta-fact (authenticity)
- Text: "All verified Cicada 3301 PGP-signed messages employed SHA-1 as the digest algorithm (Hash: SHA1)... any future communication bearing the Cicada 3301 PGP signature cannot be trusted as authentic... the final verified Cicada 3301 communication coincides temporally with the disclosure of SHAttered". SHAttered was published in February 2017; the last verified message was in April 2017.
- Caveat: SHAttered is an identical-prefix collision, and a forgery against an existing signature needs a chosen-prefix attack (Shambles, 2020). The risk is real for new messages if the key holder signed attacker-chosen data. It does not let anyone sign arbitrary text without the key. The paper's wording ("chosen-prefix... SHAttered") mixes up the two attacks.
- Testable: yes. Check the hash algorithm of each signature in primary/signed-messages/SIGNATURES.json.
- Already in corpus: no

## S-017 — Armor-header false positive on the April 2017 message
- Source: https://chrisjonesunixmen.hashnode.dev/false-positive-pgp-spoofing
- Category: meta-fact (authenticity). "the original Cicada PGP message was posted April 4, 2017". Editing the third line of the signed message still gives "Good signature" plus the warning "invalid armor header", which "could easily go unnoticed".
- Already in corpus: yes in substance (primary/signed-messages/CONFLICTS-A.md C-01 documents the same gpg behaviour: "invalid armor header")

## S-018 — Unsigned "Cicada 3301" video from April 2018 and the "Liber Secondus email" video
- Source: https://sepiasearch.org results on tube.tinfoil-hat.net: "Avril 18 mp4 Cicada 3301 Reupload" (description "Z 3301 Uploaded on Apr 18, 2018 =UlRG="); "NEW VIDEO CICADA 3301 / ORIGINAL ... New infiltrated video of cicada 3301 Published on 03/26/18"; "Liber Secondus - Cicada 3301 email reference" ("Possible Connection to Cicada #3301")
- Category: cicada-primary-quote (CLAIMED, NOT AUTHENTIC)
- Authenticity: no PGP signature is attached. The community treats the 2018 videos as fakes. Titus Frost's Ecency post says "Marcus Wanner created the spoof. The video that was lost is 'found'." (unverified accusation, about 2023).
- "=UlRG=": base64 "UlRG" decodes to "RTF" (reversed "FTR"). Probably trivial.
- Already in corpus: no match for "april 18" or "2018 video"

## S-019 — Titus Frost streams: Ghent Altarpiece, Fibonacci, Priory of Sion
- Sources: Ecency/Hive posts by titusfrost (2021-2023), with streams on Rokfin and DLive
- Category: hint-interpretation (fringe). "latest deep dive into the Cicada 3301 Liber Primus Puzzle that has lead us to the Ghent Altarpiece and the missing Just Judges panel"; "the music encryption seems to have a connection to the Fibonacci sequence". Other streams link the LP to Rennes-le-Chateau and the Priory of Sion, Mary Queen of Scots ciphers, Tennyson's "Lady of Shalott", and Auriga.
- None of these name a page, rune or number, so they cannot be tested.
- Already in corpus: "Ghent" appears only in cadrypt/cribs/5455criblist

## S-020 — Guess at a 13-year return cycle (Bluesky, usuchu)
- Source: Bluesky @usuchu.bsky.social, 2026-09-01. Category: hint-interpretation. The post ties the name to periodical cicadas (13 and 17 years) and speculates that Cicada will return on 2027-01-04, 13 years after the LP puzzle began (2014-01-04).
- Testable: only by waiting until then. Low value.

## S-021 — Facebook group "Solve Liber Primus" (group 1106448942708061)
- Category: meta-fact. Only the post titles are visible, from search snippets: "Solve Liber Primus"; "Decoding the Liber Primus website" (post 5138704232815825); "Who have solved liber primus ?" (2927453607274243); "Is there a simple way to transcribe pages of Liber Primus ..." (7616261265060097). The posts themselves are behind robots.txt and a login wall.
- Also seen: the fan page facebook.com/Cicada3301.puzzle, which reposts uncovering-cicada links.

## S-022 — Small social claims (low value, recorded for completeness)
- Bluesky @martinrue (2025-07-16; also on X status 1945461490984816681): "There are still 56 pages of Liber Primus unsolved." The community figure is 58 pages / 55 pages plus 2. Popular accounts disagree on the count.
- Bluesky @datafrom-daweb (2024-12-14): says someone commented under "the official Cicada 3301's last post" (which account is not stated).
- TikTok @maverick21112 video 7291352070706318634 "Cicada 3301 The answer to solving Liber Primus" (Oct 2023): content blocked.
- Threads @ivnways (Feb 2025): "Un participante lo describió como 'una Biblia escrita por H.P. Lovecraft'".
- Telegram @liberprimus: user profile titled "1776 A858" with bio "I am." This mixes the a858 reddit mystery and 1776, and has no LP content. The Telegram "Cicada 3301" channel on tgstat is a Russian gambling scam.
- YouTube "Book of Cicada the Liber Primus 'first book'" (Adam Britt, Av1B3NIzzHs): content unknown.
