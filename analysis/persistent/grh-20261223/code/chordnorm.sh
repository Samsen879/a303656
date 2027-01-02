#!/bin/bash
# Here: bash code/chordnorm.sh | cmp - code/receipts/chordnorm.txt
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -c 0
ulimit -Sv 280000
prog=.work/chordnorm
g++ -std=c++17 -O3 -Wall -Wextra -fsanitize=signed-integer-overflow -fno-sanitize-recover=signed-integer-overflow code/chordnorm.cpp -o "$prog"
timeout 1200 "$prog"
