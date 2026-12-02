#!/usr/bin/env bash
set -euo pipefail
if (( $# < 10 )); then
 echo 'bash replay.sh MODE OUT RANKED BUDGET NATIVE SEALED INITIAL SAMPLE PRIOR_SIGN1 PRIOR_SIGN17 [extra args]' >&2
 exit 2
fi
mode=$1 out=$2 ranked=$3 budget=$4 native=$5 sealed=$6 initial=$7 sample=$8 prior=$9 prior17=${10}
shift 10
bin="${out}_native"
mkdir -p "$bin"
if [[ -d "$sample" ]]; then
  pinned=$(realpath "$sample")
  : "${S17_PREVIOUS:?Set S17_PREVIOUS to the exact #2804 fold}"
  previous=$(realpath "$S17_PREVIOUS")
else
if [[ ! -d "$bin/pinned" ]]; then
  printf '%s  %s\n' 08e4e53af969862b47affcb5c73bfba075ad0166021f5cc2a0207a17850c5850 "$sample" | sha256sum --quiet -c -
  mkdir "$bin/pinned"
  unzip -q "$sample" -d "$bin/pinned"
fi
pinned=$bin/pinned
previous=$pinned/previous_193.json
fi
source6=$budget/quotient_wheel.cpp
args=(--sample "$sample" --mount "$pinned" --archive "$ranked" --budget "$budget"
 --driver "$initial/j10_batch.py" --previous "$previous" --prior-sign1 "$prior" --prior-sign17 "$prior17" --out "$out"
 --antecedent "$sealed" --native-source "$native" --legacy "$bin/legacy"
 --legacy-source "$native/fast_progression.cpp" --packed "$bin/packed" --packed-source "$native/packed_binary.cpp"
 --eight "$bin/eight" --band-source "$ranked/band_worker.cpp" --six "$bin/six" --six-source "$source6"
 --six-scan "$bin/six_scan" --six-scan-source "$pinned/six_scan.cpp")
case "$mode" in
  build)
    printf '%s  %s\n' \
      f882f65610fe05f9fffa3a17b6dcb2bb88fbf1bbe6b1532baf635d117c5a2608 "$native/fast_progression.cpp" \
      3450173ca69e7abf0540b755894f055c9e1db3ea558735df027b8d24eaaad50f "$native/packed_binary.cpp" \
      95bda0fb96ec5d267a90582b3561256a52797f7090561911ea5e0536d079247c "$ranked/band_worker.cpp" \
      9d284cbc06bb26ad5a3cf89473605b6a442bced7b6f3a24c32ae48ceca3479d6 "$source6" | sha256sum --quiet -c -
    python3 -IB "$pinned/derive_six_scan.py" "$source6" "$bin/check-scan.cpp"
    cmp "$bin/check-scan.cpp" "$pinned/six_scan.cpp"
    c++ -O3 -std=c++17 "$native/fast_progression.cpp" -lgmpxx -lgmp -o "$bin/legacy"
    c++ -O3 -std=c++17 "$native/packed_binary.cpp" -lgmpxx -lgmp -o "$bin/packed"
    c++ -O3 -mpopcnt -std=c++17 "$ranked/band_worker.cpp" -lgmpxx -lgmp -o "$bin/eight"
    c++ -O3 -mpopcnt -std=c++17 "$pinned/six_scan.cpp" -lgmpxx -lgmp -o "$bin/six_scan"
    c++ -O3 -mpopcnt -std=c++17 "$source6" -lgmpxx -lgmp -o "$bin/six"
    ;;
  preflight) exec timeout -k 2 180 python3 -IB first_block.py preflight "${args[@]}" "$@" ;;
  freeze|fold) exec python3 -IB first_block.py "$mode" "${args[@]}" "$@" ;;
  run) exec timeout -k 2 900 python3 -IB first_block.py run "${args[@]}" "$@" ;;
  *) exit 2 ;;
esac
