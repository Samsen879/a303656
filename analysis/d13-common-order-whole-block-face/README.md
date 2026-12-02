# Offline replay

Run this after extracting the archive into one directory.

```bash
python3 -I -B unpack_pins.py
sha256sum -c SHA256SUMS
python3 verify_common_order_bridge.py D13_fixed_U_shallow_top_complement.zip D13_fixed_U_linked_slopes_13adic.zip
```

Python uses only its standard library. The nested archives are byte-pinned.
Expected whole-block ledger SHA-256 `6c44473c192a727330422667c93cd182680246db54c08ad9292bed8b15dd3b69`.
See PROOF.md for scope and exact unresolved divisor strata.
