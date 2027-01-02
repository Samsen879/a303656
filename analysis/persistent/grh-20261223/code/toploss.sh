#!/bin/bash
# Here: bash code/toploss.sh 15015 16
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 1600000
name=".work/toploss_$1_$2"
if (($#>2));then name="$name"_test;fi
g++ -std=c++17 -O3 -Wall -Wextra code/toploss.cpp -lgmpxx -lgmp -o "$name"
if (($#>2));then
    timeout 600 "$name" "$@" >"$name.csv" 2>"$name.log"
else
    [[ "$2" == 16 ]]
    timeout 5400 "$name" "$@" <code/receipts/splitnorm_ranges.txt >"$name.csv" 2>"$name.log"
fi
tail -2 "$name.log"
sha256sum "$name.csv"
