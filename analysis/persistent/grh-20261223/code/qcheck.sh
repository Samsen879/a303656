#!/bin/bash
# Here: bash code/qcheck.sh
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 420000
bash code/qbench.sh 4 5 3001 3200 sample >&2
bash code/qbench.sh 4 6 3001 3200 sample >&2
g++ -O3 -std=c++17 -DBRIDGE_FRAMES -Wall -Wextra code/qcheck.cpp -lzstd -o .work/qcheck
.work/qcheck 5 < .work/qbench_4_5_3001_3200.txt
.work/qcheck 6 < .work/qbench_4_6_3001_3200.txt
