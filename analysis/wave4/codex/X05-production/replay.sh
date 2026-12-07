#!/usr/bin/env bash
set -euo pipefail

x=${1:?cutoff required}
scratch=${2:?existing scratch directory required}
case "$x" in
    10000000|100000000|1000000000) ;;
    *) exit 2 ;;
esac
lane="$PWD/analysis/wave4/codex/X05-production"
export OPENBLAS_NUM_THREADS=1
timeout --kill-after=5s 2690s bash -euo pipefail -s -- "$lane" "$x" "$scratch" <<'RUN'
lane=$1
x=$2
scratch=$(realpath "$3")
make -C analysis/wave4/codex/X00-part2 BUILD="$scratch/bin"
g++ -O3 -std=c++20 -Wall -Wextra "$lane/aggregate.cpp" -lz -o "$scratch/bin/aggregate"
python3 -B "$lane/run.py" "$x" "$scratch/bin/x00p2_periods" "$scratch/bin/aggregate" \
    "$lane/exact_prefix.tsv" "$scratch/run$x" "$scratch/time$x.json"
cmp "$lane/$x/manifest.json" "$scratch/run$x/manifest.json"
earlier=()
case "$x" in
    100000000) earlier=(--earlier "$lane/10000000/manifest.json") ;;
    1000000000) earlier=(--earlier "$lane/100000000/manifest.json") ;;
esac
prlimit --as=1073741824 -- python3 -B "$lane/check.py" "$scratch/run$x" \
    "$scratch/bin/x00p2_periods" "${earlier[@]}"
RUN
