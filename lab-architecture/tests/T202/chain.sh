#!/bin/bash
# after T201 sweep: T201 null2, then T202 run
L=/mnt/project-files/lab-architecture/tests/T201/results/run.log
while pgrep -f "test.py run 4" >/dev/null; do sleep 30; done
cd /mnt/project-files/lab-architecture/tests/T201 && python3 test.py null2 4 > results/null2.log 2>&1
cd /mnt/project-files/lab-architecture/tests/T202 && python3 test.py run 4 > jobs/run.log 2>&1
