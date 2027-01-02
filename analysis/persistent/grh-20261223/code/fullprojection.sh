#!/bin/bash
# From here: bash code/fullprojection.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -Wall -Wextra code/fullprojection.cpp -o .work/fullprojection -lgmpxx -lgmp
ulimit -v 262144
timeout 1500 .work/fullprojection >.work/fullprojection.csv 2>.work/fullprojection.log
tail -4 .work/fullprojection.log
