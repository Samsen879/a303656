# Block-33 continuation from 0b741ed9

This is a single serial batch capped at 32 degree-8192 tiles for
D13 j=9, key (1,17), block 33. It starts at lane 3, index 738197504,
rotation slot 6, and follows the unchanged order
3, 14, 2, 13, 12, 5, 4, 15. All lane-index intervals are half-open.
The arithmetic cap is 384 MiB per engine and the original outer lease
is 900 seconds. Every sealed primary must match the four exact
degree-4096 tiles formed by interleaving the four residue classes
of its index interval. The pinned engine and receipt checker also
check the literal scalar endpoint products. A nonunit stops the batch.

## Pinned dependencies

- [#2988](https://github.com/Samsen879/a303656/pull/2988) commit
  `23bdadf34e1cb363b71da8996e6250a1bf5afd5d` gives the original signed
  block-33 arithmetic and lane geometry.
- [#2991](https://github.com/Samsen879/a303656/pull/2991) commit
  `fd82b364060fc7088691f68b7b1c86ac1e089604` supplies the six-tile carry-in
  in `analysis/d13_j9_factor33_six_tiles`. Source package SHA-256
  `813bfca40c46d803647f19145d292d00cf4d46edc9d8e5b594a7673d04d681b1`.
- The round24 carry-in uses manifest
  `a601743bb3346e429c41d40175a5673140b30c30765b54ddbe4de05d8ca3d4cb`
  and fold
  `cfb82443ccc8a6cff36ded2214c84b13a4ef014d678ee4606a51ce7423cba571`.
- The [#3001](https://github.com/Samsen879/a303656/pull/3001)
  checkpoint uses manifest
  `cb8f222ca3f91a30fd78fa4beaab5212c4d8c05645f01470ce5226bf746c2fb1`
  and fold
  `0b8d7c53ffbc025756c1ecde0c1657e328bf4f19662b4c934b1cafac6b732443`.
  It carries 4227858432 covered addresses and 6483970631 open.
- The immediate after3001 carry-in uses manifest
  `d9095552ec28ea04550fb60fe85133b9e4548fc46fc74cd8de90fe723dd1d8e4`
  and cumulative fold
  `0b741ed9c172a9dd857edbd64e39ec0bd503d3707199e3249e66de6565b2c222`.
  It has 6375342080 covered addresses and 4336486983 open.
  The adapter verifies its 32 sealed receipts and reconstructs the full carry-in.

The 32-tile schedule has SHA-256
`99d3f92dbb8d18d62762cf46f4b70ec7f350168f89d415ace6a8aa53d96fd1bb`.
The preflight and fold replay authenticate prior arithmetic by receipt.
The approved engine computes only the newly scheduled intervals.

## Receipt replay

From this directory provide the four pinned source directories.

```bash
set -euo pipefail
args=(--prior /path/to/six --round24 /path/to/round24 --next32 /path/to/next32 --after3001 /path/to/after3001)
sha256sum --quiet -c SHA256SUMS
python3 -B checkpoint.py plan "${args[@]}" | cmp plan.json -
python3 -B preflight.py "${args[@]}" | cmp preflight.json -
python3 -B checkpoint.py fold "${args[@]}" --receipts tile-[0-9][0-9].json | cmp fold.json -
receipts=()
for f in tile-[0-9][0-9].json; do
  if [ "$f" != tile-00.json ]; then receipts+=("$f"); fi
done
python3 -B checkpoint.py fold "${args[@]}" --receipts "${receipts[@]}" | cmp omit.json -
python3 -B controls.py "${args[@]}" tile-[0-9][0-9].json | cmp controls.json -
```

The controls remove an actual tile, reject an actual duplicate and
a changed scalar seam, and check recovery of a prefix under an
expired boot-bound lease. No engine runs during this receipt replay.

For a new independent numerical replay in an approved private
spool, use C++17, GMP, Python 3 and Linux prlimit.

```bash
spool="$(mktemp -d)"
c++ -O3 -std=c++17 /path/to/six/ancestor/progression_seams.cpp -lgmpxx -lgmp -o "$spool/progression_seams"
timeout -k 5 900 python3 -B checkpoint.py run "${args[@]}" --binary "$spool/progression_seams" --out "$spool"
python3 -B checkpoint.py cursor "${args[@]}" --out "$spool"
```

## Sealed result

All 32 scheduled tiles sealed with gcd 1. The 160 engine calls took
243.402 seconds of engine time and 254.418 elapsed tile seconds
including checks. Peak engine RSS was 141364 KiB. The batch added 2147483648
addresses, for 8522825728 covered and 2189003335 remaining. The cumulative
ledger has 127 distinct receipts. The signed window remains open and the
whole-branch gcd is null.

| Lane | New indices | Remaining gap |
|---|---|---|
| 2 | [872415232,1140850688) | [1140850688,1338978633) |
| 13 | [805306368,1073741824) | [1073741824,1338978633) |
| 12 | [805306368,1073741824) | [1073741824,1338978633) |
| 5 | [805306368,1073741824) | [1073741824,1338978633) |
| 4 | [805306368,1073741824) | [1073741824,1338978633) |
| 15 | [805306368,1073741824) | [1073741824,1338978633) |
| 3 | [738197504,1006632960) | [1006632960,1338978633) |
| 14 | [738197504,1006632960) | [1006632960,1338978632) |

The next cursor is lane 3 at index 1006632960, rotation slot 6.
Omitting actual tile 00 reopens exactly lane 3 [738197504,805306368).
The duplicate, counterfeit scalar seam and expired-lease controls pass.
The expired lease preserves the authenticated cursor without starting
an engine. The resource receipt binds the run log to all new receipt bytes.

- Cumulative fold SHA-256
  `6b6df01b17252c0296811923c71f47d381481e26a07e9759f6461efd1042f941`
- Covered numeric product SHA-256
  `74f6f9ad944f1a0862e995ed5657ef36ab2c682037ee21324aae58e468bff3c1`
- Omission fold SHA-256
  `3c42cd55c7416ddf350022ca0187e0a551d0d5259eca1d250a132f8142b3d6d0`
- Controls SHA-256
  `c174b9632153f4b9cf05e03fe116ccd75fd321bb7fb04ff98ed789398b39813b`
