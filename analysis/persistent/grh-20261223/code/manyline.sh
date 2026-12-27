#!/bin/bash
# From here: bash code/manyline.sh 46 12 50
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 2500000
name=".work/manyline_$1_$2_$3"
if (($#>3)); then name="$name"_test; fi
g++ -O3 -Wall -Wextra -std=c++17 -DMANY -DTANGENT=0 -DSLOPE -DBETAMAX=855 code/firsteight.cpp -lgmpxx -lgmp -o "$name"
timeout 9900 "$name" "$@" >"$name.txt" 2>"$name.log"
tail -7 "$name.txt"
tail -2 "$name.log"
