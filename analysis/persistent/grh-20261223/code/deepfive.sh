#!/bin/bash
# Replay in this directory: bash code/deepfive.sh
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 524288
g++ -std=c++17 -Wall -Wextra -O3 code/deepfive.cpp -o .work/deepfive
time timeout 3600 .work/deepfive <code/receipts/linefive.txt >.work/deepfive.txt
grep '^min ' .work/deepfive.txt
