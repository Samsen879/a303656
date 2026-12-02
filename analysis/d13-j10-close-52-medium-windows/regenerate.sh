#!/usr/bin/env bash
set -euo pipefail
test $# -eq 6
ranked=$(realpath "$1")
budget=$(realpath "$2")
native=$(realpath "$3")
sealed=$(realpath "$4")
initial=$(realpath "$5")
mkdir "$6"
out=$(realpath "$6")
c++ -O3 -std=c++17 "$native/fast_progression.cpp" -lgmpxx -lgmp -o "$out/legacy"
c++ -O3 -std=c++17 "$native/packed_binary.cpp" -lgmpxx -lgmp -o "$out/packed"
c++ -O3 -mpopcnt -std=c++17 "$ranked/band_worker.cpp" -lgmpxx -lgmp -o "$out/bands"
flags=(--archive "$ranked" --budget "$budget" --driver "$initial/j10_batch.py"
       --prior "$initial/evidence/result.json" --out "$out/evidence")
python3 -IB advance.py freeze "${flags[@]}"
cmp evidence/selection.json "$out/evidence/selection.json"
cmp evidence/plan.json "$out/evidence/plan.json"
pair() {
timeout -k 4 688 python3 -IB advance.py paired "$@" "${flags[@]}" \
  --native-source "$native" --packed-source "$native/packed_binary.cpp" \
  --band-source "$ranked/band_worker.cpp" --antecedent "$sealed" \
  --legacy "$out/legacy" --packed "$out/packed" --bands "$out/bands"
}
pair
if ! cmp -s evidence/result.json "$out/evidence/result.json"; then
  mv "$out/evidence/result.json" "$out/evidence/partial-before-resume.json"
  pair --resume
fi
cmp evidence/stocks.json "$out/evidence/stocks.json"
cmp evidence/result.json "$out/evidence/result.json"
python3 -IB audit.py --archive "$ranked" --evidence "$out/evidence" --prior "$initial/evidence/result.json"
