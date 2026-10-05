# Brief for back-fill workers

You are filling the LP2 lab's test registry: one JSON record per past test. Project: decrypting the unsolved pages of Liber Primus (LP2). All shared files are under /mnt/project-files/ (it may be a symlink, so use a trailing slash with find).

Read first:
- /mnt/project-files/lab-architecture/registry/SCHEMA.md (record format, rules)
- /mnt/project-files/lab-architecture/registry/factors.json (the only allowed coverage values)
- /mnt/project-files/research-map/RESEARCH_MAP_closed_lanes_2026-09-28.md (lane tables A-J, §3 Dukotah, §4 residues R1-R27, §6 blind spots G1-G9, §8 change log). Long; read the parts you need.
- Project memory topic files in /tmp/claude/memory/team/silo/*.md (read-only, do NOT edit them) and MEMORY.md there.

Your id list and where each id is mentioned is in your _sources_<worker>.txt file in the same folder (path (mention count)). Paths starting with /tmp/claude-0/... point to the user's prior research checkpoints (unzipped), which hold T1-T23 of the user's own earlier work; T numbers there can collide with this project's numbers (e.g. the community "T33" vs "Mathematical analysis" T33): when two different tests share a number, write two records with suffixed ids ("T33-math", "T33-community") and say so in notes.

For each id: read the PREREG/REPORT and memory notes that describe it (start with the files with the most mentions; prefer a REPORT over passing mentions), then write /mnt/project-files/lab-architecture/registry/records/<id>.json. Do not invent ranges or power: if the source does not say, use null and "confidence": "low". Power = planted controls recovered / planted, at the stated range. Keep each record short (pointers, not copies). Some numbers in your list may be false matches (e.g. a table row, not a test); skip those and list them in your final message.

Rules for the shared folder: write ONLY inside /mnt/project-files/lab-architecture/registry/records/. Never edit, move or delete anything else. Other sessions write the shared folder at the same time; your record files are new files, so just write them. Don't install packages. Don't call any mcp__hearthbot__ tools. Don't run heavy compute; this is a reading job.

Finish with a short message: ids written, ids skipped (and why), and any record whose power or range you could not find.
