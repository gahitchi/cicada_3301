#!/bin/bash
# after chain.sh: finish the T121 chunks left by a crash (resumable); T122 stays held
cd /mnt/project-files/book-seeded-prng/scripts
while pgrep -f "[c]hain.sh" >/dev/null && ! pgrep -f "[c]hain2.sh" >/dev/null 2>&1; do sleep 60; done
while pgrep -f "bash [c]hain.sh" >/dev/null; do sleep 60; done
python3 t121.py run 4 >> ../results/t121/run.log 2>&1
