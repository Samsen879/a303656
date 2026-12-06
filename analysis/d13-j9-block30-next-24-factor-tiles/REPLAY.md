# Replaying the compact block-30 continuation

Extract this package into a fresh directory. The read-only replay
requires Python 3 and the included compact numeric commitments. It
needs neither raw stock inputs nor native projection archives. The
signed scope and tightened endpoint come from the pinned preceding
arithmetic certificate. The 17 carry-in products are authenticated
individually and folded to the committed residue before any new tile
is accepted.

```bash
set -euo pipefail
sha256sum -c SHA256SUMS
python3 -B batch.py fold --receipts tile-[0-9][0-9].json | cmp fold.json -
omit="$(python3 -c 'import json; print(json.load(open("omission.json"))["file"])')"
keep=()
for receipt in tile-[0-9][0-9].json; do
  if [ "$receipt" != "$omit" ]; then keep+=("$receipt"); fi
done
python3 -B batch.py fold --receipts "${keep[@]}" | cmp omit.json -
```

Each replay independently recomputes both scalar seams of every main
and retile product, multiplies the four disjoint numeric residues and
checks the gcd and exact endpoints. Its fast cold path uses the
recorded modular residues. The command below regenerates all five
products of a selected new tile under the same 384 MiB hard cap
before folding that tile. It needs C++17, GMP and Linux prlimit.

```bash
c++ -O3 -std=c++17 progression_seams.cpp -lgmpxx -lgmp -o progression_seams
timeout -k 5 900 python3 -B batch.py fold --binary ./progression_seams --receipts tile-00.json
```

For a fresh bounded run on a different host, first exercise the
included memory-only GMP shape probe. Its output fields are number
of shapes, largest packed-product words, VmPeak KiB and RSS KiB.
The committed admission calculation adds 206595928 bytes of
coefficient, packed-output and framework reserves to 1024 times
the observed VmPeak field. Proceed only with a prediction below
368 MiB and initial observations comparable to the pinned
calibration. The hard address-space cap applies throughout.

```bash
c++ -O3 -std=c++17 memory.cpp -lgmpxx -lgmp -o memory
timeout -k 1 25 prlimit --as=402653184:402653184 -- ./memory
scratch="$(mktemp -d)"
timeout -k 5 900 python3 -B batch.py run --binary ./progression_seams --out "$scratch"
```

Only new receipt files actually sealed by a replay may be folded. A
timeout, pressure cutoff, nonunit, or failed exact check leaves all
unsealed indices open.
