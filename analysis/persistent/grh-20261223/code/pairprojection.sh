#!/bin/bash
# From here: bash code/pairprojection.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -Wall -Wextra code/pairprojection.cpp -o .work/pairprojection -lgmpxx -lgmp
ulimit -v 262144
timeout 1500 .work/pairprojection >.work/pairprojection.csv 2>.work/pairprojection.log
tail -8 .work/pairprojection.log
