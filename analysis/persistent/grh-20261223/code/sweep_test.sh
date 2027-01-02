#!/bin/bash
# Here: bash code/sweep_test.sh
set -euo pipefail
export TMPDIR="$PWD/.work"
bash code/append_test.sh
cp .work/add8_0_4.csv .work/baseline.csv
bash code/sweep.sh 8 0 4 2 19
python3 -I -B -S code/sweep_check.py .work/baseline.csv .work/add8_0_4.csv
g++ -std=c++17 -Wall -Wextra -fopenmp -O3 -DSWEEP -DSWEEP_ALL -DAPPEND_WINDOW -DBRIDGE_PRICE -DBRIDGE_FRAMES code/windows.cpp -lzstd -o .work/addtoy
python3 -I -B -S code/append.py test
