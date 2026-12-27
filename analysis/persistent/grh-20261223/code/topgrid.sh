#!/bin/bash
# Here: bash code/topgrid.sh base 0  (or base 3, crt 105, crt 1155)
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 1700000
name=".work/topgrid_$1_$2"
flag=()
if (($#==3));then
    [[ $3 == 52 ]]
    flag=(-DJGRID_END=52)
    name="$name"_52
fi
if [[ $1 == base ]];then
    opt=()
    arg=()
    if (($2));then opt=(-DDIVWEIGHT);arg=("$2" 1000000);fi
    g++ -std=c++17 -O3 -Wall -Wextra -DGCD_GRID=38 -DJGRID "${flag[@]}" "${opt[@]}" code/splitnorm.cpp -lgmpxx -lgmp -o "$name"
    timeout 3000 "$name" 15015 251 16 "${arg[@]}" <code/receipts/splitnorm_ranges.txt >"$name.csv" 2>"$name.log"
else
    [[ $1 == crt ]]
    opt=()
    if (($2>1155));then opt=(16);fi
    g++ -std=c++17 -O3 -Wall -Wextra -DTRACK_EXTRA=1 "${flag[@]}" code/topcrt.cpp -lgmpxx -lgmp -o "$name"
    python3 -I -B -S -c "import sys;sys.path.insert(0,'code');from cost39 import cuts;print(*cuts[:31])" >"$name.cuts"
    timeout 9600 "$name" "$2" "${opt[@]}" <"$name.cuts" >"$name.csv" 2>"$name.log"
fi
tail -1 "$name.log"
sha256sum "$name.csv"
