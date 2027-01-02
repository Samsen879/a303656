#!/bin/bash
# Here: bash code/firstmean.sh 255255 12 30000000 16
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 4700000
name=".work/firstmean_$1_$2_$3_$4"
if (($#>4));then name="$name"_test; fi
g++ -std=c++17 -Wall -Wextra -O3 code/firstmean.cpp -lgmpxx -lgmp -o "$name"
timeout 9900 "$name" "$@" >"$name.csv" 2>"$name.log"
tail -n2 "$name.log"
tail -n1 "$name.csv"
