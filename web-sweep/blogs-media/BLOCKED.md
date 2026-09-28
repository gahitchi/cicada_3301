# BLOCKED / unreachable (blogs-media lane)

| URL / pattern | How tried | Result |
|---|---|---|
| media.defcon.org (DEF CON 31 CicadaSolvers slides PDF) | WebFetch (twice, two runs), curl via proxy | robots.txt fetch ReadError; curl CONNECT 403 |
| scribd.com/document/967815132 (mirror of same slides) | WebFetch | JS-only page, no text |
| r.jina.ai proxy for the PDF | WebFetch | refused: "known web proxy/relay" |
| youtube.com/watch?v=EU1ftYdZkkI (talk video) | WebFetch | 429 |
| youtubetranscript.com, youtube-transcript.io | WebFetch | "YouTube blocking subtitles" / robots failure |
| api.semanticscholar.org | WebFetch | 429 |
| export.arxiv.org API, arxiv.org search | WebFetch | robots disallowed / proxy 429 |
| zenodo.org/api/records | WebFetch | robots disallowed (record pages 429 earlier) |
| googleapis.com/books | WebFetch | 429 |
| amazon.co.uk product pages | WebFetch | robots disallowed |
| goodreads.com | WebFetch | empty content |
| brill.com | WebFetch | 403 |
| telegraph.co.uk | WebFetch | SITE_BLOCKED |
| malicious.life | WebFetch | maintenance page |
| 3301archive.com | WebFetch | DNS fail |
| dblp.org API, scholar.archive.org, zenodo.org/search | WebFetch | robots disallowed |
| api.openalex.org | WebFetch | intermittent 429 (one query succeeded) |
| api.crossref.org (2nd run) | WebFetch | 429 |
| uncovering-cicada / unc0vering-cicada fandom | WebFetch | 402; breezewiki.com captcha; antifandom robots |
| inv.nadeko.net (Invidious captions), youtube timedtext | WebFetch | 401 / robots |
| infocon.org mirror of DEF CON media | WebFetch | robots ReadError |
| onhexgroup/Conferences GitHub mirror | git sparse clone | cloned, no DEF CON 31 deck present |
| clevcode.org/author/je/ | WebFetch | 404 |
| imdb.com | WebFetch | robots |
| oalib-perpustakaan.upi.edu | WebFetch | TLS error |
| core.ac.uk search | WebFetch | robots |
| base-search.net | WebFetch | Anubis anti-bot page |
| openaccess.uoc.edu (Spanish thesis on Cicada-style challenges) | WebFetch | access denied |
| boingboing.net 2026 article | WebFetch | 403 |
| zenodo file download (18199474 Fn_key.txt) | WebFetch | proxy 429 ("do not retry") |
| scribd.com/document/405154478 and 982920291 | WebFetch (/document and /embeds) | JS client challenge |
| hn.algolia.com search_by_date (2nd call) | WebFetch | proxy 429 |

Notes: WebFetch proxy became rate limited (429) repeatedly during this run; openalex succeeded once. Semantic Scholar never succeeded (both runs). DEF CON 31 CicadaSolvers slides/video content remains unobtained; the only public text is the abstract.
