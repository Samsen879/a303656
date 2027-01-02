#!/bin/bash
# Here: bash code/wide.sh
set -euo pipefail
export TMPDIR="$PWD/.work"
g++ -O3 -Wall -Wextra -std=c++17 -DBRIDGE_PRICE -fopenmp code/windows.cpp -o .work/wide_test
python3 -I -B -S code/wide.py
