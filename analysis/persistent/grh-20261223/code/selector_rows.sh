#!/bin/bash
# From here: bash code/selector_rows.sh
set -euo pipefail
export TMPDIR="$PWD/.work"
g++ -std=c++17 -DBRIDGE_FRAMES -Wall -Wextra -O3 code/selector_rows.cpp -lzstd -o .work/selector_rows
timeout 60 .work/selector_rows > .work/sel.csv
