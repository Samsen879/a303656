# Block-33 clipped continuation from 6b6df01

This is a single serial batch capped at 32 degree-8192 tiles for
D13 j=9, key (1,17), block 33. It starts at lane 3, index 1006632960,
rotation slot 6, and rotates through
3, 14, 2, 13, 12, 5, 4, 15, skipping a lane once it reaches its
literal final address. Seven tiles end at their shorter lane boundaries. All lane-index intervals are half-open.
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
- The after3001 carry-in uses manifest
  `d9095552ec28ea04550fb60fe85133b9e4548fc46fc74cd8de90fe723dd1d8e4`
  and cumulative fold
  `0b741ed9c172a9dd857edbd64e39ec0bd503d3707199e3249e66de6565b2c222`.
  It has 6375342080 covered addresses and 4336486983 open.
- The immediate carry-in manifest
  `778c5b213ef15e1c7bf2de8ef47fedac98047bf3861c6777d6b171598c90c602`
  pins cumulative fold
  `6b6df01b17252c0296811923c71f47d381481e26a07e9759f6461efd1042f941`.
  It has 8522825728 covered addresses and 2189003335 open. The adapter
  verifies all 32 immediate predecessor receipts and reconstructs the
  full carry-in and its numeric product.

The 32-tile schedule has SHA-256
`97f386d87d7c11e23f8d186b134cfbe64c7f1f4604b56ab9d7212ad8318e9950`.
The preflight and fold replay authenticate prior arithmetic by receipt.
The approved engine computes only the newly scheduled intervals.

## Receipt replay

From this directory provide the five pinned source directories.

```bash
set -euo pipefail
args=(--prior /path/to/six --round24 /path/to/round24 --next32 /path/to/next32 --after3001 /path/to/after3001 --last /path/to/from_0b741ed9)
sha256sum --quiet -c SHA256SUMS
python3 -B checkpoint.py plan "${args[@]}" | cmp plan.json -
python3 -B shortened.py "${args[@]}" | cmp shortened-plan.json -
python3 -B shortened.py "${args[@]}" --receipts tile-[0-9][0-9].json | cmp shortened.json -
python3 -B checkpoint.py fold "${args[@]}" --receipts tile-[0-9][0-9].json | cmp fold.json -
omitted=$(python3 -B -c 'import json; print(json.load(open("controls.json"))["omitted_file"])')
receipts=()
for f in tile-[0-9][0-9].json; do
  if [ "$f" != "$omitted" ]; then receipts+=("$f"); fi
done
python3 -B checkpoint.py fold "${args[@]}" --receipts "${receipts[@]}" | cmp omit.json -
python3 -B controls.py "${args[@]}" tile-[0-9][0-9].json | cmp controls.json -
```

The controls omit the first shortest actual tile, reject a duplicate,
a changed scalar seam and a padded retile, and check recovery of a prefix under an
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
236.359 seconds of engine time and 247.156 elapsed tile seconds
including checks. Peak engine RSS was 141264 KiB. The 25 full tiles
and seven shortened tiles added 2125093119 addresses, for 10647918847
covered and 63910216 remaining. The cumulative ledger contains 159
distinct receipts. The whole-branch gcd is null.

| Lane | New indices | Remaining gap |
|---|---|---|
| 2 | [1140850688,1338978633) | None |
| 13 | [1073741824,1338978633) | None |
| 12 | [1073741824,1338978633) | None |
| 5 | [1073741824,1338978633) | None |
| 4 | [1073741824,1338978633) | None |
| 15 | [1073741824,1338978633) | None |
| 3 | [1006632960,1338978633) | None |
| 14 | [1006632960,1275068416) | [1275068416,1338978632) |

The next cursor is lane 14 at index 1275068416, rotation slot 7.
Each of the seven clipped intervals contains 63910217 addresses.
Their exact four retile lengths are 15977555, 15977554, 15977554,
and 15977554. The independently recomputed scalar seam residues
agree with every primary and retile for those intervals.

Omitting the first shortest sealed tile, tile 18, reopens lane 2
[1275068416,1338978633). Lane 14 retains its prior gap and all other
lanes remain covered. Duplicate, counterfeit scalar seam, padded
retile and expired-lease controls pass.

- Cumulative fold SHA-256
  `55197cba26a00dc4e628b0e29f8d565f86c0288072d7a2ecb63a07c46a0bcb14`
- Covered numeric product SHA-256
  `2499cdd4bf4fe0a81d39d044df5700a3396063154ecb1baeb3735bbfc971a54d`
- Omission fold SHA-256
  `f412952b982cf3cbe0d60abc68b96c849145a587e742bec1859a6e835a8dd61c`
- Exact shortened seam receipt SHA-256
  `1456c422b68b01bfd80118f6cc500735dc37019dc78f0d2afa8d6ec3abddc6dd`
- Controls SHA-256
  `88a147176947c0da149039a6583330f1ebe1b6b544ce8bfb6a619885768e0964`
