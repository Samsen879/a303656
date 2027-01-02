#!/bin/bash
# From here: bash code/end43.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
ulimit -v 7000000
flags=(-std=c++17 -Wall -Wextra -O3 -DBRIDGE_43 -DBRIDGE_LADDER -DBRIDGE_OFFSET -DBRIDGE_COMPARE)
g++ "${flags[@]}" code/ladder.cpp -o .work/ladder43
timeout 360 .work/ladder43
g++ "${flags[@]}" -fopenmp -DBRIDGE_FRAMES -DSHORT_INTERVAL_TEST code/memory.cpp -lzstd -o .work/rc43
for i in 2047 2559 3071 3583 4094;do
    timeout 200 .work/rc43 "$i" "$((i+2))" 35 997 >".work/rc$i.csv" 2>".work/rc$i.log"
done
ulimit -v 524288
g++ -std=c++17 -Wall -Wextra -O3 code/pi4.cpp -o .work/pi43
timeout 2000 python3 -I -B -S code/end43.py
