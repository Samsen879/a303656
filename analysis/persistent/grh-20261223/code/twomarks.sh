#!/bin/bash
# Here: bash code/twomarks.sh 56 4 401
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 2500000
name=".work/marks_$1_$2_$3"
if (($#>3)); then name="$name"_test; fi
g++ -O3 -Wall -Wextra -std=c++17 code/twomarks.cpp -lgmpxx -lgmp -o "$name"
timeout 9900 "$name" "$@" >"$name.txt" 2>"$name.log"
tail -4 "$name.txt"
tail -1 "$name.log"
