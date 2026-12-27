#!/bin/bash
# From here: bash code/tangent.sh 0 48 12 50
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 2500000
v=$1
[[ "$v" = 0 || "$v" =~ ^1[4-9][0-9][0-9]$ || "$v" = 2000 ]]
shift
name=".work/tangent${v}_$1_$2_$3"
if (($#>3)); then name="$name"_test; fi
g++ -DTANGENT=$v -DSLOPE -O3 -Wall -Wextra -std=c++17 code/firsteight.cpp -lgmpxx -lgmp -o "$name"
timeout 9900 "$name" "$@" >"$name.txt" 2>"$name.log"
tail -4 "$name.txt"
tail -2 "$name.log"
