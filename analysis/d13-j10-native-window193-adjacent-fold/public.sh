#!/usr/bin/env bash
set -euo pipefail
if (( $# < 9 )); then
  echo 'Usage: bash public.sh MODE OUT RANKED BUDGET NATIVE SEALED INITIAL ADVANCE THREE [extra args]' >&2
  exit 2
fi
mode=$1 out=$2 ranked=$3 budget=$4 native=$5 sealed=$6 initial=$7 advance=$8 three=$9
shift 9
flags=(--archive "$ranked" --driver "$initial/j10_batch.py" --initial "$initial/evidence/result.json"
       --advance "$advance" --three "$three" --budget "$budget" --out "$out")
case "$mode" in
  freeze|fold) exec python3 -IB window193.py "$mode" "${flags[@]}" "$@" ;;
  build)
    mkdir -p "$out/bin"
    printf '%s  %s\n' \
      f882f65610fe05f9fffa3a17b6dcb2bb88fbf1bbe6b1532baf635d117c5a2608 "$native/fast_progression.cpp" \
      3450173ca69e7abf0540b755894f055c9e1db3ea558735df027b8d24eaaad50f "$native/packed_binary.cpp" \
      95bda0fb96ec5d267a90582b3561256a52797f7090561911ea5e0536d079247c "$ranked/band_worker.cpp" | sha256sum --quiet -c -
    c++ -O3 -std=c++17 "$native/fast_progression.cpp" -lgmpxx -lgmp -o "$out/bin/legacy"
    c++ -O3 -std=c++17 "$native/packed_binary.cpp" -lgmpxx -lgmp -o "$out/bin/packed"
    c++ -O3 -mpopcnt -std=c++17 "$ranked/band_worker.cpp" -lgmpxx -lgmp -o "$out/bin/bands" ;;
  run)
    exec timeout -k 4 1500 python3 -IB window193.py run "${flags[@]}" \
      --native-source "$native" --packed-source "$native/packed_binary.cpp" \
      --band-source "$ranked/band_worker.cpp" --antecedent "$sealed" \
      --legacy "$out/bin/legacy" --packed "$out/bin/packed" --bands "$out/bin/bands" "$@" ;;
  *) exit 2 ;;
esac
