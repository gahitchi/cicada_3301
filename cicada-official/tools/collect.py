#!/usr/bin/env python3
"""Collect official Cicada 3301 files from cloned archive repos.

Dedupes against every file already in /mnt/project-files (by sha256) and
across sources. Writes candidates.json; copying is a separate step.
"""
import hashlib, json, os, re, subprocess, sys

S = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(S, "repos")

# (repo dir, include prefixes relative to repo root, github slug)
SOURCES = [
    ("cicada-solvers_neuroretransmit-cicada",
     ["2012", "2013", "2014", "2015", "2016", "2017", "cicada-accounts-identities"],
     "cicada-solvers/neuroretransmit-cicada"),
    ("scream314_cicada3301", ["assets"], "scream314/cicada3301"),
    ("cicada-solvers_document-cicada-2014-micheloosterhof", [""],
     "cicada-solvers/document-cicada-2014-micheloosterhof"),
    ("cicada-solvers_documenting-cicada-2016-micheloosterhof", [""],
     "cicada-solvers/documenting-cicada-2016-micheloosterhof"),
    ("cicada-solvers_a2e7j6ic78h0j-archive", [""], "cicada-solvers/a2e7j6ic78h0j-archive"),
    ("cicada-solvers_845145127.com", ["coordinates", "whitespace_message", "countdown"],
     "cicada-solvers/845145127.com"),
    ("cicada-solvers_optimisticninja_cicada3301", ["2014"],
     "cicada-solvers/optimisticninja_cicada3301"),
    ("cicada-solvers_CicaData", ["assets"], "cicada-solvers/CicaData"),
    ("cicada-solvers_The-Complete-Cicada3301-Archive",
     ["assets", "2012/MIDI puzzle/song.mid", "2012/websites", "2012/additional media/images",
      "2012/additional docs/signed messages", "2013/additional docs/signed messages",
      "2013/additional docs/telnet", "2013/additional files/Cicada OS",
      "2013/additional files/The twitter", "2013/additional images/Posters",
      "2013/additional images/the end questions", "2014/Websites",
      "2014/Liber Primus/A drop box of all unmodified files"],
     "cicada-solvers/The-Complete-Cicada3301-Archive"),
    ("../ibp", ["onions", "messages", "keys", "other/infotomb"], "iBotPeaches/cicada_3301"),
    ("../iddqd", ["liber-primus__images--full", "2012", "2013", "2014", "2016"], "rtkd/iddqd"),
]

SKIP_EXT = {".py", ".sh", ".pl", ".pm", ".c", ".md", ".docx", ".doc", ".pdf", ".csv",
            ".webp", ".private", ".factors", ".kbx", ".kbx~", ".gpg~", ".svg", ".ppm",
            ".rle", ".cfg", ".cat", ".bin_", ".lock", ".yml", ".yaml", ".php"}
SKIP_NAMES = {".gitignore", ".gitkeep", "requirements.txt", "LICENSE", "trustdb.gpg",
              "pubring.kbx", "README", "readme.txt", "sources.txt", "todo.txt"}
SKIP_PATH = re.compile(r"(recreat|rootfs-modified|example-keyring|temp_gpg|/tools?/|"
                       r"screencap|actualos|splash\.png|dictionar|crib|reenactment|"
                       r"Maya\.svg|mayan-numerals|easystereogram|book-of-the-law|"
                       r"agrippa\.txt|31447\.txt|marriage-of-heaven|output\.flac|"
                       r"the-marriage)", re.I)
DERIVED = re.compile(r"(outguess|\.rev$|\^|decoded|decrypted|unwrap|/out/|plaintext|"
                     r"only_|b64\.txt|twitter\.bin|clue\.txt\.bin|\.gz$|full\.txt|"
                     r"shares\.txt|all\.txt|data\.txt|appended|extracted|\.txt$)", re.I)


def year_of(path):
    m = re.search(r"(?<!\d)(201[2-7])(?!\d)", path)
    return m.group(1) if m else ""


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def strip_c2pa(b):
    """Remove APP11 segments the project file store injects into JPEGs."""
    if b[:2] != b"\xff\xd8":
        return None
    out, i = [b[:2]], 2
    while i + 4 <= len(b) and b[i] == 0xFF:
        m = b[i + 1]
        if m == 0xDA:
            break
        n = int.from_bytes(b[i + 2:i + 4], "big")
        seg = b[i:i + 2 + n]
        if not (m == 0xEB and b"c2pa" in seg):
            out.append(seg)
        i += 2 + n
    out.append(b[i:])
    return b"".join(out)


def main():
    held, altered = {}, {}
    for line in open(os.path.join(S, "project_hashes.txt")):
        h, p = line.rstrip("\n").split("  ", 1)
        p = p[2:] if p.startswith("./") else p
        held.setdefault(h, p)
        if p.lower().endswith((".jpg", ".jpeg")):
            s = strip_c2pa(open("/mnt/project-files/" + p, "rb").read())
            if s:
                altered.setdefault(hashlib.sha256(s).hexdigest(), p)
    out, seen = [], {}
    for repo, prefixes, slug in SOURCES:
        root = os.path.normpath(os.path.join(R, repo))
        commit = subprocess.run(["git", "-C", root, "rev-parse", "HEAD"],
                                capture_output=True, text=True).stdout.strip()
        for pre in prefixes:
            base = os.path.join(root, pre)
            files = [base] if os.path.isfile(base) else [
                os.path.join(d, f) for d, _, fs in os.walk(base) if "/.git" not in d for f in fs]
            for p in sorted(files):
                rel = os.path.relpath(p, root)
                name = os.path.basename(p)
                ext = os.path.splitext(name)[1].lower()
                if name in SKIP_NAMES or ext in SKIP_EXT or SKIP_PATH.search(rel):
                    continue
                if ext == ".json" and not re.search(r"tweets|posts", rel):
                    continue
                if os.path.getsize(p) == 0:
                    continue
                h = sha(p)
                rec = {"src_repo": slug, "commit": commit[:12], "src_path": rel,
                       "bytes": os.path.getsize(p), "sha256": h, "year": year_of(rel),
                       "kind": "derived" if DERIVED.search(rel) else "primary",
                       "abs": p}
                if h in held:
                    rec["status"] = "held"; rec["project_path"] = held[h]
                elif h in altered and h not in seen:
                    rec["status"] = "held-altered"; rec["project_path"] = altered[h]
                    seen[h] = f"{slug}:{rel}"
                elif h in seen:
                    rec["status"] = "dup"; rec["dup_of"] = seen[h]
                else:
                    rec["status"] = "new"; seen[h] = f"{slug}:{rel}"
                out.append(rec)
    json.dump(out, open(os.path.join(S, "candidates.json"), "w"), indent=1)
    from collections import Counter
    print(Counter((r["src_repo"], r["status"]) for r in out))
    print("new bytes", sum(r["bytes"] for r in out if r["status"] == "new"))


if __name__ == "__main__":
    main()
