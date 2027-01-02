#!/bin/bash
# From here: bash code/end44.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 7000000
flags=(-std=c++17 -Wall -Wextra -O3 -DBRIDGE_44 -DBRIDGE_LADDER -DBRIDGE_OFFSET -DBRIDGE_COMPARE)
g++ "${flags[@]}" code/ladder.cpp -o .work/ladder44
timeout 360 .work/ladder44
g++ "${flags[@]}" -fopenmp -DBRIDGE_FRAMES -DSHORT_INTERVAL_TEST code/memory.cpp -lzstd -o .work/rc44
for i in 4095 4200 4351 4511 4606;do
    timeout 200 .work/rc44 "$i" "$((i+2))" 35 997 >".work/rc$i.csv" 2>".work/rc$i.log"
done
ulimit -v 524288
g++ -std=c++17 -Wall -Wextra -O3 code/pi4.cpp -o .work/pi44
timeout 2000 python3 -I -B -S code/end44.py
