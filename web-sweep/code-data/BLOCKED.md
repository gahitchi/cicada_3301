# BLOCKED (code-data lane)

- curl api.github.com -> 403; curl github.com/topics -> 403 (proxy). Use WebFetch / git clone.
- curl codeberg.org API and huggingface.co API -> connection failed (000).
- curl gitlab.com API v4 and registry.npmjs.org search -> 200 (work).
- github.com/krisyotam/cicada3301 (33 stars, topic pages list it updated 2026-08-14): git clone/ls-remote asks for credentials (repo private or deleted), raw.githubusercontent 404 on main/master; WebFetch of repo root returned a (possibly cached) README summary, tree pages robots-disallowed. Contents not obtained.
- github.com/search (repo search) via WebFetch: ROBOTS_DISALLOWED. github tree/ pages: ROBOTS_DISALLOWED for WebFetch; repo root pages and topic/org pages work.
- GitHub issues/pulls pages with query strings (?q=, ?state=closed): ROBOTS_DISALLOWED. Plain /issues on rtkd/iddqd and relikd/LiberPrayground shows 0 issues. PRs were read by git fetch refs/pull/N/head instead.
- codeberg.org/explore/repos?q=cicada: ROBOTS_DISALLOWED (and the API fails under curl), so Codeberg was covered only by WebSearch (site:codeberg.org), which found nothing LP-specific.
- huggingface.co: curl CONNECT 403 (proxy policy). WebFetch of the dataset card works; parquet files for Type-1-Civilisation/Cicada-3301-Liber-Primus were not downloaded.
- zenodo.org: curl API CONNECT 403. WebFetch of record pages works, but https://zenodo.org/records/18199474/files/liber-primus__keys.txt returned HTTP 429 (rate-limited, told not to retry). The Becker "translation"/keys files were not read.
- Kaggle / Colab: WebSearch only; no LP notebooks or datasets surfaced.
- Large clones not kept: gl__DeveloperMos stegoveritas 7z (1.2 GB) was deleted for disk space; mortlach/lp_hangman and cicada-solvers/Red_Rune_Cribs large wordlists were not copied (>0.5 MB data, low novelty).
- cicada-solvers/gutenberg-txt: clone failed. cicada-solvers/project-runeberg: empty.
