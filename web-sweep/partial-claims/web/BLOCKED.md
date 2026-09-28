# Blocked / unreachable during the web sweep (2026-09-30)

- reddit.com (all), fandom.com (uncovering-cicada, unc0vering-cicada), archive.org, x.com, youtube pages, discord: blocked by policy/proxy.
  - Worked around for fandom: full MediaWiki export of uncovering-cicada (1,763 pages, incl. talk/blog) inside github.com/Dukotah/cicada3301 corpus/C-community/wikis/. 542 titles in their title list were not exported; none look claim-related (User:Solvebot, User:Sonof666/Main page).
  - Worked around for cicada3301.boards.net (robots/timeout): Wayback captures of 71 threads in the same Dukotah corpus. Posts after 2023 are not covered.
  - Not worked around: unc0vering-cicada.fandom.com/wiki/53cr37-layer (only secondary summary), x.com/Jizseid/status/1875739692987248715 ("Liber Primus keys"), file.io/cBvcPMpm6sav.
- Reddit bodies: nearly every r/cicada and r/CicadaSolvers claim post from 2022 onward is `[removed]` in arctic-shift (automod), with no comments. 30 such claims are recorded title-only (W-020..W-049). Images for Acceptable_Victory70 (i.redd.it/ginktaeil1ag1.png, 5vszd2gjm1ag1.png, h8aas3nmn1ag1.png) were not fetched.
- arctic-shift: frequent 429 and 422 (the full-text `query=`/`selftext=` and several `title=` searches returned 422 after the first few calls; `limit=100` combined with `before=` also returns 422). Comment search by `body=` works but WebFetch only returns summaries.
- api.pullpush.io: 429 on every attempt.
- curl/git to arctic-shift: proxy CONNECT 403 (only WebFetch works). git clone of github.com/krisyotam/cicada3301 asked for credentials (private/renamed).
- calypne.boards.net/thread/76 and cicada3301.boards.net live: robots.txt fetch timeout.
- scribd.com/document/982920291 ("Cicada Liber Primus Decryption With Visual"): JS-only, no content.
- tiktok.com discover pages: robots disallowed (TikTok claim "@the.unhinged.doctor" 5.jpg and @maverick21112 video 7291352070706318634 unread).
- YouTube: only titles via search (e.g. "The Compass Cipher - Cicada 3301 - Liber Primus", 38b7OVrbGoI); descriptions unread.
- warosu: /x/ is not archived there; only /sci/ searched.
