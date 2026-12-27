#!/bin/bash
# Here: bash code/iid.sh 52 4 400
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 2700000
name=".work/iid_$1_$2_$3"
if (($#>3)); then name="$name"_test; fi
g++ -O3 -Wall -Wextra -std=c++17 -DIID code/twomarks.cpp -lgmpxx -lgmp -o "$name"
timeout 9750 "$name" "$@" >"$name.txt" 2>"$name.log"
tail -4 "$name.txt"
tail -2 "$name.log"
