#!/bin/bash
# Here: bash code/halfcorners.sh 52 11 475
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 2500000
name=".work/half_$1_$2_$3"
if (($#>3)); then name="$name"_test; fi
[[ "$3" =~ ^[1-9][0-9]{0,2}$ ]]
g++ -O3 -Wall -Wextra -std=c++17 -DBETAMAX="$3" code/twomarks.cpp -lgmpxx -lgmp -o "$name"
timeout 9900 "$name" "$1" "$2" 101 "${@:4}" >"$name.txt" 2>"$name.log"
tail -4 "$name.txt"
tail -1 "$name.log"
