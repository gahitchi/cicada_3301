# Hash-hunt report

Target (requested digest): `36367763ab73783c7af284446c59466b4cd653239a311cb7116d4618dee09a8425893dc7500b464fdaf1672d7bef5e891c6e2274568926a49fb4f45132c2a8b4`

## Scope and method

The harness performs hashing only; it does not decrypt, transform, or cryptanalyze candidates. Each candidate is tested with every available requested algorithm and each attempt is logged with a 16-hex-digit digest prefix in `hash_hunt_log.txt`. Wayback queries used the requested HTTP availability and CDX endpoints, with a 5-second network timeout and conservative pacing.

Algorithms available:

- `sha512`
- `sha3_512`
- `blake2b`
- `whirlpool`

Whirlpool was available through `hashlib` in this environment.

## Result

**No exact digest match was found.**

## Candidate counts

| Category | Candidates |
|---|---:|
| `source_file` | 790 |
| `document_variant` | 636 |
| `liberprayground_image` | 80 |
| `key_phrase` | 456 |
| **Total** | **1,962** |

The `document_variant` category applies raw, upper-case, lower-case, whitespace-stripped, no-newline, LF, and CRLF variants to solved LP plaintexts and extracted 2012–2014 fenced/PGP message text. `source_file` covers every regular file recursively under `data/source`. `liberprayground_image` covers the image files in the shallow clone. `key_phrase` covers the Part-A literal-key inventory and the same text variants.

## Wayback/CDX availability

The documenting repository plus the requested list produced **26 onion hosts**. No host returned a usable capture body, so no capture URL/timestamp could be hashed or listed as available. Every availability request returned HTTP 429; CDX requests either timed out or returned an empty result. Exact per-host statuses follow.

| Host | Availability API | CDX API |
|---|---|---|
| `4l6uipnstbggwjyv.onion` | `HTTP Error 429: Too Many Requests` | `timed out` |
| `6xyugghhjsnkwfr7.onion` | `HTTP Error 429: Too Many Requests` | `timed out` |
| `auqgnxjtvdbll3pv.onion` | `HTTP Error 429: Too Many Requests` | `timed out` |
| `avowyfgl5lkzfj3n.onion` | `HTTP Error 429: Too Many Requests` | `timed out` |
| `cginiziglyaobyph.onion` | `HTTP Error 429: Too Many Requests` | `timed out` |
| `cu343l33nqaekrnw.onion` | `HTTP Error 429: Too Many Requests` | `timed out` |
| `dfcrm5ys3zbctqxx.onion` | `HTTP Error 429: Too Many Requests` | `timed out` |
| `emiwp4muu2ktwknf.onion` | `HTTP Error 429: Too Many Requests` | `timed out` |
| `erwfcsdvx6pm2rsk.onion` | `HTTP Error 429: Too Many Requests` | `200` |
| `fv7lyucmeozzd5j4.onion` | `HTTP Error 429: Too Many Requests` | `timed out` |
| `gbyh7znm6c7ezsmr.onion` | `HTTP Error 429: Too Many Requests` | `timed out` |
| `ky2khlqdf7qdznac.onion` | `HTTP Error 429: Too Many Requests` | `timed out` |
| `p7amjopgric7dfdi.onion` | `HTTP Error 429: Too Many Requests` | `timed out` |
| `pklmx2eeh6fjt7zf.onion` | `HTTP Error 429: Too Many Requests` | `timed out` |
| `q4utgdi2n4m4uim5.onion` | `HTTP Error 429: Too Many Requests` | `timed out` |
| `q4utgdi2n4m4uim59133.onion` | `HTTP Error 429: Too Many Requests` | `timed out` |
| `qmvrfc5lhpnh6vmg.onion` | `HTTP Error 429: Too Many Requests` | `timed out` |
| `qw7mhchzvuq6f2mf.onion` | `HTTP Error 429: Too Many Requests` | `timed out` |
| `sq6wmgv2zcsrix6t.onion` | `HTTP Error 429: Too Many Requests` | `200` |
| `ut3qtzbrvs7dtvzp.onion` | `HTTP Error 429: Too Many Requests` | `timed out` |
| `w5ka5d2atwcd4cui.onion` | `HTTP Error 429: Too Many Requests` | `200` |
| `wzwmcwmsk5cb7gjn.onion` | `HTTP Error 429: Too Many Requests` | `timed out` |
| `xalj7xmqa5iflsgxuxulnrykhwkfvvxddcnveltkgcamyfouhd5ukgqd.onion` | `HTTP Error 429: Too Many Requests` | `200` |
| `xsxnaksict6egxkq.onion` | `HTTP Error 429: Too Many Requests` | `200` |
| `y2wyuvrqraowagc5.onion` | `HTTP Error 429: Too Many Requests` | `timed out` |
| `zhghspdsttbkbfr7.onion` | `HTTP Error 429: Too Many Requests` | `200` |

Because the service returned no capture records, the “hosts with any captures” set is empty in this run. This is an availability/rate-limit result, not evidence that the historical hosts had no captures.

## Artifacts

- `SOLVE_CHAIN.md` — source-backed solve-chain dossier.
- `hash_hunt.py` — reproducible hash-only harness.
- `hash_hunt_log.txt` — one line per candidate/algorithm attempt plus header.
- `hash_hunt_summary.json` — machine-readable counts, matches, and Wayback statuses.
- `LiberPrayground/` — shallow clone of `relikd/LiberPrayground`; image candidates were included.

## Verification

```text
python3 -m py_compile hunt/hash_hunt.py    PASS
candidates hashed: 1,962
algorithms: sha512, sha3_512, blake2b, whirlpool
exact matches: 0
```

## Wayback retry (paced)

The requested retry used only the CDX endpoint, one request every 15 seconds, a 30-second timeout, and one retry after 60 seconds on HTTP 429. Each original host was tested directly and through `.onion.to`, `.onion.link`, and `.tor2web.org` gateway forms.

- Query targets: 40
- CDX responses with captures: 0
- Unique captures found: 0
- Capture bodies hashed: 0
- Exact target matches: 0

| Query host | HTTP result | Captures |
|---|---|---:|
| `ky2khlqdf7qdznac.onion` | `200` | 0 |
| `ky2khlqdf7qdznac.onion.to` | `200` | 0 |
| `ky2khlqdf7qdznac.onion.link` | `200` | 0 |
| `ky2khlqdf7qdznac.tor2web.org` | `200` | 0 |
| `cu343l33nqaekrnw.onion` | `200` | 0 |
| `cu343l33nqaekrnw.onion.to` | `200` | 0 |
| `cu343l33nqaekrnw.onion.link` | `timed out` | 0 |
| `cu343l33nqaekrnw.tor2web.org` | `timed out` | 0 |
| `6xyugghhjsnkwfr7.onion` | `200` | 0 |
| `6xyugghhjsnkwfr7.onion.to` | `200` | 0 |
| `6xyugghhjsnkwfr7.onion.link` | `200` | 0 |
| `6xyugghhjsnkwfr7.tor2web.org` | `200` | 0 |
| `qmvrfc5lhpnh6vmg.onion` | `200` | 0 |
| `qmvrfc5lhpnh6vmg.onion.to` | `200` | 0 |
| `qmvrfc5lhpnh6vmg.onion.link` | `200` | 0 |
| `qmvrfc5lhpnh6vmg.tor2web.org` | `timed out` | 0 |
| `zhghspdsttbkbfr7.onion` | `200` | 0 |
| `zhghspdsttbkbfr7.onion.to` | `timed out` | 0 |
| `zhghspdsttbkbfr7.onion.link` | `200` | 0 |
| `zhghspdsttbkbfr7.tor2web.org` | `200` | 0 |
| `w5ka5d2atwcd4cui.onion` | `200` | 0 |
| `w5ka5d2atwcd4cui.onion.to` | `timed out` | 0 |
| `w5ka5d2atwcd4cui.onion.link` | `200` | 0 |
| `w5ka5d2atwcd4cui.tor2web.org` | `200` | 0 |
| `dfcrm5ys3zbctqxx.onion` | `200` | 0 |
| `dfcrm5ys3zbctqxx.onion.to` | `200` | 0 |
| `dfcrm5ys3zbctqxx.onion.link` | `200` | 0 |
| `dfcrm5ys3zbctqxx.tor2web.org` | `200` | 0 |
| `xalj7xmqa5iflsgxuxulnrykhwkfvvxddcnveltkgcamyfouhd5ukgqd.onion` | `200` | 0 |
| `xalj7xmqa5iflsgxuxulnrykhwkfvvxddcnveltkgcamyfouhd5ukgqd.onion.to` | `200` | 0 |
| `xalj7xmqa5iflsgxuxulnrykhwkfvvxddcnveltkgcamyfouhd5ukgqd.onion.link` | `200` | 0 |
| `xalj7xmqa5iflsgxuxulnrykhwkfvvxddcnveltkgcamyfouhd5ukgqd.tor2web.org` | `200` | 0 |
| `erwfcsdvx6pm2rsk.onion` | `200` | 0 |
| `erwfcsdvx6pm2rsk.onion.to` | `200` | 0 |
| `erwfcsdvx6pm2rsk.onion.link` | `200` | 0 |
| `erwfcsdvx6pm2rsk.tor2web.org` | `200` | 0 |
| `sq6wmgv2zcsrix6t.onion` | `timed out` | 0 |
| `sq6wmgv2zcsrix6t.onion.to` | `200` | 0 |
| `sq6wmgv2zcsrix6t.onion.link` | `timed out` | 0 |
| `sq6wmgv2zcsrix6t.tor2web.org` | `200` | 0 |

### Capture URLs and timestamps

No capture records were returned by the retry queries.
