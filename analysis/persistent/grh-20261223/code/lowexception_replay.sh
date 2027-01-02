#!/bin/bash
# Replay from the experiment directory: bash code/lowexception_replay.sh verify
# Larger exhaustive scans have one command per batch. See LOWEXCEPTION.md.
set -euo pipefail
ulimit -c 0
ulimit -v 860160
export TMPDIR="$PWD/.work" OMP_NUM_THREADS=1
d=code/receipts/lowexception
case "$1" in
  low)
    a=$(printf '%05d' "$2")
    bash code/lowexception_low.sh "$2" "$3" 40 46 | cmp - "$d"_low_"$a".txt
    ;;
  early)
    a=$(printf '%05d' "$2")
    bash code/lowexception_low.sh "$2" "$3" 46 52 | cmp - "$d"_early_"$a".txt
    ;;
  axis)
    bash code/lowexception_axis.sh 96 1 4097 | cmp - "$d"_axis_00001.txt
    ;;
  near|mid|high)
    a=$(printf '%03d' "$2")
    if [[ $1 == near ]]; then
      bash code/lowexception_near.sh "$2" "$3" 46 52 52 | cmp - "$d"_near_"$a"_"$3".txt
    elif [[ $1 == mid ]]; then
      bash code/lowexception_near.sh "$2" "$3" 52 54 54 | cmp - "$d"_near_"$a"_"$3"_mid.txt
    else
      bash code/lowexception_near.sh "$2" "$3" 54 56 56 | cmp - "$d"_near_"$a"_"$3"_hi.txt
    fi
    ;;
  counts)
    g++ -std=c++17 -O3 -Wall -Wextra code/lowexception_count.cpp -o .work/lowexception_count
    timeout 1200 .work/lowexception_count 63000 | cmp - "$d"_count.txt
    timeout 1200 .work/lowexception_count 241 56 | cmp - "$d"_nearcounts.txt
    timeout 1200 .work/lowexception_count 503 46 52 | cmp - "$d"_earlycounts.txt
    ;;
  smooth)
    bash code/lowexception_smooth.sh test | cmp - "$d"_smooth_test.txt
    timeout 1200 .work/lowexception_smooth full | cmp - "$d"_smooth_full.txt
    ;;
  rebate)
    bash code/lowexception_rebate.sh 11 17 | cmp - "$d"_rebate_test.txt
    for limits in "17 23" "29 61" "67 97"; do
      read -r low high <<< "$limits"
      timeout 7200 .work/lowexception_rebate "$low" "$high" | cmp - "$d"_rebate_"$low"_"$high".txt
    done
    ;;
  verify)
    bash code/lowexception_low.sh 41 1019 12 25 >.work/lowexception_tiny25.txt
    timeout 120 .work/lowexception_low 242 1019 12 25 >.work/lowexception_tiny25b.txt
    bash code/lowexception_near.sh 37 241 12 24 21 >.work/lowexception_near_test.txt
    timeout 120 .work/lowexception_near 37 241 12 24 12 >.work/lowexception_near_quick.txt
    timeout 120 .work/lowexception_near 37 37 55 56 56 | cmp - "$d"_near_testlarge.txt
    python3 -I -B -S code/lowexception_axis.py | cmp - "$d"_axis_run.txt
    python3 -I -B -S code/lowexception_low.py | cmp - "$d"_lowprice.txt
    python3 -I -B -S code/lowexception_early.py | cmp - "$d"_earlyprice.txt
    python3 -I -B -S code/lowexception_near.py | cmp - "$d"_near_run.txt
    python3 -I -B -S code/lowexception_smooth.py | cmp - "$d"_smooth_run.txt
    for f in tail height index rough window witness check rebate large gram support collision sample price; do
      timeout 1200 python3 -I -B -S code/lowexception_"$f".py | cmp - "$d"_"$f".txt
    done
    ;;
  *) exit 2 ;;
esac
