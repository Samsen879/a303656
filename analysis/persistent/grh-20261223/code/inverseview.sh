#!/bin/bash
# Here: bash code/inverseview.sh 512
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 500000
b=$1
out=.work/inverseview$b
timeout 240 python3 -I -B -S code/inverseview.py manifest "$b" >"$out.sha256"
sha256sum --quiet -c "$out.sha256"
mapfile -t files < <(awk '{print $2}' "$out.sha256")
g++ -O3 -Wall -Wextra -std=c++17 code/inverseview.cpp -lzstd -o "$out"
timeout 900 python3 -I -B -S code/inverseview.py table >"$out.tbl"
sha256sum "$out.tbl" >>"$out.sha256"
timeout 3600 "$out" "$out.tbl" "$b" "${files[@]}" >"$out.raw"
timeout 1200 python3 -I -B -S code/inverseview.py "$b" >"$out.txt"
tail -n4 "$out.txt"
