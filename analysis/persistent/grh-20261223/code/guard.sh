#!/bin/bash
# Here: bash code/guard.sh 236 40 6 8 24 4 2
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 700000
dir=.work/guard
v=${VARIANT:-1}
if [[ $v == 2 ]];then dir=.work/auto;else [[ $v == 1 ]];fi
mkdir -p "$dir"
name="$dir/linegrid_$1_$2_$3_$4_$5_$6_$7"
opt=()
if [[ ${GRIDTEST:-0} == 1 ]];then name="${name}_diag";opt+=(-DGRID_FLOAT);fi
g++ "${opt[@]}" -std=c++17 -O3 -frounding-math -ffp-contract=off -Wall -Wextra code/linegrid.cpp -o "$name"
python3 -I -B -S code/linegrid.py "$@" "$v" >"$name.dat"
timeout 7200 "$name" <"$name.dat" >"$name.txt" 2>"$name.log"
tail -n2 "$name.log"
