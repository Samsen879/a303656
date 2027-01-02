#!/bin/bash
# Here: bash code/oldshift.sh 4999
# First run bash code/past.sh if .work/pastlabels.csv is absent.
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 900000
name=".work/oldshift_$1"
g++ -O3 -Wall -Wextra -std=c++17 code/oldshift.cpp -o "$name"
timeout 1500 "$name" "$1" <.work/pastlabels.csv >"$name.csv" 2>"$name.log"
tail -1 "$name.log"
