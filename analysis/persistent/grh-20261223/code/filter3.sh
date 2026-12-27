#!/bin/bash
# From here: bash code/filter3.sh 38 15 50
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 2500000
name=".work/filter3_$1_$2_$3"
if (($#>3)); then name="$name"_test; fi
g++ -O3 -Wall -Wextra -std=c++17 -DMANY -DFILTER3 -DTANGENT=0 -DSLOPE -DBETAMAX=855 code/firsteight.cpp -lgmpxx -lgmp -o "$name"
timeout 9900 "$name" "$@" >"$name.txt" 2>"$name.log"
tail -8 "$name.txt"
tail -2 "$name.log"
