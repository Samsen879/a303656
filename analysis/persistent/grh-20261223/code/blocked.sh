#!/bin/bash
# Here: bash code/blocked.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -O3 -Wall -Wextra -std=c++17 code/blocked.cpp -o .work/blocked
timeout 600 .work/blocked >.work/blocked.csv
head -2 .work/blocked.csv
