#!/bin/bash
# Here: bash code/ordcap.sh 8 (or bash code/ordcap.sh 4 test)
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 1400000
name=".work/ordcap_$1"
if (($#>1));then [[ $2 == test ]];name="$name"_test;fi
g++ -std=c++17 -Wall -Wextra -O3 code/ordcap.cpp -lgmpxx -lgmp -o "$name"
python3 -I -B -S code/ordgroups.py "$@" >"$name.in"
timeout 9200 "$name" <"$name.in" >"$name.csv" 2>"$name.log"
tail -n2 "$name.log"
sha256sum "$name.csv"
