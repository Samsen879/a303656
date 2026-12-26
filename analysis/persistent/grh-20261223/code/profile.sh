#!/bin/bash
# Here: bash code/profile.sh 8
set -euo pipefail
export TMPDIR="$PWD/.work"
n=${1:?part count}
g++ -O3 -Wall -Wextra -std=c++17 code/profile.cpp -o .work/profile
timeout 7500 .work/profile "$n" >".work/profile$n.csv"
python3 -I -B -S code/endpoints.py "$n"
