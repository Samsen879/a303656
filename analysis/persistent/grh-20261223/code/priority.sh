#!/bin/bash
# Here: bash code/priority.sh 52 10 475 4
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 2500000
name=".work/priority_$1_$2_$3_$4"
if (($#>4)); then name="$name"_test; fi
[[ "$3" =~ ^[1-9][0-9]{0,2}$ || "$3" = 1000 ]]
g++ -O3 -Wall -Wextra -std=c++17 -DPAIRWEIGHT -DSHARE_CROSS -DBETAMAX="$3" code/twomarks.cpp -lgmpxx -lgmp -o "$name"
timeout 9900 "$name" "$1" "$2" "$4" "${@:5}" >"$name.txt" 2>"$name.log"
tail -7 "$name.txt"
tail -2 "$name.log"
