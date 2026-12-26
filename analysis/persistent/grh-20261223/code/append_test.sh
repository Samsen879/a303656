#!/bin/bash
# Here: bash code/append_test.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
bash code/cost39.sh 8 4 0 4 2 20
bash code/append.sh 8 0 4 2 19
cp .work/add8_0_4 .work/addtoy
python3 -I -B -S code/append.py test
