# external/ — Cicada 3301 / Liber Primus material gathered 2026-09-28

1,150 files, about 197 MB. Every file is listed in `MANIFEST.csv` with its path, size, sha256, source (repo@commit) and status. Leads and anomalies for the analysis threads are in `ANOMALIES.md`.

**Status legend:**
- `used-before`: the v7 to v9 research already used this file, from local copies that never reached the project folder.
- `partly-new`: some of it was seen before.
- `new`: not in the v7 addendum, v9, LANDSCAPE or the method catalogue.

All sources are public GitHub repos, cloned shallow on 2026-09-28.

| Folder | Status | What | Source |
|---|---|---|---|
| `primary/iddqd/` | used-before / partly-new | 75 LP page JPEGs, the rtkd master and sentence transcriptions, translation, keys, index, the OutGuess output per page, the 2012 files (answering-machine MP3, Mabinogion book code, final.jpg), the Cicada OS files (761.MP3, folly, wisdom), the Interconnectedness MP3 and payload, the 2016 4gq25.jpg, the BabelStone font | rtkd/iddqd@f2267b0 |
| `primary/signed-messages/` | new | 80 distinct PGP messages 2012-2017, all 3 key copies, `SIGNATURES.json` (gpg verification per file: 137 valid, 2 invalid mirror copies, 1 unsigned), `SIGNATURE-TIMELINE.json` (56 distinct signature timestamps), `TRAILING-DATA.json`, Lane A report | Dukotah/cicada3301@978b8cf corpus/A |
| `primary/ibotpeaches/` | new | The same messages arranged by year, including the LP1 page signatures (00-02, 10-13) and the onion7 LP2 release message | iBotPeaches via Dukotah |
| `primary/signed-payloads/` | new | The 2014 LP hash-block payloads as bytes | Dukotah corpus/A |
| `primary/onion-pages/` | new | Onion README captures, the three RSA hex strings (761, 1033, 3301), Internet Archive items (845145127, the avowy onion's `3301` file, the MIDI, a 2024 cicada zip) | Dukotah analysis/armada_osint, corpus/D |
| `primary/2014-2017/` | new | Decoded Interconnectedness payload, 2016 pastebin, 1711141131131.xyz captures (2017), 2016 4gq25 OutGuess output | Dukotah corpus/A |
| `community/dukotah-C/` | new | IRC logs (2013 winners leak, onion3 Linode), 2013 Twitter feed and tweet sheet, cypherpunks and metzdowd mailing-list extracts, boards.net forum captures (2016), uncovering-cicada wiki export, reddit archive | Dukotah corpus/C |
| `community/transcriptions/` | new | Independent transcriptions: henkman, Taiiwo, aautcsh/idkfa, thomasandfriends, zenodo 18199474, plus PAGES.json, the henkman 2016 conflict and page adjudications | Dukotah corpus/B |
| `community/archives/` | new | Wayback capture byte-diffs, a 2012-2017 event TIMELINE.json | Dukotah corpus/D |
| `community/jens-wedin/` | new | The scream314 transcription, code pages 66-68 as numbers, the rtkd String 4 hex | jens-wedin/liber-primus@b15b81b |
| `community/cadrypt/` | new | Crib sentence lists, and 35 MB of OEIS sequences reduced mod 29 (a ready key-candidate list for sequence-key tests) | localavaster/cadrypt@2a6c103 |
| `community/dwh-hashcat/` | new | AN END deep-web-hash brute-force masks and logs | cicada-solvers/Cicada-DWH-HashcatAttempts@cf79ffd |
| `community/claims/2retooz-27x27/` | new | Claimed plaintext for LP2 pages 0-2 (unverified), with its rune file | 2retooz270703@c3e308d |
| `research-repos/` | new / partly-new | Findings documents only, no bulk run output: Dukotah (LEDGER.json with 162 entries, PROBLEM.json, corpus reports, OSINT sweep), mariostabile1 (2^32 Perl/POSIX/xorshift sweeps), wazar (overnight explorations), Leo-Y-Zhang, jens-wedin (62-section report and paper), TheronEagle, Pitchfork-and-Torch, AegisTrustCore HMS, yo-yo-yo-jbo, r4nd0mD3v3l0p3r | see MANIFEST.csv |

**Not copied:**
- the Cicada OS ISO (only a Git LFS stub is reachable);
- wazar's 4.7 GB of run output;
- the Ra Contact PDFs in the 2retooz repo (not Cicada material);
- running-key book corpora (Dukotah and jens-wedin both hold Gutenberg texts; T14 closed that lane).

See `ANOMALIES.md` section C for what could not be reached.
