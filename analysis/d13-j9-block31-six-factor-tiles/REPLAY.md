# Replay the block-31 continuation

Run from the original input directory. Extract this ZIP into
D13_j9_factor_six. Use the three existing predecessor source ZIPs and
their matching unpacked directories (without the _source suffix).
No stock or archive bytes are embedded in this increment. The batch
driver verifies the byte pins of all inherited archives, the two
earlier full receipts, the shortened final receipt, and the pinned
initial product. It checks the original signed projection and exact
factor interval before allowing any product call.

```bash
stage=D13_j9_factor_six
(cd "$stage" && sha256sum -c SHA256SUMS)
args=(--previous D13_j9_factor_tiles_source.zip
      --prev-dir D13_j9_factor_tiles
      --calibration D13_j9_factor_calibration_source.zip
      --cal-dir D13_j9_factor_calibration
      --predecessor D13_j9_factor_min_source.zip
      --prior D13_j9_factor_min
      --projection D13_fixed_U_qp3_cross_phase_compression.zip
      --stock-seal D13_fixed_U_qp3_j10_s1_sign17_seventeenth_raw.zip)
python3 -IB "$stage/batch.py" fold "${args[@]}" \
  --receipts "$stage"/tile-[0-5].json | cmp "$stage/fold.json" -
python3 -IB "$stage/batch.py" fold "${args[@]}" \
  --receipts "$stage"/tile-[01345].json | cmp "$stage/omit-2.json" -
```

The fold reconstructs every scalar seam from its literal factor
progression, compares complete retile residues, checks the certified
gcds and recomputes exact disjoint coverage. To regenerate the numeric
products later, use a fresh output directory with a C++17 compiler,
GMP, Linux prlimit and Python 3.

```bash
replay="$(mktemp -d)"
c++ -O3 -std=c++17 D13_j9_factor_calibration/progression_seams.cpp \
  -lgmpxx -lgmp -o "$replay/progression_seams"
timeout -k 5 900 python3 -IB "$stage/batch.py" run "${args[@]}" \
  --binary "$replay/progression_seams" --out "$replay"
for i in 0 1 2 3 4 5; do
  cmp "$stage/tile-$i.json" "$replay/tile-$i.json"
done
```
