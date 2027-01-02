#!/bin/bash
# Here: bash code/qjoin.sh 4608 11
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 650000
g++ -std=c++17 -O3 -Wall -Wextra code/qmatrix.cpp -o .work/qmatrix
timeout 1800 python3 -I -B -S code/qjoin.py "$@"
