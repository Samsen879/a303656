#!/bin/bash
# Replay from here: bash code/anglepairs.sh 2048 4 11
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1520000
name=".work/apairs_$1_$2_$3"
if (($#==4));then [[ $4 == test ]];name="$name"_test;fi
g++ -std=c++17 -O3 -Wall -Wextra code/anglepairs.cpp -lzstd -o "$name"
time timeout 9600 "$name" "$@" >"$name.csv" 2>"$name.log" || { tail -3 "$name.log";exit 1; }
tail -2 "$name.log"
wc -c "$name.csv"
