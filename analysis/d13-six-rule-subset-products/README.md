# Reusable exact subset products on the six native qp3 rules

The native product engine assigns each original address one exact rule mask. Products for arbitrary nonempty intersections or unions are recovered without modular inverses. The bounded replay concerns eight predefined windows, not an additional phase closure.

Run `sha256sum -c SHA256SUMS`. Recreate the prior inputs by following [#2691](https://github.com/Samsen879/a303656/pull/2691) for the exact caps ZIP and [#2719](https://github.com/Samsen879/a303656/pull/2719) to regenerate the cross-phase receipt, using its verifier's `--receipt qp3_cross_phase_receipt.json` option. Place the two files in the same directory, called `parent` below. The new verifier accepts that directory as an alternative to the sealed cross-phase ZIP. Both input file hashes are mandatory.

    c++ -O3 -std=c++17 fast_progression.cpp -lgmpxx -lgmp -o legacy
    python3 -IB verify_qp3_band_products.py parent ./legacy --expect qp3_band_products_receipt.json | diff -u ROOT_REPLAY.txt -

All 64 intersection and 64 union queries agree with literal multiplication. The genuine overlap atom is counted once, with its native nonunit unchanged. See PROOF.md for the theorem, resource bound and exact limits.
