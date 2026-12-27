#!/bin/bash
# Here: bash code/topfactor.sh 105 3  (test with bash code/topfactor.sh 15 7 test)
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 1400000
name=".work/topfactor_$1_$2"
if (($#>2));then [[ $3 == test ]];name="$name"_test;fi
[[ $1 == 15 || $1 == 105 || $1 == 1155 ]]
[[ $2 =~ ^[0-9]+$ ]]
g++ -std=c++17 -O3 -Wall -Wextra -DTOPFACTOR="$2" -DTRACK_EXTRA=1 -DJGRID_END=52 code/topcrt.cpp -lgmpxx -lgmp -o "$name"
python3 -I -B -S -c "import sys;sys.path.insert(0,'code');from cost39 import cuts;print(*cuts[:31])" >"$name.cuts"
timeout 9600 "$name" "$1" "${@:3}" <"$name.cuts" >"$name.csv" 2>"$name.log"
tail -2 "$name.log"
sha256sum "$name.csv"
