#!/bin/bash
# From here: bash code/complete.sh 300001 524288 3 13
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 2097152
n=complete_$1_$2_$3_$4
g++ -std=c++17 -Wall -Wextra -O3 code/complete.cpp -lgmpxx -lgmp -o ".work/$n"
timeout 9800 ".work/$n" "$@" >".work/$n.csv" 2>".work/$n.log"
tail -2 ".work/$n.log"
