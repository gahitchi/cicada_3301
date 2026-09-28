# BLOCKED / unreachable (languages lane)

| Site / pattern | How tried | Result |
|---|---|---|
| zh.wikipedia.org, ru.wikipedia.org | WebFetch (zh-hans path and /wiki/ path) | "This domain is cache-only and cannot be fetched" |
| zhuanlan.zhihu.com | WebFetch | 403 |
| habr.com/ru/search | WebFetch | robots.txt disallowed (articles themselves fetch fine) |
| api.bilibili.com search | WebFetch | robots.txt disallowed |
| tieba.baidu.com search | WebFetch | 403 |
| t.me/s/cicada3301 | WebFetch | page returns only contact card, no posts (not a public channel preview) |
| namu.wiki/w/Liber Primus | WebFetch | 404 (no such article) |
| eksisozluk.com/liber-primus | WebFetch | 404 |
| he.wikipedia.org, fa.wikipedia.org | WebFetch | cache-only |
| wikiwand.com (zh, ru mirrors) | WebFetch | 403 |
| zoomit.ir | WebFetch | robots.txt fetch timeout |
| hamichlol.org.il | WebFetch | robots.txt disallow |
| habr.com comment pages | WebFetch | the proxy returned 429 and said not to retry; article pages had fetched fine before that |
| arctic-shift reddit API | WebFetch ×5 over ~1 h | 429 (other sessions probably hitting it), then 400 on a query without subreddit |
| bing.com, duckduckgo.com/html, yandex.ru, mojeek.com | WebFetch as alternative search engines | all robots-blocked |
| gall.dcinside.com | WebFetch | empty body returned |
| YouTube (JA/ID/FA videos) | not attempted; no transcript route | — |
| WebSearch | — | the session-wide 200-search budget ran out mid-sweep (after ~75 searches from this lane). The Korean community sites (clien/fmkorea/ruliweb/tistory/naver), JP qiita/zenn/hatena, BR tabnews/medium, and RU cyberforum/linux.org.ru/dzen/vc.ru domain-restricted queries were never run |

Notes that worked: WebSearch with `allowed_domains` = one native site (pikabu.ru, habr.com, zhihu.com, bilibili.com, note.com, wykop.pl, namu.wiki, jeuxvideo.com, dcinside.com, 2ch.life, douban.com) is the only way to get native-language results; without it the engine returns English pages. `vk.com` in allowed_domains was rejected by the search proxy (HTTP 400). GitHub `git clone` works for repos found this way.
