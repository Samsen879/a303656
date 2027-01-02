#!/bin/bash
# Replay: TMPDIR="$PWD/.work" bash code/siftlow.sh
set -euo pipefail
ulimit -v 459000
ulimit -c 0
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -Wall -Wextra code/siftlow.cpp -lgmp -o .work/siftlow
timeout 7200 .work/siftlow "$@"
