#!/bin/bash
# Here: bash code/bridgecenter.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 524288
name=.work/bridgecenter
g++ -O3 -std=c++17 -Wall -Wextra -DCALIBRATED -DBRIDGE_CENTER code/mainterm.cpp -lgmpxx -lgmp -o "$name"
timeout 120 "$name" 127 10 41 > "$name-small.csv"
timeout 6900 "$name" 262144 10 120 > "$name.csv"
