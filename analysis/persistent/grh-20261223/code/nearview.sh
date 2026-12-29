#!/bin/bash
# Here: bash code/nearview.sh 4096
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1550000
end=$1
name=.work/nearview$end
g++ -O3 -Wall -Wextra -fopenmp -std=c++17 code/nearview.cpp -lzstd -o "$name"
timeout 4800 "$name" "$end" >"$name.txt" 2>"$name.log"
tail -n2 "$name.log"
