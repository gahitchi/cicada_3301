#!/usr/bin/env python3
"""Build cicada-official/: byte-exact tar archives, browse copies, manifest."""
import csv, hashlib, io, json, os, re, shutil, tarfile
from collections import Counter, defaultdict

S = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(S, "out")
cand = json.load(open(os.path.join(S, "candidates.json")))

ONION_YEAR = {"sq6wmgv2zcsrix6t": "2012", "845145127.com": "2012", "emiwp4muu2ktwknf": "2013",
              "xsxnaksict6egxkq": "2013"}
for o in ["auqgnxjtvdbll3pv", "cu343l33nqaekrnw", "fv7lyucmeozzd5j4", "avowyfgl5lkzfj3n",
          "q4utgdi2n4m4uim5", "ut3qtzbrvs7dtvzp", "ky2khlqdf7qdznac"]:
    ONION_YEAR[o] = "2014"
REPO_YEAR = {"cicada-solvers/a2e7j6ic78h0j-archive": "2012", "cicada-solvers/845145127.com": "2012",
             "cicada-solvers/document-cicada-2014-micheloosterhof": "2014",
             "cicada-solvers/documenting-cicada-2016-micheloosterhof": "2016"}
EXCLUDE = re.compile(r"(_files/|EB1911|onion3-cmp\.txt|eternal-golden-braid\.txt|self-reliance\.txt|"
                     r"interval-irc-logs|robots\.txt|/submit$|index_utm_source)")
SHORT = {"cicada-solvers/neuroretransmit-cicada": "neuroretransmit",
         "scream314/cicada3301": "scream314",
         "cicada-solvers/The-Complete-Cicada3301-Archive": "complete-archive",
         "cicada-solvers/document-cicada-2014-micheloosterhof": "micheloosterhof-2014",
         "cicada-solvers/documenting-cicada-2016-micheloosterhof": "micheloosterhof-2016",
         "cicada-solvers/a2e7j6ic78h0j-archive": "subreddit-crawl",
         "cicada-solvers/845145127.com": "845145127-site",
         "cicada-solvers/optimisticninja_cicada3301": "optimisticninja",
         "cicada-solvers/CicaData": "cicadata", "iBotPeaches/cicada_3301": "ibotpeaches",
         "rtkd/iddqd": "iddqd"}


def jpeg_scan_hash(p):
    b = open(p, "rb").read()
    if b[:2] != b"\xff\xd8":
        return None
    i, keep = 2, []
    while i + 4 <= len(b) and b[i] == 0xFF:
        m = b[i + 1]; n = int.from_bytes(b[i + 2:i + 4], "big")
        if m in (0xDB, 0xC4, 0xC0, 0xC2, 0xDA):
            keep.append(b[i:i + 2 + n])
        if m == 0xDA:
            keep.append(b[i + 2 + n:]); break
        i += 2 + n
    return hashlib.sha256(b"".join(keep)).hexdigest()


def year(r):
    if r["year"]:
        return r["year"]
    for k, v in ONION_YEAR.items():
        if k in r["src_path"]:
            return v
    if "infotomb" in r["src_path"]:
        return "2014"
    if "imgur.com" in r["src_path"]:
        return "2012"
    return REPO_YEAR.get(r["src_repo"], "")


def stage(r):
    for seg in r["src_path"].split("/"):
        if re.match(r"^\d{3}-|^stage\d+$|\.onion$|^\d\d$", seg) or seg in ONION_YEAR:
            return seg
    return ""


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "archives"))
    # scan-hash index of reference LP images (iddqd originals)
    ref = {}
    for r in cand:
        if r["src_repo"] == "rtkd/iddqd" and r["src_path"].lower().endswith(".jpg"):
            ref.setdefault(jpeg_scan_hash(r["abs"]), r["src_path"])
    groups = defaultdict(list)
    rows = []
    for r in cand:
        r["year"] = year(r); r["stage"] = stage(r)
        r["archive"] = r["member"] = r["note"] = ""
        head = open(r["abs"], "rb").read(40)
        if head.startswith(b"version https://git-lfs"):
            r["status"] = "lfs-stub"; r["note"] = "Git LFS pointer only; real file not reachable here"
        elif r["status"] in ("new", "held-altered") and EXCLUDE.search(r["src_path"]):
            r["status"] = "excluded"; r["note"] = "not Cicada material (web-save asset, book text or community log)"
        elif r["status"] == "new" and r["src_repo"] != "rtkd/iddqd" and r["src_path"].lower().endswith((".jpg", ".jpeg")):
            sh = jpeg_scan_hash(r["abs"])
            if sh in ref:
                r["status"] = "header-variant"; r["note"] = f"same JPEG scan data as iddqd/{ref[sh]}; only header segments differ"
        if r["status"] in ("new", "held-altered"):
            y = r["year"] or "accounts"
            arch = {"2015": "2015-2017", "2016": "2015-2017", "2017": "2015-2017"}.get(y, y)
            if r["src_repo"] == "cicada-solvers/a2e7j6ic78h0j-archive":
                arch = "2012-subreddit-crawl"
            r["archive"] = f"archives/{arch}.tar"
            r["member"] = f"{SHORT[r['src_repo']]}/{r['src_path']}"
            groups[r["archive"]].append(r)
        rows.append(r)
    for arch, rs in groups.items():
        with tarfile.open(os.path.join(OUT, arch), "w", format=tarfile.PAX_FORMAT) as t:
            for r in sorted(rs, key=lambda x: x["member"]):
                ti = t.gettarinfo(r["abs"], arcname=r["member"])
                ti.uid = ti.gid = 0; ti.uname = ti.gname = ""; ti.mode = 0o644
                with open(r["abs"], "rb") as f:
                    t.addfile(ti, f)
    cols = ["year", "stage", "status", "kind", "pgp", "sig_time", "bytes", "sha256", "src_repo", "commit",
            "src_path", "archive", "member", "project_path", "dup_of", "note"]
    with open(os.path.join(OUT, "MANIFEST.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore")
        w.writeheader()
        for r in sorted(rows, key=lambda x: (x["year"] or "9999", x["src_repo"], x["src_path"])):
            w.writerow({c: r.get(c, "") for c in cols})
    print(Counter(r["status"] for r in rows))
    for arch, rs in sorted(groups.items()):
        print(arch, len(rs), sum(x["bytes"] for x in rs))
    json.dump(rows, open(os.path.join(S, "rows.json"), "w"))


if __name__ == "__main__":
    main()
