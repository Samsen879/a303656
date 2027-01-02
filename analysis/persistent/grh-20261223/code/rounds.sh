#!/bin/bash
# From here: bash code/rounds.sh 42 2 36
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1300000
name=".work/rounds_$1_$2_$3"
flags=()
if (($#==4));then [[ "$4" = alt ]]; name="$name"_alt;flags=(-DSHAPED);fi
g++ "${flags[@]}" -std=c++17 -Wall -Wextra -O3 code/rounds.cpp -lgmpxx -lgmp -o "$name"
timeout 3000 "$name" "$1" "$2" "$3" >"$name.txt"
