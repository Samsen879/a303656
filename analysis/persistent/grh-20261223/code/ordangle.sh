#!/bin/bash
# Here: bash code/ordangle.sh 8 (after python3 -I -B -S code/ordgroups.py 8 >.work/ordcap_8.in)
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 1500000
name=".work/weighted4_$1"
input=".work/ordcap_$1"
if (($#>1));then [[ $2 == test ]];name="$name"_test;input="$input"_test;fi
g++ -std=c++17 -O3 -Wall -Wextra -DORDCOUPLE=4 -DORDWEIGHT -DORDANGLE code/ordcap.cpp -lgmpxx -lgmp -o "$name"
timeout 9000 "$name" <"$input.in" >"$name.csv" 2>"$name.log"
tail -n2 "$name.log"
sha256sum "$name.csv"
