#!/bin/bash
# Here, after bash code/ramcheck.sh: bash code/thincheck.sh
set -euo pipefail
export TMPDIR="$PWD/.work"
mkdir -p .work/thincheck/.work
out=.work/thincheck
g++ -std=c++17 -O3 -Wall -Wextra -fopenmp -DBRIDGE_FRAMES -DSHORT_INTERVAL_TEST -DBRIDGE_LADDER -DBRIDGE_OFFSET -DBRIDGE_FOLD=11 code/memory.cpp -lzstd -o "$out/short"
g++ -std=c++17 -O3 -Wall -Wextra -fopenmp -DBRIDGE_FRAMES -DBRIDGE_LOW=11 code/low.cpp -lzstd -o "$out/early"
(
    cd "$out"
    timeout 200 ./short 2046 2048 11 1 > high.csv 2> high.log
    timeout 200 ./early 2046 2048 0 11 > low.csv 2> low.log
    grep '^sample,' high.csv | cmp - <(grep '^sample,' ../rc2046.csv)
    cat low.csv high.csv | grep '^gram,' | cmp - <(grep '^gram,' ../rc2046.csv)
    grep '^orient,' low.csv | cmp - <(grep '^orient,' ../rc2046.csv | head -n9)
    echo "11 early, 24 late, 9 directions PASS"
    sha256sum .work/lo20{46,47}.pack >high.sha256
    grep -v '^sample,' high.csv > receipt.csv
    cp high.sha256 receipt.sha256
)
python3 -I -B -S - <<'PY'
import sys,os
sys.path.insert(0,'code')
from pathlib import Path
import fold
ends=fold.read()
assert 2046<<31 not in ends and 2047<<31 not in ends
fold.read=lambda: ends # cache endpoints before changing directory
os.chdir('.work/thincheck')
fold.check('receipt.csv')
a,g,o,r,b,n=fold.load('receipt.csv')
c,u,v,w,_,_=fold.load('low.csv')
assert c==('low',2046,2048,0,11) and sum(w.values())>0
assert all(w[s]==r[s] for s in range(11))
print('short headers, counts, receipt PASS')
PY
