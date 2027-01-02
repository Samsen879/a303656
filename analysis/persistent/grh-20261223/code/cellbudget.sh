#!/bin/bash
# Here: bash code/cellbudget.sh 16 16
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 512000
name=".work/cellbudget_$1_$2"
opt=()
if [[ ${3-upper} == lower ]];then name+="_lower";opt=(-DCELL_LOWER);fi
g++ -std=c++17 -O3 -Wall -Wextra "${opt[@]}" code/cellbudget.cpp -lgmpxx -lgmp -o "$name"
timeout 4000 "$name" "$1" "$2" >"$name.txt" 2>"$name.log"
tail -n1 "$name.log"
