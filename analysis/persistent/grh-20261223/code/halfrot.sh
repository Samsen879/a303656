#!/bin/bash
# Here: bash code/halfrot.sh 31 2 46
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 3200000
(( $1==31 || $1==97 ))
name=".work/halfrot_$1_$2_$3"
g++ -std=c++17 -O3 -Wall -Wextra -DHALF_LIMIT="$1" code/rotmean.cpp -lgmpxx -lgmp -o "$name"
shift
timeout 6600 "$name" "$@" >"$name.csv" 2>"$name.log"
tail -1 "$name.log"
tail -1 "$name.csv"
sha256sum "$name.csv"
wc -c "$name.csv"
