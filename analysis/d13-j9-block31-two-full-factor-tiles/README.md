# Block-31 continuation, original D=13 j=9 (1,17)

This batch covers two authorized tiles of the authentic block-31 factor
progression p(i) = 296728570193 + 93024 i. It inherits the fixed-U signed
window, height, allocation edges, exact-order stock and projection mask
from the predecessor. Every p(i) has residues 17 modulo 32, 5 modulo 9
and 1 modulo 323. Both endpoints of each tile and its four residue
classes were checked. Unit product gcd excludes every genuine candidate
whose block-31 prime belongs to the tile, regardless of which prime is
smaller. No native clips were scanned.

| Tile | Half-open factor indices | Inclusive factor endpoints | Main wall seconds | Main peak RSS (KiB) |
|---|---|---|---:|---:|
| 0 | [16777233,285212689) | 1857413892785 to 26828353658705 | 5.014191 | 250772 |
| 1 | [285212689,553648145) | 26828353751729 to 51799293517649 | 4.884071 | 250772 |

Both exact tile gcds and the combined product gcd are 1. Each main
product at degree 16384 has 268435456 terms and four complete disjoint
index classes modulo 4. Each class was recomputed at degree 8192 on
its own arithmetic progression of 67108864 terms. The product of the
four numeric residues matched the full numeric residue. Independent
scalar multiplication checked the first and last full interpolation
groups of each product. Retiling changes the decomposition and keeps
the same interpolation engine.

The main and retiling engine times summed to 14.563866 s for tile 0
and 13.744286 s for tile 1. This excludes wrapper setup and the scalar
checks. Individual retiling processes peaked at 128632 KiB or below.
All evaluations were serial, with the 384 MiB address-space cap per
numeric subprocess and one 900-second guard. Degree 32768 was never
run in this batch.

The authenticated coverage is [0,553648145) and
[3758096384,4016943376). The sole block-31 gap is
[553648145,3758096384), containing 3204448239 progression addresses.
Both omission controls reopen exactly the removed tile. The whole-
branch gcd is null and the original signed window remains open. Any
remaining nonunit should be resolved using the authenticated factor
allocation and original quotient, height and signed square equations.

The next two eligible tiles are [553648145,822083601) and
[822083601,1090519057), serially at degree 16384 with the same cap and
guard. Their endpoints are 51799293610673 to 76770233376593 and
76770233469617 to 101741173235537. Budget about 30 seconds of observed
engine work for an analogous pair with complete retiling, subject to
the guard. No result for those tiles is asserted.

## Check receipts without replaying products

Requires Python 3. In the original input directory, extract this ZIP
into D13_j9_factor_tiles. Use the two existing predecessor source ZIPs
and their identically named unpacked directories (without the _source
suffix). The inputs from the old seal are accessed read-only. The
driver verifies the exact calibration ZIP, predecessor ZIP, native
projection and stock archive hashes.

```bash
stage=D13_j9_factor_tiles
(cd "$stage" && sha256sum -c SHA256SUMS)
args=(--calibration D13_j9_factor_calibration_source.zip
      --cal-dir D13_j9_factor_calibration
      --predecessor D13_j9_factor_min_source.zip
      --prior D13_j9_factor_min
      --projection D13_fixed_U_qp3_cross_phase_compression.zip
      --stock-seal D13_fixed_U_qp3_j10_s1_sign17_seventeenth_raw.zip)
python3 -IB "$stage/tiles.py" fold "${args[@]}" \
  --receipts "$stage/tile-0.json" "$stage/tile-1.json" | cmp "$stage/fold.json" -
python3 -IB "$stage/tiles.py" fold "${args[@]}" \
  --receipts "$stage/tile-1.json" | cmp "$stage/omit-0.json" -
python3 -IB "$stage/tiles.py" fold "${args[@]}" \
  --receipts "$stage/tile-0.json" | cmp "$stage/omit-1.json" -
```

The compact receipts contain both numeric products and seam digests.
Fold verifies the tile partition, reconstructs exact scalar seams and
compares the stored primary and retiled products. To fully regenerate
the numeric results later, prepare a fresh empty output directory and
run the following (requires C++17, GMP and Linux prlimit):

```bash
replay="$(mktemp -d)"
c++ -O3 -std=c++17 D13_j9_factor_calibration/progression_seams.cpp \
  -lgmpxx -lgmp -o "$replay/progression_seams"
timeout -k 5 900 python3 -IB "$stage/tiles.py" run "${args[@]}" \
  --binary "$replay/progression_seams" --out "$replay"
cmp "$stage/tile-0.json" "$replay/tile-0.json"
cmp "$stage/tile-1.json" "$replay/tile-1.json"
```
