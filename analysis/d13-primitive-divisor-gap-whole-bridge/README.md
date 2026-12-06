# Offline verification

Run this after extracting the archive into one directory.

```bash
python3 -I -B unpack_parent.py
sha256sum -c SHA256SUMS
python3 verify_divisor_gap.py D13_fixed_U_common_order_bridge.zip
```

The checker uses the Python standard library and pins all ancestor inputs.
It verifies the two original anchors and the 12 new split assignments.
It leaves the preceding whole-block search to its frozen certificate.

Expected new terminal ledger SHA-256:
`012add08bd172ea62102bd1bb33437d68470fdbaa0ef2c3add7675631f26320f`.
