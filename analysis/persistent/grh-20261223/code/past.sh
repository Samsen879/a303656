#!/bin/bash
# From here: bash code/past.sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -O3 -Wall -Wextra -std=c++17 code/past.cpp -o .work/past
g++ -O3 -Wall -Wextra -DBRIDGE_FRAMES -std=c++17 code/pastorient.cpp -lzstd -o .work/pastorient
.work/past > .work/past.csv
.work/past check > .work/pastlabels.csv
.work/pastorient <.work/pastlabels.csv >.work/pastorient.csv
sha256sum .work/past{,labels,orient}.csv
python3 -I -B -S code/past.py
