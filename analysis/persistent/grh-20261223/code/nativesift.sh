#!/bin/bash
# Here: bash code/nativesift.sh 15015 8
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 5050000
name=".work/nativesift_${1}_${2}"
g++ -std=c++17 -O3 -Wall -Wextra code/nativesift.cpp -lgmpxx -lgmp -o "$name"
timeout 9100 "$name" "$1" "$2" >"$name.csv" 2>"$name.log" || { tail -n3 "$name.log";exit 1; }
tail -n2 "$name.log"
sha256sum "$name.csv"
