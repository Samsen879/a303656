#!/bin/bash
# Here: bash code/oldjoint.sh
set -euo pipefail
export TMPDIR="$PWD/.work"
g++ -std=c++17 -O3 -Wall -Wextra code/oldjoint.cpp -o .work/oldjoint
timeout 300 .work/oldjoint >.work/oldjoint.txt
grep '^joint' .work/oldjoint.txt
