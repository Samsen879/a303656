# Replay and guarded resume

Use Python 3 and the exact unpacked dependency directory described in
DEPENDENCIES.md. Cold replay needs only compact arithmetic receipts.

```bash
set -euo pipefail
prior=/path/to/analysis/d13_j9_factor33_six_tiles
sha256sum -c SHA256SUMS
python3 -B round24.py plan --prior "$prior" | cmp plan.json -
python3 -B round24.py fold --prior "$prior" --receipts tile-[0-9][0-9].json | cmp fold.json -
python3 -B round24.py fold --prior "$prior" --receipts tile-0[1-9].json tile-1[0-9].json tile-2[0-3].json | cmp omit.json -
python3 -B controls.py --prior "$prior" tile-[0-9][0-9].json | cmp controls.json -
```

For fresh numeric replay on the calibrated host, build the byte-pinned
kernel with C++17 and GMP. Linux prlimit enforces the per-engine hard
cap. Use an empty private spool outside this source directory. It
records one boot-bound monotonic lease and acquires a serial lock on
each invocation. Before resuming, inspect the cursor; this revalidates
the exact existing seal prefix without executing any factor product.

```bash
spool="$(mktemp -d)"
c++ -O3 -std=c++17 "$prior/ancestor/progression_seams.cpp" -lgmpxx -lgmp -o "$spool/progression_seams"
timeout -k 5 900 python3 -B round24.py run --prior "$prior" --binary "$spool/progression_seams" --out "$spool"
python3 -B round24.py cursor --prior "$prior" --out "$spool"
```

For an interrupted run, use the same private spool and original lease.
The driver uses the earlier of its stored deadline and the new process
deadline. Its admission therefore cannot renew the original 900
seconds. Use an outer timeout no greater than the remaining stored
time. A nonunit, pressure diagnostic, failed exact check or exhausted
guard must remain stopped for review. Any sealed prefix can be folded
with the same command as above, leaving all other addresses open.
