#!/bin/bash
# Here: bash code/subsetwalk.sh 236 7 30 1 0
set -euo pipefail
export TMPDIR="$PWD/.work" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
ulimit -v 1400000
g++ -std=c++17 -O3 -Wall -Wextra -fPIC -shared code/subsetwalk.cpp -o .work/subsetwalk.so
timeout 3600 python3 -I -B -u code/subsetwalk.py "$@"
