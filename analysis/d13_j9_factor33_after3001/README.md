# Block-33 continuation after #3001

This is a single serial batch capped at 32 degree-8192 tiles for
D13 j=9, key (1,17), block 33. It starts at lane 3, index 469762048,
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
- The immediate [#3001](https://github.com/Samsen879/a303656/pull/3001)
  checkpoint uses manifest
  `cb8f222ca3f91a30fd78fa4beaab5212c4d8c05645f01470ce5226bf746c2fb1`
  and fold
  `0b8d7c53ffbc025756c1ecde0c1657e328bf4f19662b4c934b1cafac6b732443`.
  It carries 4227858432 covered addresses and 6483970631 open.
  The adapter verifies the exact 32 predecessor receipts and their cumulative fold.

The 32-tile schedule has SHA-256
`34e592fec3b63795709e8c50bbcb80a8b749e4e18ac099c7f272cad831e74a5e`.
The preflight and fold replay authenticate prior arithmetic by receipt.
The approved engine computes only the newly scheduled intervals.

## Receipt replay

From this directory provide the three pinned source directories.

```bash
set -euo pipefail
args=(--prior /path/to/six --round24 /path/to/round24 --next32 /path/to/next32)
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

All 32 scheduled tiles sealed with gcd 1. The 160 engine calls used
246.260 seconds of engine time and 257.280 elapsed tile seconds including
checks. Peak engine RSS was 141288 KiB. The batch added 2147483648 addresses
and the cumulative ledger contains 95 distinct seals. The signed window
is open, with 4336486983 addresses remaining and a null whole-branch gcd.

| Lanes | New indices | Remaining gap |
|---|---|---|
| 2 | [603979776,872415232) | [872415232,1338978633) |
| 13, 12, 5, 4, 15 | [536870912,805306368) | [805306368,1338978633) |
| 3 | [469762048,738197504) | [738197504,1338978633) |
| 14 | [469762048,738197504) | [738197504,1338978632) |

The next cursor is lane 3 at index 738197504, rotation slot 6.
Removing actual tile 00 reopens exactly the added interval
[469762048,536870912) on lane 3. The other lanes are unchanged.
The duplicate, counterfeit scalar seam and expired-lease controls pass.

- Cumulative fold SHA-256
  `0b741ed9c172a9dd857edbd64e39ec0bd503d3707199e3249e66de6565b2c222`
- Covered numeric product SHA-256
  `09fa8d86689c1fd199de67b0f92060ea5a92666be710d06d7f0f7850a29f3a5d`
- Omission fold SHA-256
  `0e59df2dbdb5ae5a968ff1b9a50723f1558dd7df0b619b33cabeb72fea80241b`
- Controls SHA-256
  `e99153d4dd6fe34d052ddcd75e2853513d43d81ad7faa6b31fec6acae91a3835`

The `measurements.json` record binds the private serial run log to the
actual receipt hashes through `capture.py`. All arithmetic receipts in
this increment are plain JSON and included here.
