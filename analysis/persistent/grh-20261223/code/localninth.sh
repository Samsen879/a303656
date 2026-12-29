#!/bin/bash
# Here: bash code/localninth.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 350000
g++ -O3 -Wall -Wextra -std=c++17 code/localninth.cpp -o .work/localninth
timeout 900 python3 -I -B -S code/localninth.py | tee .work/localninth.txt
