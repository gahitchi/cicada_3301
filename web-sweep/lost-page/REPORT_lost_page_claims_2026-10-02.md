# Claims that a Liber Primus page is lost or missing (web check, 2026-10-02 ~11:15 local)

Searched: 12 web searches (Google-style), Wikipedia, 3301archive, boxentriq, connortumbleson parts 2-4, nahgcorp substack, steemit, medium; reddit via arctic-shift (r/cicada, r/cicada3301; r/CicadaSolvers and r/LiberPrimus title searches time out with 422); HN Algolia; plus the held fandom wiki export, boards.net threads and cicadasolvers.com WordPress dump in external/community/dukotah-C/, and the held research repos.
Blocked here: fandom live, YouTube (CicadaCast ep. 02 "TOR, The Deep Web Hash and Onion V2 Deprecation", youtube.com/watch?v=_5jCATy9Yx0), monokro.me (402), DEF CON 31 slides, Discord.

## Result
No source claims a missing or withheld page of the book itself. Every claim of a "lost page" is about the AN END deep-web page.

| # | Claim | Source | Credibility | Already tested by us? |
|---|---|---|---|---|
| 1 | The AN END page "has never been found" | cicadasolvers.com AN END page (held WP dump); every guide | Fact (no one has ever reported a preimage) | Yes: T57, T184 (126,456 hashes, 0 hits) |
| 2 | The AN END page was likely lost when Tor v2 onions were retired (Oct 2021), never mirrored | Dukotah ELIMINATION-LEDGER (2026-08, lines 167, 241, 617); CicadaCast ep. 02 title | Inference, but well checked: IA .onion items for 5 of 8 Cicada onions are 2020 re-uploads of held files; onion7 index lists only 0-57.jpg | Yes: Dukotah 2,706 tests, our T184. Untried by anyone: Tor2web proxy captures (onion.to, tor2web.org) in Wayback CDX, address unknown; archive.org is blocked here |
| 3 | The AN END page is the "59th missing page" of LP2, and the 2016 message refers to it (the 2016 message splits into three blocks of 59 runes; 59 is the 17th prime) | uncovering-cicada wiki "2016 Message" (rev. 2024-09-01), crediting a Discord analysis by 7he5haman | Numerology, post hoc; "some people refer to" with no Cicada statement | Partly: the 2016 message as key is closed (J9/T54, D4). The 59-rune split itself was not checked; it is a count, not a key |
| 4 | Address of the AN END page is gated behind solving LP2 (each 2014 onion's solved text gave the next address) | Dukotah ledger line 241 | Plausible from the 2014 chain grammar; untestable without a decrypt | Same as our T184 reading 2 |
| 5 | rtkd transcription has 57 LP2 pages vs 58 images, "one LP2 page missing or merged" | pitchfork notes/uncracked-inventory.md line 55 | Wrong: our atomic/ dataset aligns rtkd pages 15-72 to images 17-74, 58 LP2 pages, cross-checked against the images | n/a (counting error) |
| 6 | Reddit posts titled "Missing a page?" (2023, 10s1qt7), "A missing page and an idea on how to solve it" (2019, ea8tsc), "What's with all the missing pages" (2020, hae0o9) | r/cicada via arctic-shift | 10s1qt7 body removed, one comment with an ibb.co photo; ea8tsc deleted, its only comment is LP2 page 0 transliteration; hae0o9 is about websites dropping title pages | Nothing to test |
| 7 | Other lost 2012-2014 material: 2014 onion contents were volatile ("when they go offline, details are often lost"); Onion5 Goya-portrait HTML unknown; 2013 TCP-server email; 2012 onion contents | wiki "List of missing information" (rev. 2026-03-30), "2014 Puzzle Facts Part 5" | Fact that these are lost; none is an LP page | Already in our map as "lost for everyone" (AN END page, 2013 telnet hint, original PDF) |

## What is new versus our earlier sweep
- The "59th missing page" reading (claim 3) was not in our catalogue.
- Tor2web-proxy Wayback captures are the one archival route nobody reports trying (needs archive.org, which only the user can reach, and the address is unknown, so it would mean scanning onion.to / tor2web captures from 2014-2021 for any page whose SHA-512 matches).
