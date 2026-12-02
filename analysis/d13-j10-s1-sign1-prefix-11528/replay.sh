#!/usr/bin/env bash
set -euo pipefail
if (( $# < 16 )); then
 echo 'bash replay.sh MODE OUT RANKED BUDGET NATIVE SEALED INITIAL SAMPLE PRIOR_SIGN1 PRIOR_SIGN17 FIRST_RAW SECOND_RAW THIRD_RAW FOURTH_RAW FIFTH_RAW SIXTH_RAW [clock gap]' >&2
 exit 2
fi
forward=("${@:2}")
mode=$1 out=$2 ranked=$3 budget=$4 native=$5 sealed=$6 initial=$7 sample=$8 prior=$9 prior17=${10} first=${11} predecessor=${12} prior_resume=${13} fourth=${14} fifth=${15} continuation=${16}
shift 16
bin="${out}_native"
mkdir -p "$bin"
if [[ ! -d "$bin/pinned" ]]; then
  printf '%s  %s\n' 08e4e53af969862b47affcb5c73bfba075ad0166021f5cc2a0207a17850c5850 "$sample" | sha256sum --quiet -c -
  mkdir "$bin/pinned"
  unzip -q "$sample" -d "$bin/pinned"
fi
pinned=$bin/pinned
extract=$bin/prior_resume
if [[ ! -d "$extract" ]]; then
 printf '%s  %s\n' e0f87ae92dca974c6c7347b25b64a488dcb663bd0fbffd28474e91c7232d2dbf "$prior_resume" | sha256sum --quiet -c -
 mkdir "$extract"
 unzip -q "$prior_resume" -d "$extract"
 (cd "$extract"; sha256sum --quiet -c SHA256SUMS)
fi
oldworker=$bin/fourth.py
printf '%s  %s\n' 5883a2c46dfbfa7135faca144b421cd748d2461e7d72ab71a0a7451a9a376c10 "$fourth" | sha256sum --quiet -c -
if [[ ! -e "$oldworker" ]]; then unzip -p "$fourth" fourth.py > "$oldworker"; fi
source6=$budget/quotient_wheel.cpp
args=(--probe-spool evidence_probe --continuation "$continuation" --old-worker "$oldworker" --fourth "$fourth" --prior "$prior_resume" --extract "$extract" --sample "$sample" --mount "$pinned" --archive "$ranked" --budget "$budget"
 --driver "$initial/j10_batch.py" --previous "$pinned/previous_193.json" --prior-sign1 "$prior" --prior-sign17 "$prior17" --predecessor "$predecessor" --out "$out"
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
    read -r gap timeout_s < <(python3 -IB -c 'import json; from pathlib import Path; d=json.loads(Path("evidence/run_start.json").read_text()); gap=d["recovery_gap_us"]; print(gap, (899000000-d["probe_elapsed_us"]-gap)//1000000)')
    [[ "$timeout_s" -gt 0 ]]
    exec timeout -k 1 "$timeout_s" bash "$0" guarded "${forward[@]}" "$clock" "$gap"
    ;;
  guarded)
    [[ $# == 2 ]]
    python3 -IB audit_seventh.py --rank rank.json --sample "$sample" --first "$first" \
        --second "$predecessor" --third "$prior_resume" --fourth "$fourth" --fifth "$fifth" --sixth "$continuation" \
        --spools "$out" --predecessor-only | cmp - <(unzip -p "$continuation" range_certificate.json)
    exec python3 -IB seventh.py run "${args[@]}" --clock-ns "$1" --recovery-gap-us "$2"
    ;;
  *) exit 2 ;;
esac
