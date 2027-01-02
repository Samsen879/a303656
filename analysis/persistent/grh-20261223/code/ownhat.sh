#!/bin/bash
# Here: bash code/ownhat.sh 226 6 0 18 1 30 54 76
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 620000
j=$1
s=$2
c=$3
h=$4
m=$5
shift 5
u=0
if (( $# ));then u=$(IFS=_;echo "$*");fi
dst=.work/ownhat_"$j"_"$s"_"$c"_"$h"_"$m"_"$u"
g++ -std=c++17 -O3 -frounding-math -ffp-contract=off code/ownhat.cpp -o "$dst"
timeout 1200 python3 -I -B -S code/ownhat.py "$j" "$s" "$c" 5 "$h" "$m" "$@" |
    timeout 3600 "$dst" >"$dst".txt
wc -lc "$dst".txt
