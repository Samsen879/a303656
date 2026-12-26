#!/bin/bash
# Here: bash code/dampband.sh 26
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 524288
name=".work/dampband_$1"
g++ -O3 -std=c++17 -Wall -Wextra code/dampband.cpp -o "$name"
timeout 1200 "$name" "$@" > "$name.csv"
