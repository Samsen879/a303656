#!/bin/bash
# Here: bash code/neargcd.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 550000
for tag in neargcd gcdwide;do
    opts=()
    if [[ $tag == gcdwide ]];then opts=(-DFREE_FACTORS);fi
    g++ -std=c++17 -O3 -Wall -Wextra "${opts[@]}" code/neargcd.cpp -o ".work/$tag"
    timeout 480 ".work/$tag" >".work/$tag.txt"
done
timeout 1800 python3 -I -B -S code/neargcd.py .work >.work/gcdcheck.txt
cat .work/gcdcheck.txt
