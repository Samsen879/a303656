# Plain-text replay and lease-preserving resume

Supply the exact unpacked six-tile and round24 dependencies in
DEPENDENCIES.md. No raw input is needed.

```bash
set -euo pipefail
prior=/path/to/analysis/d13_j9_factor33_six_tiles
round24=/path/to/the/exact/round24/directory
args=(--prior "$prior" --round24 "$round24")
sha256sum -c SHA256SUMS
python3 -B checkpoint.py plan "${args[@]}" | cmp plan.json -
python3 -B checkpoint.py fold "${args[@]}" --receipts tile-[0-9][0-9].json | cmp fold.json -
keep=()
for receipt in tile-[0-9][0-9].json; do
  if [ "$receipt" != tile-00.json ]; then keep+=("$receipt"); fi
done
python3 -B checkpoint.py fold "${args[@]}" --receipts "${keep[@]}" | cmp omit.json -
python3 -B controls.py "${args[@]}" tile-[0-9][0-9].json | cmp controls.json -
```

For a fresh serial numeric replay on the calibrated host, use a
new private spool, Python 3, C++17, GMP and Linux prlimit. Each
arithmetic child has a hard 384 MiB address-space cap. The outer
guard is 900 seconds. The driver calibrates remaining-time
admission against the measured carry-in and observed tile times.

```bash
spool="$(mktemp -d)"
c++ -O3 -std=c++17 "$prior/ancestor/progression_seams.cpp" -lgmpxx -lgmp -o "$spool/progression_seams"
timeout -k 5 900 python3 -B checkpoint.py run "${args[@]}" --binary "$spool/progression_seams" --out "$spool"
python3 -B checkpoint.py cursor "${args[@]}" --out "$spool"
```

Inspecting a cursor performs no factor evaluations. Resume a
partial run only from the same private spool and original lease,
using an outer timeout no higher than the remaining time. The
boot-bound monotonic lease cannot be renewed on resume, and the
verified prefix must match exact scheduled indices. Any
diagnostic stop or expired guard leaves unsealed intervals open.
