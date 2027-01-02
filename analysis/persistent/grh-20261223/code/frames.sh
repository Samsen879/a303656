#!/bin/bash
# From here: bash code/frames.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -std=c++17 -Wall -Wextra -O3 code/extend.cpp -o .work/raw39
g++ -std=c++17 -Wall -Wextra -O3 -DBRIDGE_FRAMES code/extend.cpp -lzstd -o .work/sample39
for x in raw39 sample39; do
    ".work/$x" 274877906944 274911461376 ".work/$x.pack"
done
python3 -I -B -S code/frames.py
