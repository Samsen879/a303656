#!/bin/bash
# Here: bash code/polar.sh 2812 1000 2 0 5 3 4096
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1048576
n=".work/polar_$1_$2_$3_$4_$5_$6_$7"
g++ -O3 -std=c++17 -Wall -Wextra code/polar.cpp -lgmpxx -lgmp -o "$n"
timeout 9800 "$n" "$@" >"$n.csv" 2>"$n.log"
tail -n2 "$n.log"
