#!/bin/bash
# From here after bash code/rest.sh: bash code/restcross.sh
set -euo pipefail
ulimit -v 850000
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -march=native -Wall -Wextra code/restcross.cpp -o .work/restcross
timeout 3600 .work/restcross <.work/rest.txt >.work/restcross.txt 2>.work/restcross.log
cat .work/restcross.txt
