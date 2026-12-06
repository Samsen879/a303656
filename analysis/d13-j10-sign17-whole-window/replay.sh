#!/usr/bin/env bash
set -euo pipefail
if (( $# < 24 )); then
 echo 'bash replay.sh MODE OUT RANKED BUDGET NATIVE SEALED INITIAL SAMPLE FIRST_RAW SECOND_RAW THIRD_RAW FOURTH_RAW FIFTH_RAW SIXTH_RAW SEVENTH_RAW EIGHTH_RAW NINTH_RAW TENTH_RAW ELEVENTH_RAW TWELFTH_RAW THIRTEENTH_RAW FOURTEENTH_RAW FIFTEENTH_RAW SIXTEENTH_RAW [clock]' >&2
 exit 2
fi
forward=("${@:2}")
mode=$1 out=$2 ranked=$3 budget=$4 native=$5 sealed=$6 initial=$7 sample=$8 prior=$9 second=${10} third=${11} fourth=${12} fifth=${13} sixth=${14} seventh=${15} eighth=${16} ninth=${17} tenth=${18} eleventh=${19} twelfth=${20} thirteenth=${21} fourteenth=${22} fifteenth=${23} sixteenth=${24}
shift 24
bin="${out}_native"
mkdir -p "$bin"
if [[ ! -d "$bin/pinned" ]]; then
  printf '%s  %s\n' 08e4e53af969862b47affcb5c73bfba075ad0166021f5cc2a0207a17850c5850 "$sample" | sha256sum --quiet -c -
  mkdir "$bin/pinned"
  unzip -q "$sample" -d "$bin/pinned"
fi
pinned=$bin/pinned
source6=quotient_wheel.cpp
previous=$pinned/previous_193.json
args=(--sample "$sample" --mount "$pinned" --archive "$ranked" --budget "$budget"
 --driver "$initial/j10_batch.py" --previous "$previous" --out "$out" --ledger baseline_ledger.json --prior "$prior" --second "$second" --third "$third" --fourth "$fourth" --fifth "$fifth" --sixth "$sixth" --seventh "$seventh" --eighth "$eighth" --ninth "$ninth" --tenth "$tenth" --eleventh "$eleventh" --twelfth "$twelfth" --thirteenth "$thirteenth" --fourteenth "$fourteenth" --fifteenth "$fifteenth" --sixteenth "$sixteenth"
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
  run)
    [[ $# == 0 ]]
    clock=$(python3 -IB -c 'from time import monotonic_ns; print(monotonic_ns())')
    exec timeout -k 1 899 bash "$0" guarded "${forward[@]}" "$clock"
    ;;
  guarded)
    [[ $# == 1 ]]
    exec python3 -IB lease15704.py run --clock-ns "$1" "${args[@]}"
    ;;
  *) exit 2 ;;
esac
