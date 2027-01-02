#!/bin/bash
# Here: bash code/weightmark.sh 52 4 250 8
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1850000
name=".work/single_$1_$2_$3_$4"
if (($#>4)); then name="$name"_test; fi
g++ -O3 -Wall -Wextra -std=c++17 code/weightmark.cpp -lgmpxx -lgmp -o "$name"
timeout 7100 "$name" "$@" >"$name.txt" 2>"$name.log"
tail -4 "$name.txt"
tail -1 "$name.log"
