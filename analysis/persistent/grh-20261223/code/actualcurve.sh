#!/bin/bash
# Here: bash code/actualcurve.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 500000
g++ -O3 -Wall -Wextra -std=c++17 code/actualcurve.cpp -o .work/actualcurve
timeout 600 .work/actualcurve >.work/actualcurve.counts
sha256sum .work/actualcurve.counts >.work/actualcurve.sha256
