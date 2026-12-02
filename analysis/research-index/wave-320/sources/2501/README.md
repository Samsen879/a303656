# Offline verification

Unpack in a fresh directory and run:

```sh
sha256sum -c SHA256SUMS
python3 -B verify_nonunit_stock.py
```

The input axes.json is copied unchanged from D13_fixed_U_linked_slopes_13adic.zip.
The verifier also accepts that prior archive's path and pins both the archive and input hashes.

Expected exact receipt
`9e1b5e33183144c1e29060368fbe7f1ae911337175af1aa22d3d06bd1060b07c`.
