# cicada-official/ — official Cicada 3301 files, 2012-2017 (collected 2026-10-04)

An index of every official Cicada file we could reach, plus byte-exact copies of the ones the
project did not hold before. Files already in the project are referenced, not copied.

## Read this first: the shared folder rewrites media files

The project file store inserts a C2PA "content credentials" block into every **JPEG, PNG, GIF and
MP3** saved under `/mnt/project-files`, whatever the file name or extension (tested 2026-10-04:
`.jpg`, `.jpg.orig`, a JPEG with no extension, `.png`, `.gif`, `.mp3` all changed; `.ogg`,
`.bmp`, `.mid`, raw binaries and `.tar` did not). So:

- **Byte-exact originals live only inside `archives/*.tar`.** Extract them to local disk with
  `bash tools/extract.sh archives/<year>.tar <local dir>` before any byte-level work (pads, OutGuess, offsets, hashes).
- `browse/` holds extracted copies for looking at. Its images and MP3s are store-altered: do not
  use them for byte work.
- This also applies to media already in the project. `external/primary/iddqd/2013/02/761.MP3`
  is 4,016,544 B; the real file is 4,010,732 B (5,812 B inserted near the start). The LP page
  JPEGs in `external/` each carry an extra 5,771 B segment. Pristine copies of the 75 LP pages,
  761.mp3 and Interconnectedness are in `archives/2013.tar` and `archives/2014.tar`
  (status `held-altered` or `new` in the manifest).

## Layout

| Path | What |
|---|---|
| `MANIFEST.csv` | One row per file seen in any source (1,726 rows). Columns: year, stage, status, kind, provenance, pgp, sig_time, bytes, sha256 (of the original bytes), source repo@commit and path, archive + member if copied, project_path if already held, dup_of, note. |
| `SIGNATURES.csv` | PGP result for every copied file that contains a PGP block, verified against Cicada's key 6D85 4CD7 9333 22A6 01C3 286D 181F 01E5 7A35 090F. |
| `archives/2012.tar` ... `2015-2017.tar`, `accounts.tar` | Byte-exact copies of new files, by year. Member path = `<source>/<path in source repo>`. |
| `archives/2012-subreddit-crawl.tar` | HTML crawl of r/a2e7j6ic78h0j, the 2012 subreddit where Cicada posted the book-code ciphertexts (reddit is blocked from here). |
| `browse/` | The same files extracted, for viewing only (see warning above). |
| `BLOCKED.md` | What is still missing and where the user can fetch it. |
| `tools/extract.sh` | Extract an archive to a local folder and check every sha256 against the manifest. |

## Status values

- `new`: not byte-present anywhere in the project before; copied.
- `held-altered`: the project holds a store-altered copy (JPEG with C2PA stripped matches); the pristine original is copied.
- `held`: byte-identical file already in the project; see `project_path`.
- `dup`: same bytes as another source row (`dup_of`); not copied twice.
- `header-variant`: an LP page JPEG whose scan data and tables equal the iddqd original; only header segments (JFIF/EXIF) differ. Not copied.
- `lfs-stub`: a Git LFS pointer; the real file is not reachable here (see BLOCKED.md).
- `excluded`: web-save CSS/icons, book texts, community logs.

Provenance: `verified` (good signature by Cicada's key), `unsigned-but-traceable` (from a
puzzle stage, consistent across sources, no signature covers it), `derived` (a solver's
decode of an official file, e.g. OutGuess output, `.rev`, XOR results), `unverified` (bad
signature on this copy, or another key).

## Sources (all public GitHub, shallow clones 2026-10-04)

| Source | Commit | Used for |
|---|---|---|
| cicada-solvers/neuroretransmit-cicada | b13600373d34 | Main source: 2012-2017 stage by stage, the full 2013 Cicada OS disc contents, onion dumps |
| scream314/cicada3301 | 10733feb487b | 2012-2016 assets, the 75 LP pages as released on onion 7 |
| cicada-solvers/The-Complete-Cicada3301-Archive | c3127e0e9eb5 | Onion 7 drop, 2013 OS videos, 2012 site and subreddit saves, signed messages |
| cicada-solvers/a2e7j6ic78h0j-archive | d508ca343ecf | 2012 subreddit crawl |
| cicada-solvers/document-cicada-2014-micheloosterhof | b1d7412afae6 | 2014 stages as captured in 2014 |
| cicada-solvers/documenting-cicada-2016-micheloosterhof | 187ae28d21a7 | 2016 image |
| cicada-solvers/845145127.com | a53793a7e70b | 2012 site pages |
| cicada-solvers/optimisticninja_cicada3301 | c895e6b3b43d | 2014 Twitter dump, LP cover/extra images |
| cicada-solvers/CicaData | 2e124342160c | 2012 images (all dups) |
| iBotPeaches/cicada_3301 | 876cca931ced | Onion captures, messages, infotomb pastes |
| rtkd/iddqd | f2267b0c2f1e | Reference originals (LP pages, 2012-2016 files) |

Scripts that built this: `tools/collect.py` (hash index and dedupe), `tools/verify.py` (PGP),
`tools/build.py` (archives and manifest).
