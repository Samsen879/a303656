#!/bin/bash
# Here: bash code/linegrid.sh 288 40 6 4 13 3 2
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 650000
name=".work/linegrid_$1_$2_$3_$4_$5_$6_$7"
opt=()
if [[ ${GRIDTEST:-0} == 1 ]];then name="${name}_diag";opt+=(-DGRID_FLOAT);fi
g++ "${opt[@]}" -std=c++17 -O3 -frounding-math -ffp-contract=off -Wall -Wextra code/linegrid.cpp -o "$name"
python3 -I -B -S code/linegrid.py "$@" >"$name.dat"
timeout 7800 "$name" <"$name.dat" >"$name.txt" 2>"$name.log"
tail -n2 "$name.log"
