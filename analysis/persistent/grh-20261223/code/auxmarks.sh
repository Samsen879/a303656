#!/bin/bash
# From here: bash code/auxmarks.sh 51 4 6 4
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 2500000
name=".work/aux_$1_$2_$3_$4"
if (($#>4)); then name="$name"_test; fi
case "$3" in
6) level=530;;
7) level=550;;
*) exit 2;;
esac
g++ -O3 -Wall -Wextra -std=c++17 -DPAIRWEIGHT -DSHARE_CROSS -DSIGN10="$3" -DBETAMAX="$level" code/twomarks.cpp -lgmpxx -lgmp -o "$name"
timeout 9900 "$name" "$1" "$2" "$4" "${@:5}" >"$name.txt" 2>"$name.log"
tail -7 "$name.txt"
tail -2 "$name.log"
