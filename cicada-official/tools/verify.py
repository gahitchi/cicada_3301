#!/usr/bin/env python3
"""Verify every PGP block in the candidate files against Cicada's key 7A35090F."""
import binascii, json, os, re, subprocess, datetime

S = os.path.dirname(os.path.abspath(__file__))
ENV = dict(os.environ, GNUPGHOME=os.path.join(S, "gnupg"))
BLOCK = re.compile(rb"-----BEGIN PGP (SIGNED MESSAGE|MESSAGE)-----.*?-----END PGP (SIGNATURE|MESSAGE)-----", re.S)


def gpg(data, mode):
    args = ["gpg", "--batch", "--status-fd", "1", "--no-tty"]
    args += ["--verify"] if mode == "SIGNED MESSAGE" else ["--decrypt", "--output", "/dev/null"]
    p = subprocess.run(args + ["-"], input=data, capture_output=True, env=ENV)
    st = p.stdout.decode(errors="replace")
    if "VALIDSIG" in st or "GOODSIG" in st:
        m = re.search(r"VALIDSIG \S+ \S+ (\d+)", st)
        ts = datetime.datetime.utcfromtimestamp(int(m.group(1))).isoformat() + "Z" if m else ""
        return "good", ts
    if "BADSIG" in st:
        return "BAD", ""
    if "NO_PUBKEY" in st or "ERRSIG" in st:
        return "other-key", ""
    if "DECRYPTION_FAILED" in st or "NO_SECKEY" in st:
        return "encrypted-unverifiable", ""
    if "PLAINTEXT" in st:
        return "unsigned-armor", ""
    return "unparsed", ""


def blobs(path):
    raw = open(path, "rb").read()
    yield raw
    if path.endswith(".hex"):
        try:
            yield binascii.unhexlify(re.sub(rb"\s", b"", raw))
        except Exception:
            pass


def main():
    cand = json.load(open(os.path.join(S, "candidates.json")))
    res, done = {}, {}
    for r in cand:
        h = r["sha256"]
        if h in done:
            res[r["abs"]] = done[h]; continue
        if r["bytes"] > 40_000_000:
            continue
        found = []
        for b in blobs(r["abs"]):
            for m in BLOCK.finditer(b):
                found.append(gpg(m.group(0), m.group(1).decode()))
            if not found and b.startswith((b"\x89PGP", b"\xa3", b"\xa8", b"\x90", b"\x8c", b"\x84", b"\x85")):
                found.append(gpg(b, "MESSAGE"))
        if b"-----BEGIN PGP SIGNATURE-----" in open(r["abs"], "rb").read() and not found:
            found.append(("detached-sig", ""))
        if found:
            st = sorted({f[0] for f in found})
            ts = sorted({f[1] for f in found if f[1]})
            out = {"pgp": "+".join(st), "sig_time": ";".join(ts), "blocks": len(found)}
            res[r["abs"]] = done[h] = out
    for r in cand:
        r.update(res.get(r["abs"], {"pgp": "", "sig_time": "", "blocks": 0}))
    json.dump(cand, open(os.path.join(S, "candidates.json"), "w"), indent=1)
    from collections import Counter
    print(Counter((r["status"], r["pgp"]) for r in cand if r["pgp"]))


if __name__ == "__main__":
    main()
