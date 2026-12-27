#!/bin/bash
# Here: bash code/tilt.sh 10000
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 520000
g++ -O3 -Wall -Wextra -std=c++17 code/tilt.cpp -o .work/tilt
timeout 2400 .work/tilt "$1"
