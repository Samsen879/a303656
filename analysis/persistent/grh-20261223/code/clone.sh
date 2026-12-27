#!/bin/bash
# From here: bash code/clone.sh 24 1 16 8 test
# With mixed terms: bash code/clone.sh 45 3 38 8 rect
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 2500000
name=".work/clone_$1_$2_$3_$4"
extra=()
opts=()
testarg=5
if [[ ${5:-} = rect ]]; then
    name=".work/rect_$1_$2_$3_$4"
    opts=(-DRECTANGLE)
    testarg=6
fi
if (( $#>=testarg )); then
    [[ ${!testarg} = test ]] || exit 2
    name="${name}_test"; extra=(test)
fi
[[ $4 =~ ^[1-9][0-9]?$ ]] && (( $4<=24 )) || exit 2
g++ "${opts[@]}" -DCLONEGAP="$4" -DCOUPLE -DCOMBINED -DBOOST -DTANGENT=0 -DSLOPE -O3 -Wall -Wextra -std=c++17 code/firsteight.cpp -lgmpxx -lgmp -o "$name"
timeout 9900 "$name" "$1" "$2" "$3" "${extra[@]}" >"$name.txt" 2>"$name.log"
tail -4 "$name.txt"
tail -2 "$name.log"
