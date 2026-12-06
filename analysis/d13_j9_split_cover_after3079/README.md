# D13 j=9 split-cover continuation after #3079

The original signed keys (111361,1) and (28033,1) are excluded.
This leaves 22 open keys in the original 74-key scope.

| Key | Mod-17 depth | Live bands | Inherited bands | Through mod 59 | Through mod 67 |
|---|---:|---:|---:|---:|---:|
| (111361,1) | 0 | 60 | 52 | 33,574 | 9,982 |
| (28033,1) | 2 | 17 | 4 | 37,465 | 11,159 |

The exact combined 21,141 stock tests fit under 30,000.
All scalar and product gcds are 1. The inherited bands cover
114,448,622,718 and 34,972,828,930 original signed addresses,
respectively. No new prime was used.

## Pinned inputs and replay

Start from [the exact #3079 package](https://github.com/Samsen879/a303656/blob/90b1c3410a907218d8229e50a39d187f4a221d5a/analysis/d13_j9_compact_mod67_continuation/README.md).
Use its compact native input directory and predecessor packages.
`--prior-3079` supplies its replay, continuation, collective
receipt and projection digests. Both #3078 and #3079 complete
prior key projections are verified from their combined receipts
without requiring duplicate files.

```sh
set -o pipefail
sha256sum -c SHA256SUMS
set -- --inputs /path/to/inputs --prior-3035 /path/to/3035 --prior-3038 /path/to/3038 --prior-3041 /path/to/3041 --prior-3044 /path/to/3044 --prior-3048 /path/to/3048 --prior-3052 /path/to/3052 --prior-3056 /path/to/3056 --prior-3059 /path/to/3059 --prior-3061 /path/to/3061 --prior-3063 /path/to/3063 --prior-3068 /path/to/3068 --prior-3073 /path/to/3073 --prior-3078 /path/to/3078 --prior-3079 /path/to/3079
python3 -B replay.py "$@" --count-only
python3 -B replay.py "$@" --product-only | cmp receipt.json -
python3 -B replay.py "$@" --product-only --projection-digests | cmp projection_digests.json -
```

Use `--product-only --key 111361 1` or
`--product-only --key 28033 1` to emit the complete signed
projection and check its SHA-256 against `projection_digests.json`.
The combined receipt contains all live and inherited orientation
records, stock products and candidate digests. Omitting the mode
flag repeats the scalar tests for the two admitted signed keys.

## Native gate and stock scope

The pinned fold must reproduce #3079's exact input ledger before
its receipt retires both signs of 55969. The resulting 24-key
ledger is used unchanged by the native selection engine. Only
the next two current keys are traversed. The existing gate order
is 29, 53, 43, 59, 67. The exact band histograms are computed in
one sparse pass. The receiver table at 67 is independently
reconstructed from the cleared radicands and matched to #3079.
Each actual denominator divides N and is a unit at 67 below the
floor for residual prime factors. The engine uses the authenticated
depth-two mod-17 branch for (28033,1).

| Key | Stock cover | Bands | Candidates | Product gcd |
|---|---|---:|---:|---:|
| (111361,1) | {29} | 52 | 8,677 | 1 |
| (111361,1) | {30} | 4 | 654 | 1 |
| (111361,1) | {30,33} | 4 | 651 | 1 |
| (28033,1) | {31} | 17 | 11,159 | 1 |

In native band residue 77 of (111361,1), deleting block 30
from the actual cover {30,33} leaves the singleton (30) unhit.
Deleting block 33 leaves (29,33), (31,33) and (33,35) unhit in
both orientations. The actual cover verifier rejects both deletions.

The engine binds stock ownership to the exact original N/E.
A nonunit would trigger literal N/e and both original integer
square tests when integral. No nonunit occurred. Independent
product arithmetic reconstructs every scalar stream and both
projection digests without repeating individual stock gcds.
