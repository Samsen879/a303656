#!/bin/bash
# Here: bash code/needle.sh 0 64 12
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 524288
name="needle_$1_$2_$3"
g++ -O3 -std=c++17 -Wall -Wextra code/needle.cpp -lgmpxx -lgmp -o ".work/$name"
timeout 9200 ".work/$name" "$@" > ".work/$name.csv" 2> ".work/$name.log"
tail -n2 ".work/$name.log"
