# External material: anomalies and leads for the analysis threads (2026-09-28)

Written by the "external files" thread. Everything here is either **checked** (I ran it, the command is named) or **reported** (a community repo says so and I did not re-run it). Doctrine still applies: nothing below is a finding until it passes the shuffle gate with a positive control.

## A. Checked in this thread

### A1. The 05.jpg trailer is real Cicada content; jens-wedin's "corruption artifact" closure compared the wrong page
- jens-wedin REPORT §58 closes the 05.jpg appended blob as "a scream314 corruption artifact", because krisyotam's `2014onion7/5.jpg` is a clean single JPEG.
- `2014onion7/5.jpg` (667,716 B, git blob d80bf744…) is **byte-identical to iddqd image 22.jpg**, which is **LP2 page 5**. The onion7 drop holds LP2 pages 0-57 only. It is not LP1 image 05.
- iddqd `05.jpg` is 673,066 B, its first image ends at byte 336,351, and the file ends `…e0 ff d8 ff`. That is a byte-reversed JPEG ending in a reversed SOI, not a truncated file. This matches our own reading in `pdf-provenance/REPORT_images_only_2026-09-28.md` (reversed hidden JPEG + 360 bytes of hex ASCII giving the 1033 square).
- So §58 does not close anything, and our 05.jpg result stands. It also means the community's "every LP image is a clean single JPEG" belief is wrong for 05.jpg.

### A2. Word-length pattern [6,7,6,3,6,4,3,3] (TheronEagle "lead #0") does not repeat in LP2
- In the rtkd transcription (words joined across line breaks), it occurs **once**, at word 1,665 on LP2 page 30. It occurs nowhere else in pages 0-57.
- Pages 0-54 have 0 repeated 8-word length patterns, against a mean of 0.95 for shuffled word orders (200 shuffles). Not an anomaly. TheronEagle's second hit ("block 44 / page ~61") must come from a different segmentation.

### A3. PGP signature timestamps (56 distinct signatures, 2012-01-05 to 2017-04-04)
- Source: `primary/signed-messages/SIGNATURE-TIMELINE.json` (Dukotah Lane A, gpg `--list-packets`).
- Exploratory scan: 1 prime timestamp (about 2.7 expected), none contains 3301 or 1033, seconds fields spread 1-59. Nothing stands out.
- The LP2 release signature (onion7 `message.txt.asc`) is **2014-04-02 08:49:51Z, Unix 1396428591**. It lies inside the T20v timestamp-seed window (2013-01-01 to 2014-06-01), so that lane already covers it. The 2015, 2016 and 2017 signature times lie outside T20v, but those messages came after LP2.

## B. Reported by others and relevant to open lanes (not re-run here)

| # | Claim | Source | Why it matters here |
|---|---|---|---|
| B1 | Full 2^32 seed sweeps of **Perl srand/rand(29), POSIX srand48/lrand48 %29 and xorshift32 %29** at LP2 offset 0: all null (rigid decoder, FWER 0.01 threshold −12.06, planted seed −11.24) | `research-repos/mariostabile1/L5-seed32_RESULTS.md` (2026-09-24) | Overlaps our T24 (Perl). It adds POSIX lrand48 and xorshift32, which neither T21 nor T24 ran at 2^32. It uses a rigid decoder only, so keyskip/literal-F coverage is still ours. |
| B2 | Dukotah's open queue: PHP mt_rand (both twists) and glibc full 2^32 (R28-L4, in flight); the **Marsaglia Random Number CDROM** as a public physical pad (B-13, "cheapest live public-pad item", unswept, 679 units about 21 CPU-h) | `research-repos/dukotah/LEDGER.json` | The Marsaglia CDROM is the one published pad nobody has swept. It is external to Cicada, so our T18v did not cover it. |
| B3 | **Chain-cipher fingerprint**: only c_i = c_{i-1} + s_i with s in 1..28 (or key-skip-on-collision) reproduces the 0.66% doublet rate on the known plaintext; Δc is flat and independent of c_{i-1} | `research-repos/leo-y-zhang/docs/FINDINGS.md` | Consistent with our C2/T16. Worth checking against our skip-aware decoder (keyskip is the same family). |
| B4 | Doublet positions within words: second rune of the 86 doublets sits at word position 0:23, 1:12, 2:21, 3:7, 4:8, 5:6, 6:5, 7+:4 | Leo FINDINGS | Position 0 (word-initial) is heavy: 23/86 doublets straddle a word boundary. Under the "everything intended" view, test whether the boundary doublets carry structure (pages, sums). |
| B5 | Ciphertext ᚠ counts per section lack the excess an F-passthrough scheme would give (p3-7: 26 vs 57 expected) | Leo FINDINGS | Bears on the literal-F rule in our decoder. |
| B6 | Onion server anomalies: ports 5240-5243, mock uptime "1 days 0 hours 33 minutes 14 seconds" (= 1033 + 14 s), leaked host li676-224.members.linode.com / 106.186.123.224, `<head>` malformations that differ per onion. "Never resolved as a channel" | Dukotah LEDGER H-01, `research-repos/dukotah/OSINT-SWEEP-2026-07-27.md` | A designed-looking numeric detail. The raw HTML is **not** in Dukotah's git (held on their disk only), so we could not re-check it. |
| B7 | The 2016 message clauses "its words are the map" and "their meaning is the road" have never been treated as first-class objects; only "their numbers are the direction" was attacked | Dukotah LEDGER F-02 | A reading-order or selection rule, not a key, so it fits the math-pattern thread. |
| B8 | Pages 66-68 code block = rtkd's 256-byte "String 4", verified 256/256; 132 hashes (12 renderings × 11 algorithms) of it do not match the AN END hash | jens-wedin REPORT §53, §59; `community/jens-wedin/rtkd_string4.hex`, `code_pages.txt` | Already our lane (T22 covers keyed streams). The numeric files are here for reuse. |
| B9 | AN END deep-web hash: hashcat masks for all IPv4 addresses, all byte strings up to 5 bytes and US phone numbers, under SHA-512, SHA3-512, BLAKE2b-512, Whirlpool and Streebog: no match. Leo hashed 692,438 archive candidates: no match | `community/dwh-hashcat/`, Leo `outguess/RESULTS.md` | Closes the cheap DWH guesses. |
| B10 | OutGuess 0.2 over all 75 images with no key and 96 keys: recovers every known 2014 payload and nothing else. Every unsolved page yields exactly 58,152 bytes of noise at entropy 7.99 | Leo `outguess/RESULTS.md` | Independent replication of our OutGuess closure. |
| B11 | **Claimed plaintext for LP2 pages 0-2** ("AS I GO, THE WEATHER TURNS COLD. I MAY CRY NOW. THE IDEA OF THE END IS DEATH.") via a 27×27 grid of the 729 runes plus totient and Möbius steps, with gematria "coincidences" (233 = 51st prime, 232 = φ(233)) | `community/claims/2retooz-27x27/` (updated 2026-09-21 to 09-28) | Unverified. It uses post-hoc numerology, the pattern our doctrine warns about. It is for the community-attempts thread to adjudicate with our oracle, which should take minutes. |
| B12 | wazar overnight run R05: best "shared-key" crib implication NWEATHATHEOURG scored −3.82, barely above the shuffled-search maximum of −3.86; R04 period-32 fit on page 49 gave the training prefix HOETHETINGITHING… that fails continuation | `research-repos/wazar/overnight-01/REPORT.md` | Examples of flexible-key overfitting. Useful as negative calibration. |

## C. What could not be reached, and what only the user can get

- **Cicada OS `3301.iso`**: iddqd holds it as a Git LFS object. This session's git proxy serves anonymous clones but not LFS objects, and archive.org is blocked. Only the user can supply it. It was already audited in the v7 addendum Part 10, so this matters only for re-runs.
- **Blocked hosts**: web.archive.org, archive.org, uncovering-cicada.fandom.com (402), reddit, pastebin, boards.net, gist. Dukotah's corpus already holds captures of the wiki, boards.net, reddit and pastebin, and those are copied here.
- **Not in any public git**: Dukotah's untracked 2.5k files (raw onion HTML with the server-status pages, the Discord exports, the 35 MB reddit comment dump, the 2014 onion7 full drop). krisyotam/cicada3301, which mirrored the onion7 drop, now answers "authentication required" (renamed, deleted or private).
- **Lost for everyone**: the AN END deep-web page; the 2013 telnet "hint" pastee text; any original PDF of LP (see `pdf-provenance/REPORT_pdf_provenance_2026-09-28.md`).

## D. Closed: "executable" LP files in scream314/cicada3301 (checked 2026-09-28)
- 390 of the 410 files in scream314/cicada3301 are stored with git mode 100755 (executable bit). That includes all 75 `thumbnails/liber-primus-complete/thumb.NN.jpg`, the full page images and the Markdown docs. GitHub labels such files "Executable File". rtkd/iddqd stores its 75 page images as 100755 too.
- The bit came from the 2018 initial commit (every file added then is 755). Only files edited later are 644. The author reset one by hand in 2022 (`magicsquares.txt` 100755 to 100644). This is a filesystem/permissions habit of the committer, not file content.
- Content check: all 76 thumbnails are plain single JPEGs (1 SOI, 0 bytes after EOI, no MZ or ELF header). The 75 full pages in `assets/2014/liber-primus-complete/` are byte-identical to iddqd's.
- The 9 thumbnails with JFIF density 1x1 (00-03, 08, 10-13) are exactly the OutGuess carriers; the others say 400 dpi. The thumbnailer copied the source header, which matches our encoder families A and B. Nothing new.
