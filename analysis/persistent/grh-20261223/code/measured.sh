#!/bin/bash
# Here: bash code/measured.sh 1227 200 2 0 6
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1048576
n=".work/measured_$1_$2_$3_$4_$5"
g++ -O3 -std=c++17 -Wall -Wextra code/measured.cpp -lgmpxx -lgmp -o "$n"
timeout 9400 "$n" "$@" >"$n.csv" 2>"$n.log"
tail -n2 "$n.log"
