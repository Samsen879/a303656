#!/bin/bash
# Replay here: bash code/zetar.sh 30
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
name=".work/zetar$1"
ulimit -v 500000
g++ -O3 -Wall -Wextra -std=c++17 code/zetar.cpp -o "$name"
time timeout 4500 "$name" "$1" > "$name.csv"
head -n3 "$name.csv"
