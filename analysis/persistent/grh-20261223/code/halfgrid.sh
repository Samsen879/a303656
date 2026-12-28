#!/bin/bash
# Here: bash code/halfgrid.sh 45 3 38
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 2600000
name=".work/mid_$1_$2_$3"
if (($#>3)); then name="$name"_test; fi
g++ -DHALFGRID -DFIVEGATE -DOLDSHIFT -DSHIFTCRT -DCOUPLE -DCOMBINED -DBOOST -DTANGENT=0 -DSLOPE -O3 -Wall -Wextra -std=c++17 code/firsteight.cpp -lgmpxx -lgmp -o "$name"
timeout 9900 "$name" "$@" >"$name.txt" 2>"$name.log"
tail -4 "$name.txt"
tail -2 "$name.log"
