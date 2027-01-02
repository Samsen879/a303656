#!/bin/bash
# Here: bash code/joint.sh 31
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
name=".work/joint$1"
ulimit -v 500000
g++ -O3 -Wall -Wextra -std=c++17 -DJOINT_RES code/zetar.cpp -o "$name"
time timeout 4500 "$name" "$1" > "$name.csv"
head -n3 "$name.csv"
