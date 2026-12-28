#!/bin/bash
# Here: bash code/ownmany.sh 6 0
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 760000
d=${3:-5}
flag=${4:-many}
dst=.work/own"$flag"_"$1"_"$2"_"$d"
g++ -std=c++17 -O3 -frounding-math -ffp-contract=off -DOWN_MANY code/ownhat.cpp -o "$dst"
timeout 3600 python3 -I -B -S code/ownmany.py "$1" "$2" "$d" "$dst" "$flag" >"$dst".txt 2>"$dst".log
tail -n1 "$dst".log
wc -lc "$dst".txt
