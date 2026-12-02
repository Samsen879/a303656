#!/usr/bin/env bash
set -euo pipefail
if (( $# != 8 )); then
  echo 'bash replay.sh MODE OUT RANKED BUDGET NATIVE SEALED INITIAL PREVIOUS' >&2
  exit 2
fi
mode=$1 out=$2 ranked=$3 budget=$4 native=$5 sealed=$6 initial=$7 previous=$8
mkdir -p "$out"
source6=$budget/quotient_wheel.cpp
printf '%s  %s\n' \
  f882f65610fe05f9fffa3a17b6dcb2bb88fbf1bbe6b1532baf635d117c5a2608 "$native/fast_progression.cpp" \
  3450173ca69e7abf0540b755894f055c9e1db3ea558735df027b8d24eaaad50f "$native/packed_binary.cpp" \
  95bda0fb96ec5d267a90582b3561256a52797f7090561911ea5e0536d079247c "$ranked/band_worker.cpp" \
  9d284cbc06bb26ad5a3cf89473605b6a442bced7b6f3a24c32ae48ceca3479d6 "$source6" | sha256sum --quiet -c -
python3 -IB derive_six_scan.py "$source6" "$out/six_scan.cpp"
flags=(-O3 -mpopcnt -std=c++17)
c++ -O3 -std=c++17 "$native/fast_progression.cpp" -lgmpxx -lgmp -o "$out/legacy"
c++ -O3 -std=c++17 "$native/packed_binary.cpp" -lgmpxx -lgmp -o "$out/packed"
c++ "${flags[@]}" "$ranked/band_worker.cpp" -lgmpxx -lgmp -o "$out/eight"
c++ "${flags[@]}" "$source6" -lgmpxx -lgmp -o "$out/six"
c++ "${flags[@]}" "$out/six_scan.cpp" -lgmpxx -lgmp -o "$out/six_scan"
args=(--archive "$ranked" --budget "$budget" --driver "$initial/j10_batch.py" --previous "$previous"
 --out "$out" --antecedent "$sealed" --native-source "$native" --legacy "$out/legacy"
 --legacy-source "$native/fast_progression.cpp" --packed "$out/packed" --packed-source "$native/packed_binary.cpp"
 --eight "$out/eight" --band-source "$ranked/band_worker.cpp" --six "$out/six" --six-source "$source6"
 --six-scan "$out/six_scan" --six-scan-source "$out/six_scan.cpp")
python3 -IB harness.py freeze "${args[@]}"
if [[ "$mode" == run || "$mode" == capture ]]; then
 timeout -k 4 180 python3 -IB harness.py "$mode" "${args[@]}"
else
 exit 2
fi
