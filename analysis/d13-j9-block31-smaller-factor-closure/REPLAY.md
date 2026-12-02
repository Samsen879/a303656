# Replaying the block-31 branch fold

Run from the original input directory. Extract this source package into
D13_j9_factor_close. Use the four earlier source ZIPs with their matching
unpacked directories. None of the stock archives or native clips are
embedded in this increment. The verifier checks immutable input and
receipt bytes, exact scalar seams, numeric class partitions and genuine
factor endpoints.

```bash
stage=D13_j9_factor_close
(cd "$stage" && sha256sum -c SHA256SUMS)
args=(--six D13_j9_factor_six_source.zip
      --six-dir D13_j9_factor_six
      --previous D13_j9_factor_tiles_source.zip
      --prev-dir D13_j9_factor_tiles
      --calibration D13_j9_factor_calibration_source.zip
      --cal-dir D13_j9_factor_calibration
      --predecessor D13_j9_factor_min_source.zip
      --prior D13_j9_factor_min
      --projection D13_fixed_U_qp3_cross_phase_compression.zip
      --stock-seal D13_fixed_U_qp3_j10_s1_sign17_seventeenth_raw.zip)
python3 -IB "$stage/close.py" fold "${args[@]}" \
  --receipts "$stage"/tile-[0-5].json | cmp "$stage/fold.json" -
python3 -IB "$stage/close.py" fold "${args[@]}" \
  --receipts "$stage"/tile-[0-4].json | cmp "$stage/omit-short.json" -
```

To regenerate the six numeric receipts instead of folding them, use
an empty output directory, Python 3, C++17, GMP and Linux prlimit.
The replay includes the full set of four residue classes for each
primary product, including the shortened one.

```bash
replay="$(mktemp -d)"
c++ -O3 -std=c++17 D13_j9_factor_calibration/progression_seams.cpp \
  -lgmpxx -lgmp -o "$replay/progression_seams"
timeout -k 5 900 python3 -IB "$stage/close.py" run "${args[@]}" \
  --binary "$replay/progression_seams" --out "$replay"
for i in 0 1 2 3 4 5; do
  cmp "$stage/tile-$i.json" "$replay/tile-$i.json"
done
```
