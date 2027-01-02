#!/bin/bash
# Here: bash code/ordcouple.sh 8 3 (uses the input file of bash code/ordcap.sh 8)
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 1400000
[[ $2 == 1 || $2 == 2 || $2 == 3 ]]
name=".work/couple$2_$1"
input=".work/ordcap_$1"
if (($#>2));then [[ $3 == test ]];name="$name"_test;input="$input"_test;fi
g++ -std=c++17 -O3 -Wall -Wextra -DORDCOUPLE="$2" code/ordcap.cpp -lgmpxx -lgmp -o "$name"
timeout 9200 "$name" <"$input.in" >"$name.csv" 2>"$name.log"
tail -n2 "$name.log"
sha256sum "$name.csv"
