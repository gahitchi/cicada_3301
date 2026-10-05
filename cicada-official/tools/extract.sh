#!/bin/bash
# Extract a cicada-official archive to a local folder and check every file's sha256
# against MANIFEST.csv. Usage: tools/extract.sh archives/2013.tar /tmp/cicada
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
arch=$1; dest=${2:-./cicada-official-extract}
mkdir -p "$dest"
tar xf "$here/$arch" -C "$dest"
python3 - "$here/MANIFEST.csv" "$arch" "$dest" <<'PY'
import csv, hashlib, os, sys
man, arch, dest = sys.argv[1:]
bad = n = 0
for r in csv.DictReader(open(man)):
    if r["archive"] != arch:
        continue
    n += 1
    h = hashlib.sha256(open(os.path.join(dest, r["member"]), "rb").read()).hexdigest()
    if h != r["sha256"]:
        bad += 1; print("MISMATCH", r["member"])
print(f"{n} files extracted to {dest}, {bad} mismatches")
PY
