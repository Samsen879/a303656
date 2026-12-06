#!/usr/bin/env bash
set -euo pipefail
prev=../D13_fixed_U_qp3_j10_light_three
mount=../D13_fixed_U_qp3_j10_s1_fourth/pinned
native=../D13_fixed_U_qp3_j12_public_source
srcs=../D13_fixed_U_qp3_j10_s17_sample
bins=../D13_fixed_U_qp3_j10_window193/evidence/bin
sample=../D13_fixed_U_qp3_j10_s17_sample_compact.zip
clock=$(python3 -IB -c 'from time import monotonic_ns; print(monotonic_ns())')
args=(--sample "$sample" --mount "$mount" --archive "$prev/public/ranked" --budget "$prev/public/budget" --driver "$prev/public/driver/j10_batch.py"
 --previous ../D13_fixed_U_qp3_j10_window193/evidence/fold/result.json --out evidence --ledger baseline_ledger.json
 --prior ../D13_fixed_U_qp3_j10_s1_sign17_first_raw.zip --second ../D13_fixed_U_qp3_j10_s1_sign17_second_raw.zip --third ../D13_fixed_U_qp3_j10_s1_sign17_third_raw.zip
 --fourth ../D13_fixed_U_qp3_j10_s1_sign17_fourth_raw.zip --fifth ../D13_fixed_U_qp3_j10_s1_sign17_fifth_raw.zip --sixth ../D13_fixed_U_qp3_j10_s1_sign17_sixth_raw.zip --seventh ../D13_fixed_U_qp3_j10_s1_sign17_seventh_raw.zip --eighth ../D13_fixed_U_qp3_j10_s1_sign17_eighth_raw.zip --ninth ../D13_fixed_U_qp3_j10_s1_sign17_ninth_raw.zip --tenth ../D13_fixed_U_qp3_j10_s1_sign17_tenth_raw.zip --eleventh ../D13_fixed_U_qp3_j10_s1_sign17_eleventh_raw.zip --twelfth ../D13_fixed_U_qp3_j10_s1_sign17_twelfth_raw.zip --thirteenth ../D13_fixed_U_qp3_j10_s1_sign17_thirteenth_raw.zip --fourteenth ../D13_fixed_U_qp3_j10_s1_sign17_fourteenth_raw.zip --fifteenth ../D13_fixed_U_qp3_j10_s1_sign17_fifteenth_raw.zip --sixteenth ../D13_fixed_U_qp3_j10_s1_sign17_sixteenth_raw.zip --antecedent ../a303656-stage-j11-s1-final/merged.json --native-source "$native"
 --legacy "$bins/legacy" --legacy-source "$native/fast_progression.cpp"
 --packed "$bins/packed" --packed-source "$native/packed_binary.cpp" --eight "$bins/bands" --band-source "$prev/public/ranked/band_worker.cpp"
 --six "$srcs/six" --six-source ../D13_fixed_U_qp3_j11_budget/quotient_wheel.cpp --six-scan "$srcs/six_scan" --six-scan-source "$mount/six_scan.cpp")
exec timeout -k 1 899 python3 -IB lease15704.py run --clock-ns "$clock" "${args[@]}"
