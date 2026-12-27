#!/bin/bash
# Here: bash code/ladder.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
for m in REFERENCE LADDER FAST COMPARE
do
    opts=(-DBRIDGE_"$m")
    if [[ $m == FAST || $m == COMPARE ]];then opts+=(-DBRIDGE_OFFSET -DBRIDGE_LADDER);fi
    g++ -std=c++17 -O3 -Wall -Wextra "${opts[@]}" code/ladder.cpp -o ".work/ladder_$m"
    timeout 300 ".work/ladder_$m" >".work/ladder_$m.txt"
    cmp .work/ladder_REFERENCE.txt ".work/ladder_$m.txt"
done
cat .work/ladder_COMPARE.txt
