#!/bin/bash
# Here: bash code/corridor.sh 24 31 3 7 10 39
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 786432
name="corridor_$1_$2_$3_$4_$5_$6"
g++ -O3 -std=c++17 -Wall -Wextra code/corridor.cpp -lgmpxx -lgmp -o ".work/$name"
timeout 9200 ".work/$name" "$@" >".work/$name.csv" 2>".work/$name.log"
tail -n2 ".work/$name.log"
