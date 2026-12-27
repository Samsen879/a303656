#!/bin/bash
# From here: bash code/bonus.sh 49 12 50
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 3150000
name=".work/bonus_$1_$2_$3"
if (($#>3)); then name="$name"_test; fi
g++ -DBOOST -DSLOPE -O3 -Wall -Wextra -std=c++17 code/firsteight.cpp -lgmpxx -lgmp -o "$name"
timeout 9900 "$name" "$@" >"$name.txt" 2>"$name.log"
tail -4 "$name.txt"
tail -2 "$name.log"
