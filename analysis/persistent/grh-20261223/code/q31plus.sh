#!/bin/bash
# From here: bash code/q31plus.sh build && bash code/q31plus.sh audit
set -euo pipefail
export TMPDIR="$PWD/.work"
current=$(ulimit -v)
if [[ "$current" == unlimited ]] || (( current > 480000 ));then
  ulimit -v 480000
fi
ulimit -c 0
if [[ "$1" == build ]];then
  g++ -std=c++17 -Wall -Wextra -O3 code/q31plus.cpp -o .work/q31plus
else
  timeout 10080 .work/q31plus "$@"
fi
