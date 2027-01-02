#!/bin/bash
# Here: bash code/tiltpath.sh 40000
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 520000
g++ -O3 -Wall -Wextra -std=c++17 code/tiltpath.cpp -o .work/tiltpath
timeout 2100 .work/tiltpath "$1"
