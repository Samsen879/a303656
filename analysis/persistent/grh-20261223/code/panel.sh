#!/bin/bash
# From this directory: bash code/panel.sh 11 14 7 3 97
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 6144000
name="panel_$1_$2_$3_$4_$5"
g++ -O3 -std=c++17 -DCAL_PANEL -Wall -Wextra code/native.cpp -o ".work/$name"
timeout 9800 ".work/$name" "$@" >".work/$name.csv" 2>".work/$name.log"
tail -2 ".work/$name.log"
