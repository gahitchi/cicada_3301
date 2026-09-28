#!/usr/bin/env python3
"""Diff the rune content of a file against the project's canonical LP2 stream (PAGES.json).
usage: rdiff.py FILE [FILE...]
Prints: n_runes, n in LP2 matched blocks, edit ops summary with LP2 page/offset."""
import json, sys, difflib, bisect
P = json.load(open('/mnt/project-files/external/community/transcriptions/PAGES.json'))
pages = sorted(P['pages'], key=lambda x: int(x['page_index']))
canon = ''.join(p['runes'] for p in pages)
starts = []
o = 0
for p in pages:
    starts.append(o); o += len(p['runes'])
lp1 = ''.join(p['runes'] for p in P['lp1_solved_pages'])
ALIAS = {'ᛂ': 'ᛄ', 'ᛣ': 'ᛞ', 'ᚡ': 'ᚠ', 'ᛇ': 'ᛇ'}
RUNES = set(canon + lp1)

def pg(i):
    k = bisect.bisect_right(starts, i) - 1
    return f"p{pages[k]['page_index']}+{i-starts[k]}"

def extract(path):
    t = open(path, encoding='utf-8', errors='replace').read()
    return ''.join(ALIAS.get(c, c) for c in t if 0x16A0 <= ord(c) <= 0x16FF)

for f in sys.argv[1:]:
    c = extract(f)
    if len(c) < 30:
        print(f"{f}: {len(c)} runes (skip)"); continue
    odd = set(c) - RUNES
    sm = difflib.SequenceMatcher(None, canon, c, autojunk=False)
    matched = sum(b.size for b in sm.get_matching_blocks())
    ops = [o for o in sm.get_opcodes() if o[0] != 'equal']
    # ignore giant leading/trailing deletes (candidate covers subset)
    inner = [o for o in ops if not (o[0] == 'delete' and (o[1] == 0 or o[2] == len(canon)))]
    print(f"== {f}: runes={len(c)} matched_to_LP2={matched} odd_chars={''.join(sorted(odd))} edit_blocks={len(inner)}")
    if matched < 0.5 * len(c):
        sm1 = difflib.SequenceMatcher(None, lp1, c, autojunk=False)
        m1 = sum(b.size for b in sm1.get_matching_blocks())
        print(f"   matched_to_LP1_solved={m1} (of lp1 {len(lp1)})")
        continue
    for tag, i1, i2, j1, j2 in inner[:60]:
        print(f"   {tag:8s} canon[{i1}:{i2}] {pg(i1)} '{canon[i1:i2][:40]}' -> '{c[j1:j2][:40]}'")
    if len(inner) > 60:
        print(f"   ... {len(inner)-60} more")
