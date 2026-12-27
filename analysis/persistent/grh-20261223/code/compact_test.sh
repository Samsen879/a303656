#!/bin/bash
# Here: bash code/compact_test.sh
set -euo pipefail
bash code/append_test.sh
cp .work/add8_0_4.csv .work/baseline.csv
bash code/compact.sh 8 0 4 2 19
cmp .work/baseline.csv .work/add8_0_4.csv
cp .work/add8_0_4 .work/addtoy
python3 -I -B -S code/append.py test
