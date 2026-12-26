#!/bin/bash
# Here: bash code/extend.sh 0 2    (indices in [0,2), each interval has width at most 2^31)
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
first=${1:?first index}
last=${2:?first excluded index}
((first >= 0 && last > first && last-first<=8 && last<=256))
g++ -O3 -Wall -Wextra -std=c++17 code/extend.cpp -o .work/extend
extend_interval(){
    local i=$1 lo hi
    lo=$((i<<31))
    if ((i==0)); then lo=10000000; fi
    hi=$(((i+1)<<31))
    timeout 1450 .work/extend "$lo" "$hi" ".work/p$i.pack" 2>".work/p$i.time"
    cat ".work/p$i.time"
    sha256sum ".work/p$i.pack"
}
for ((j=first;j<last;j+=3)); do
    procs=()
    for ((i=j;i<j+3 && i<last;i++)); do
        extend_interval "$i" &
        procs+=("$!")
    done
    code=0
    for pid in "${procs[@]}"; do wait "$pid" || code=1; done
    ((code==0)) || exit 1
done
