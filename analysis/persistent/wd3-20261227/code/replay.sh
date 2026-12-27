#!/usr/bin/env bash
# From wd3-20261227: bash code/replay.sh
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p .work
export TMPDIR="$PWD/.work"
CXXFLAGS=(-std=c++17 -O3 -Wall -Wextra)
g++ "${CXXFLAGS[@]}" code/cyclo.cpp -lgmpxx -lgmp -o .work/cyclo
g++ "${CXXFLAGS[@]}" code/inert.cpp -o .work/inert
g++ "${CXXFLAGS[@]}" code/model.cpp -lgmpxx -lgmp -o .work/model
g++ "${CXXFLAGS[@]}" code/repetitions.cpp -o .work/repetitions

# Four independent streams. Concurrent C++ address-space caps total at most 4 GiB.
replay_checks() {
    bash code/quick.sh
    .work/inert 100000 .work/small.bin
    .work/model 100000 .work/small.bin .work/small
    python3 -I -B -S code/audit.py .work/small .work/small.bin
}
replay_cyclo_low() {
    timeout 4800 .work/cyclo 1 74000 >.work/cyA.csv
}
replay_cyclo_high() {
    timeout 4800 .work/cyclo 74001 100000 >.work/cyB.csv
}
replay_prime_table() {
    timeout 4800 .work/inert 4000000000 .work/inert.bin
    echo "67def72aee2fcf1aacb9522eefbe62cfd8eda5f4ff81d538f10ab37c06f4ddc6  .work/inert.bin" | sha256sum -c -
    timeout 4800 .work/model 4000000000 .work/inert.bin .work/model
    timeout 1800 .work/repetitions .work/inert.bin .work/double.csv >.work/repetitions.csv
}

workers=()
for job in replay_checks replay_cyclo_low replay_cyclo_high replay_prime_table; do
    "$job" &
    workers+=("$!")
done
status=0
for worker in "${workers[@]}"; do
    wait "$worker" || status=$?
done
if ((status)); then exit "$status"; fi
{ cat .work/cyA.csv; tail -n +2 .work/cyB.csv; } >.work/cyclo.csv
python3 -I -B -S code/audit.py .work/model .work/inert.bin .work/cyclo.csv
for name in cyclo model_d model_p model_n model_overlap repetitions double; do
  cmp ".work/$name.csv" "code/receipts/$name.csv"
done
python3 -I -B -S code/summary.py code/receipts >.work/tables.txt
echo "PASS. Tables are in .work/tables.txt"
