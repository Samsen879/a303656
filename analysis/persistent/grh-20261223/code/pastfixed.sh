#!/bin/bash
# Here: bash code/pastfixed.sh 32768
# Before running this use bash code/past.sh for .work/pastlabels.csv
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 900000
name=".work/pastfixed_$1"
g++ -std=c++17 -O3 -Wall -Wextra code/pastfixed.cpp -o "$name"
timeout 5400 "$name" "$1" <.work/pastlabels.csv >"$name.csv" 2>"$name.log"
tail -1 "$name.csv"
tail -1 "$name.log"
