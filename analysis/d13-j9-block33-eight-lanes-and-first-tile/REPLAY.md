# Raw-archive-free public replay

Extract this compact package into a fresh directory. The exact
closed-branch statuses, earlier hull, stock and phase commitments
are pinned in first.py. Cold replay reconstructs the original
quotient dividend, the CRT lane bounds and the actual numeric tile
receipt from the bundled data. It requires no raw stock archive,
prior engine reruns or native clips.

```bash
set -euo pipefail
sha256sum -c SHA256SUMS
python3 -B first.py scope | cmp scope.json -
python3 -B first.py plan | cmp plan.json -
python3 -B first.py verify --out tile.json | cmp verify.json -
```

To reproduce the single tile's primary and all four retile products
on the calibrated host, use C++17, GMP and Linux prlimit.

```bash
replay="$(mktemp -d)"
c++ -O3 -std=c++17 progression_seams.cpp -lgmpxx -lgmp -o "$replay/progression_seams"
timeout -k 5 900 python3 -B first.py run --binary "$replay/progression_seams" --out "$replay/tile.json"
cmp tile.json "$replay/tile.json"
```

On a different host, first run the capped memory-only control.
The output is the number of probed shapes, largest packed product
in words, peak virtual memory in KiB and peak RSS in KiB. To
admit a fresh tile, add 155652608 bytes of explicit live coefficient
storage, packed buffers and reserves to 1024 times the measured
peak virtual memory. Require at least 16 MiB of margin under the
unchanged 384 MiB cap. Only the single degree-8192 tile is
authorized by this driver.

```bash
c++ -O3 -std=c++17 memory.cpp -lgmpxx -lgmp -o "$replay/memory"
timeout -k 1 25 prlimit --as=402653184:402653184 -- "$replay/memory"
```
