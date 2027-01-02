#!/bin/bash
# From here: bash code/multisign.sh 6
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 1520000
name=".work/multisign$1"
g++ -std=c++17 -Wall -Wextra -O3 code/multisign.cpp -o "$name"
timeout 9900 "$name" "$1" >"$name.txt" 2>"$name.log"
tail -2 "$name.log"
sha256sum "$name.txt"
