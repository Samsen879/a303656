# Replay

Extract this archive into D13_j9_factor30_scale and run from the
original input directory with the prior pinned ZIPs and their
corresponding unpacked source directories. This increment embeds no
raw stock archive or native clips.

```bash
stage=D13_j9_factor30_scale
(cd "$stage" && sha256sum -c SHA256SUMS)
args=(--close-zip D13_j9_factor_close_source.zip
      --close-dir D13_j9_factor_close
      --six D13_j9_factor_six_source.zip --six-dir D13_j9_factor_six
      --previous D13_j9_factor_tiles_source.zip --prev-dir D13_j9_factor_tiles
      --calibration D13_j9_factor_calibration_source.zip
      --cal-dir D13_j9_factor_calibration
      --predecessor D13_j9_factor_min_source.zip --prior D13_j9_factor_min
      --projection D13_fixed_U_qp3_cross_phase_compression.zip
      --stock-seal D13_fixed_U_qp3_j10_s1_sign17_seventeenth_raw.zip
      --first-zip D13_j9_factor30_first_source.zip --first-dir D13_j9_factor30_first
      --memory "$stage/memory.txt")
python3 -IB "$stage/scale.py" plan "${args[@]}" | cmp "$stage/plan.json" -
python3 -IB "$stage/scale.py" fold "${args[@]}" \
  --receipts "$stage"/tile-32768-[0-3].json | cmp "$stage/fold.json" -
python3 -IB "$stage/scale.py" fold "${args[@]}" \
  --receipts "$stage"/tile-32768-[023].json | cmp "$stage/omit-1.json" -
```

The included memory.txt is the observed memory-only control. To make
a fresh local observation, compile memory.cpp with C++17 and GMP,
then run it under the unchanged 384 MiB cap. Measured memory may vary
with the executable, allocator and GMP platform.

```bash
replay="$(mktemp -d)"
c++ -O3 -std=c++17 "$stage/memory.cpp" -lgmpxx -lgmp -o "$replay/memory"
timeout -k 1 25 prlimit --as=402653184:402653184 -- "$replay/memory"
```

To regenerate the four numeric receipts on the calibrated host,
use a fresh output directory and the recorded memory input. On a
different host, first perform the capped memory control and use its
output as the memory input for numerical admission.

```bash
c++ -O3 -std=c++17 D13_j9_factor_calibration/progression_seams.cpp \
  -lgmpxx -lgmp -o "$replay/progression_seams"
timeout -k 5 900 python3 -IB "$stage/scale.py" run "${args[@]}" \
  --binary "$replay/progression_seams" --out "$replay"
for i in 0 1 2 3; do
  cmp "$stage/tile-32768-$i.json" "$replay/tile-32768-$i.json"
done
```
