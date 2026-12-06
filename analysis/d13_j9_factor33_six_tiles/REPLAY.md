# Raw-archive-free replay of the bounded block-33 batch

Extract this package into a fresh directory. The cold replay needs
Python 3 and the included pinned compact source and arithmetic receipts.
It authenticates the original eight CRT lanes and their preceding unit
receipt, recomputes both scalar groups of every new main and class
product, checks the exact retile and gcd, and folds interval coverage
separately by residue modulo 17. It needs no raw archives.

```bash
set -euo pipefail
sha256sum -c SHA256SUMS
python3 -B lanes.py plan | cmp plan.json -
python3 -B lanes.py fold --receipts tile-[0-9][0-9].json | cmp fold.json -
omitted="$(python3 -c 'import json; print(json.load(open("omission.json"))["file"])')"
keep=()
for receipt in tile-[0-9][0-9].json; do
  if [ "$receipt" != "$omitted" ]; then keep+=("$receipt"); fi
done
python3 -B lanes.py fold --receipts "${keep[@]}" | cmp omit.json -
```

The degree-16384 memory-only test may be repeated with C++17, GMP
and Linux prlimit. It ran no factor products. Its output fields are
number of shapes, largest packed product in words, VmPeak KiB and
peak RSS KiB. The cold plan uses the observed values in
memory16384.txt. The recorded model charges those peak virtual
bytes plus padded live coefficients, another full packed product
and 48 MiB reserve, and requires a 16 MiB margin below the process
cap.

```bash
scratch="$(mktemp -d)"
c++ -O3 -std=c++17 memory16384.cpp -lgmpxx -lgmp -o "$scratch/memory16384"
timeout -k 1 25 prlimit --as=402653184:402653184 -- "$scratch/memory16384"
```

On the original calibrated host, regenerate the bounded fallback
with the committed plan. On another host, calibrate memory first.
The worker enforces a 384 MiB hard address-space cap for every
numerical process. The outer guard is 900 seconds and all
evaluations are serial. A stop leaves unsealed intervals open.

```bash
c++ -O3 -std=c++17 ancestor/progression_seams.cpp -lgmpxx -lgmp -o "$scratch/progression_seams"
timeout -k 5 900 python3 -B lanes.py run --binary "$scratch/progression_seams" --out "$scratch"
python3 -B lanes.py fold --receipts "$scratch"/tile-[0-9][0-9].json | cmp fold.json -
```

The scope is solely the block-33 smaller-factor lane cover of the
original signed window. The signed window remains open.
