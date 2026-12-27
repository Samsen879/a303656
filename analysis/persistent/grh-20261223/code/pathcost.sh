#!/bin/bash
# Here: bash code/pathcost.sh 45 3 38
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 1300000
name=".work/pathcost_$1_$2_$3"
g++ -DPATHCOST -DSHAPED -O3 -Wall -Wextra -std=c++17 code/rounds.cpp -lgmpxx -lgmp -o "$name"
timeout 1200 "$name" "$1" "$2" "$3" >"$name.txt" 2>"$name.log"
cat "$name.log"
