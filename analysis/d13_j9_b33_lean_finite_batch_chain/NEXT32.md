# D13 j=9 block-33 finite receipt chain

The local text delta extends the existing #2991 and #2996 Lean patches. It contains Lean and the exporter, and generates the 32 literal constants from the compact public inputs at replay. Apply the three patches in an empty directory.

```sh
git apply --whitespace=error /path/to/D13-j9-block33-six-lean.patch
git apply --whitespace=error /path/to/D13-j9-block33-round24-lean.patch
git apply --whitespace=error /path/to/D13-j9-block33-next32-lean.patch
cd D13-j9-block33-six-lean
bash replay_next32.sh /path/to/pinned-next32-inputs
```

Use the included Elan marker or set `LEAN` to the full path of a Lean Std 4.28.0 release binary. Replay is offline with a local copy of the compact public files. To obtain precisely those files, save the following from the immutable head. Only these JSON files and the manifest are read. The replay runs none of the published scripts.

```sh
source_url=https://raw.githubusercontent.com/Samsen879/a303656/08bcccce3c09e63e5299ad3080d3f88ed10ae879/analysis/d13_j9_factor33_next32
mkdir -p pinned-next32-inputs
curl -fsSL "$source_url/SHA256SUMS" -o pinned-next32-inputs/SHA256SUMS
echo 'cb8f222ca3f91a30fd78fa4beaab5212c4d8c05645f01470ce5226bf746c2fb1  pinned-next32-inputs/SHA256SUMS' | sha256sum -c
for name in plan fold omit controls $(seq -f 'tile-%02g' 0 31); do
  curl -fsSL "$source_url/$name.json" -o "pinned-next32-inputs/$name.json" || exit
done
bash replay_next32.sh pinned-next32-inputs
```

| Input | Immutable PR head | SHA-256 pin |
| --- | --- | --- |
| #2991 carry source | `fd82b364060fc7088691f68b7b1c86ac1e089604` | Source archive `813bfca40c46d803647f19145d292d00cf4d46edc9d8e5b594a7673d04d681b1` |
| #2996 manifest | `e0245aa90e0752779e85f1c877278c81b6a7c7a9` | `a601743bb3346e429c41d40175a5673140b30c30765b54ddbe4de05d8ca3d4cb` |
| #2996 carry fold file | same #2996 head | `cfb82443ccc8a6cff36ded2214c84b13a4ef014d678ee4606a51ce7423cba571` |
| #3001 manifest | `08bcccce3c09e63e5299ad3080d3f88ed10ae879` | `cb8f222ca3f91a30fd78fa4beaab5212c4d8c05645f01470ce5226bf746c2fb1` |

The local #2991 and #2996 patch hashes are respectively `4838eb34f21a979d43eb9c4d33842993adcf717371ece501889fc83033023bd6` and `9d9722c9c7a8042484782d95a7519571e209c3e40f67c71c248ba791fe2fb19a`. The exporter authenticates the #3001 plan and receipt byte hashes, the handoff to the #2996 fold, each tile's lane and physical endpoints, and the ordered union under each published fold. It also checks the lowercase hexadecimal SHA-256 of each resulting numeric fold.

| Input | Receipts | Covered | Remaining | Numeric fold SHA-256 |
| --- | ---: | ---: | ---: | --- |
| #2991, #2996 and #3001 | 63 | 4,227,858,432 | 6,483,970,631 | `87c57eaaea1e1b53526e1e279e4722726fe6258fd8816c40c4e57ee7c28b0b01` |
| Omit #3001 tile 00 | 62 | 4,160,749,568 | 6,551,079,495 | `9843572188837042527a9a2b38a6ac8a0e5681465af18f56058abb5049e067ca` |

Lean verifies both numeric folds and gcds of one, exact half-open intervals, and the totals. The omission restores precisely lane 3's `[201326592,268435456)` in addition to its existing tail gap. Every other lane's gaps stay unchanged. Raising tile 00's residue by one preserves its clip identity and fails exact fold equality in Lean. The same change to the source JSON is rejected by its published byte pin. The whole-lane unit reporter rejects both lists on each lane.

A `BatchChain.Batch` carries a stop and receipt list. `check_sound` lifts a successful chain check to validity and a unit fold for the concatenated receipts. `combine_append` lets a caller reuse a proved prefix fold, as `resumed_fold` does with #2996. `faithful_iff` reduces the semantic premise on the union to a premise on each batch. Under those premises, `divisor_requires_gap` places every divisor with a valid lane address in the computed complement. Appending a new batch uses the same interface.

The manifest identifies the published bytes. Provenance of the raw receipts, GMP faithfulness to the true progression products, and the original squared equations and source-to-lane assumptions remain external. Replay folds supplied residues only. The block-33 branch and the full j=9 exclusion remain open.
