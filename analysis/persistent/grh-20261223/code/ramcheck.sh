#!/bin/bash
# From here: bash code/ramcheck.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -std=c++17 -O3 -Wall -Wextra -fopenmp -DBRIDGE_FRAMES -DSHORT_INTERVAL_TEST code/memory.cpp -lzstd -o .work/ramcheck
for i in 255 511 1023 2046
do
    timeout 200 .work/ramcheck "$i" "$((i+2))" 35 997 > .work/rc"$i".csv 2> .work/rc"$i".log
done
python3 -I -B -S code/ramcheck.py
