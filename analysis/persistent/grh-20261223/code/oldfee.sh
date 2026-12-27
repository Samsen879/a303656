#!/bin/bash
# Here: bash code/oldfee.sh 45 3 38
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 2600000
name=".work/combined_old_$1_$2_$3"
if (($#>3)); then name="$name"_test; fi
g++ -DOLDSHIFT -DSHIFTCRT -DCOUPLE -DCOMBINED -DBOOST -DTANGENT=0 -DSLOPE -O3 -Wall -Wextra -std=c++17 code/firsteight.cpp -lgmpxx -lgmp -o "$name"
timeout 9900 "$name" "$@" >"$name.txt" 2>"$name.log"
tail -4 "$name.txt"
tail -2 "$name.log"
