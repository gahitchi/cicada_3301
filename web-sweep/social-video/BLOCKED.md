# BLOCKED: social / video / chat lane (2026-09-28)

| Target | How tried | Result |
|---|---|---|
| YouTube watch pages (Seej1Kq5c20, EU1ftYdZkkI, _5jCATy9Yx0) | WebFetch www.youtube.com/watch | 429. The proxy said "do not fetch again". **Do not retry from this session.** |
| YouTube search, channel RSS, /api/timedtext | WebFetch | robots.txt disallowed (the channel page gave only the channel ID UC2iQwBZlMrZVHsA0Jx0hcvA) |
| YouTube oEmbed | noembed.com/embed?url=... | WORKS for single videos (title and channel only); returns binary for playlists |
| Invidious / Piped / yewtu.be | inv.nadeko.net (401), invidious.nerdvpn.de (robots), yewtu.be (robots), pipedapi.kavin.rocks (robots parse fail) | blocked |
| Transcript services | youtubetranscript.com | "YouTube is currently blocking us" |
| DEF CON 31 slides PDF | media.defcon.org via WebFetch (x2); curl | robots.txt ReadError; curl CONNECT 403 |
| Scribd copy of the slides | WebFetch | JS error page |
| X/Twitter | x.com (robots), xcancel.com (451), nitter.net (connection failed), nitter.poast.org (DNS), syndication.twitter.com / cdn.syndication.twimg.com / publish.twitter.com oembed (robots) | blocked; search-engine snippets only |
| Facebook | www., m., mbasic. group post URLs | robots.txt disallowed; snippets only |
| Threads, TikTok (page and oembed), Pinterest, Instagram | WebFetch | robots.txt disallowed |
| Tumblr | tumblr.com/tagged (JS, empty); thespookscoop.tumblr.com (robots fetch failed) | blocked |
| Bluesky | public.api.bsky.app (403); bsky.app web (JS) | **api.bsky.app/xrpc/app.bsky.feed.searchPosts WORKS**, though quoted phrases often time out |
| Mastodon | /api/v2/search (empty without auth); infosec.exchange tag timeline (422); toot.cafe (robots) | **mastodon.social /api/v1/timelines/tag/<tag> WORKS** |
| PeerTube | sepiasearch.org API and instance API | WORKS; the DEF CON re-host has no captions |
| Discord | discord.com/api/v9/invites (429); invite pages (JS) | the discord.com/servers/<slug> directory page WORKS |
| 3301archive.com (Voice Session Archives, Gematria page) | WebFetch x2 | DNS "Name or service not known" from the fetcher |
| Telegram | t.me/s/cicada3301, /cicadasolvers, /liberprimus | these are user or contact pages, not channels; no public channel found |
| PeakD | peakd.com post | JS required. **ecency.com and hive.blog render the same Hive posts and WORK** |
| Twitch | not reached | no search budget left to find channels; twitch.tv needs JS |
| WebSearch | - | the session-wide budget (200 calls) ran out after about 26 searches in this lane. The fallback engines (DuckDuckGo html, Bing, Mojeek) are all robots-blocked for WebFetch |
| cicada3301official.com statements PDFs (2023-07-14, 2024-09-01) | not fetched | PDF links were not listed by the summarizer |

Leads not followed for lack of search or fetch access: unc0vering-cicada.fandom.com (a separate fork wiki with a "53cr37-layer" page, found in a search result; may not be blocked like uncovering-cicada), the Rokfin/DLive streams by titusfrost, the statement PDFs at cicada3301official.com, the connortumbleson.com "AI & Cicada 3301" post (blog lane), and the cicadasolvers.com/quickstart "Liber Primus Cryptanalysis Briefing" (likely already in the corpus through the wp_pages capture).
