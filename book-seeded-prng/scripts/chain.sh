#!/bin/bash
# resumable queue: T121 remainder (order-free engine) -> T121 iocfix of earlier chunks -> T120 surrogate nulls -> T122
cd /mnt/project-files/book-seeded-prng/scripts
python3 t121.py run 4 >> ../results/t121/run.log 2>&1
python3 t121.py iocfix >> ../results/t121/iocfix.log 2>&1
for k in $(seq 0 99); do [ -f ../results/null_$(printf %03d $k).json ] || python3 run.py null $k >> ../results/nulls.log 2>&1; done
python3 t122.py run 4 >> ../results/t122/run.log 2>&1
