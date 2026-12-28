#!/bin/bash
# Here: bash code/ordweighted.sh 8 (uses .work/ordcap_8.in)
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 1500000
name=".work/weighted3_$1"
input=".work/ordcap_$1"
if (($#>1));then [[ $2 == test ]];name="$name"_test;input="$input"_test;fi
g++ -std=c++17 -O3 -Wall -Wextra -DORDCOUPLE=3 -DORDWEIGHT code/ordcap.cpp -lgmpxx -lgmp -o "$name"
timeout 9200 "$name" <"$input.in" >"$name.csv" 2>"$name.log"
tail -n2 "$name.log"
sha256sum "$name.csv"
