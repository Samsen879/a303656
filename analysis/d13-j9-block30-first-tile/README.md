# Tight factor intervals and one block-30 tile, D-13 j=9 (1,17)

## Exact endpoint argument

Write e = Fxy with F = 44207255603145529268429377537, x the smaller
factor in block 30 or 33, and y in block 31. The inclusive original
bounds on e and the exact signed progression for u = e/F are in
bounds.json. The signed first and last values of u are

    L = 136908315864042726528473562257
    U = 139852715053901899646028895601.

The signed conditions give y = 56849 modulo 93024 regardless of the
factor ordering. The completed block-31 cover excludes all such
factors through 373968869086193, so y is at least 373968869179217.
The immediate upper bound on x is floor(U/y_min). For each block the
smaller-factor residue is 1 modulo its step d. With x_0 its old first
term, round floor(U/x_0) down on the y progression to y_max. The new
lower bound for x is the first term at or above both the certified
prime floor and ceil(L/y_max). Its value is unchanged for both blocks.

For an exact stronger upper endpoint, consider y in increasing
progression order. The signed progression is u = L modulo
37192366944. For any fixed y, merge x = L/y modulo that stride with
x = 1 modulo d using the generalized CRT. Incompatible columns are
skipped, including the genuine modulo-27 incompatibilities in
block 33. Test the compatible x values in descending order, with

    max(x_min, ceil(L/y), incumbent+1) <= x <= min(y-1, floor(U/y)).

A projected pair is checked using the original pinned aligned index
mask. As soon as y times (incumbent+1) exceeds U, no later column
can improve the incumbent. The two boundary witnesses for each
block certify that the displayed interval is the exact hull under
these necessary arithmetic tests.

| Block | Step | First x | Last x | Progression count | Removed from former hull |
|---|---:|---:|---:|---:|---:|
| 30 | 5472 | 296728551649 | 373968203825665 | 68287915804 | 121577 |
| 33 | 16416 | 296728557121 | 373968173576449 | 22762636759 | 42368 |

The upper endpoint proof takes 7151 and 7476 cofactor columns and
only 73 and 79 improving factor-pair checks, respectively. The
immediate height ceiling alone would remove 15 and 5 addresses.
The hull can contain holes. It requires no primality or stock
divisibility test on the endpoint witnesses. The original e = Fxy,
integer quotient N/e, height and both signed square conditions
remain in force for actual candidates.

## Measured block-30 tile

The only product tile covers indices [0,268435456) on the updated
block-30 progression, from 296728551649 through 1765607361409
inclusive. Its product has exact gcd 1 with authenticated block 30.
The four disjoint index classes modulo 4, recomputed at degree 8192,
exactly reproduce the degree-16384 primary residue. Both endpoint
groups of each computation matched independent scalar multiplication.
Retiling uses the same interpolation engine with a different partition.

The primary took 1.581 seconds and peaked at 96540 KiB RSS. The
five serial arithmetic evaluations took 4.197 seconds in total.
The modulus is 1351 bits. The inherited 384 MiB address-space limit
and the 900-second outer guard were in force. Degree 32768 remains
uncalibrated on block 30.

The remaining interval of block 30 is [268435456,68287915804).
Block 33 retains [0,22762636759). The signed window stays open.
The block-31 products were authenticated by their sealed receipts
and independent scalar seam checks. No prior interpolation product,
native clip or block-33 product was run.

- Bounds receipt SHA-256
  3ae22285b41ccd1cd280a9a6d2657f60447c1a10f927375d51c738ca83cbd0ec
- Tile receipt SHA-256
  8496e932ba466e82127234f2cf3b546fae3b473ab5bb88cc537dc22072d18ebf
- Tile product SHA-256 (lowercase hex encoding)
  2d8554349e72d98f855a1527702795fa4927cb56ac30f2d4bc9914e790954be9
- Cold tile fold SHA-256
  682780f59de631fda19c313aea2f10c86a7c98cd219a0756db8edd8e80f8d874

## Replay

Extract into D13_j9_factor30_first and run from the original input
directory with the preceding pinned sources and their unpacked
directories. Raw archives are not embedded here.

```bash
stage=D13_j9_factor30_first
(cd "$stage" && sha256sum -c SHA256SUMS)
args=(--close-zip D13_j9_factor_close_source.zip
      --close-dir D13_j9_factor_close
      --six D13_j9_factor_six_source.zip --six-dir D13_j9_factor_six
      --previous D13_j9_factor_tiles_source.zip --prev-dir D13_j9_factor_tiles
      --calibration D13_j9_factor_calibration_source.zip --cal-dir D13_j9_factor_calibration
      --predecessor D13_j9_factor_min_source.zip --prior D13_j9_factor_min
      --projection D13_fixed_U_qp3_cross_phase_compression.zip
      --stock-seal D13_fixed_U_qp3_j10_s1_sign17_seventeenth_raw.zip)
python3 -IB "$stage/first.py" bounds "${args[@]}" | cmp "$stage/bounds.json" -
python3 -IB "$stage/first.py" check "${args[@]}" --out "$stage/tile.json" | cmp "$stage/check.json" -
```

To regenerate the one numeric product and retile, use a fresh output
directory with C++17, GMP and Linux prlimit.

```bash
replay="$(mktemp -d)"
c++ -O3 -std=c++17 D13_j9_factor_calibration/progression_seams.cpp \
  -lgmpxx -lgmp -o "$replay/progression_seams"
timeout -k 5 900 python3 -IB "$stage/first.py" run "${args[@]}" \
  --binary "$replay/progression_seams" --out "$replay/tile.json"
cmp "$stage/tile.json" "$replay/tile.json"
```
