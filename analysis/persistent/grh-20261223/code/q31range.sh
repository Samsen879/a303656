#!/bin/bash
# In this directory: bash code/q31range.sh build && bash code/q31range.sh 40 60 15 25 30 0
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -c 0
ulimit -v 480000
if [[ "$1" == build ]];then
  g++ -std=c++17 -Wall -Wextra -O3 code/q31range.cpp -o .work/q31range
else
  timeout 10080 .work/q31range "$@"
fi
