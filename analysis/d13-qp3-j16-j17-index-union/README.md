# D13 signed fixed-U low-s qp3: union of strided address classes for j=16 and j=17

The two fresh replays reproduce all 138 previously open intervals and their actual terminal gcds. Each phase has five prior receipts and 69 new exclusions. The joint ledger now has 1,035 intervals outside the closed phases; this is not a closure of qp3 or all D13.

Use the exact [#2691 manifest and unpacker](https://github.com/Samsen879/a303656/tree/34e9a45740dab59c18303239e30d568f2b555aa5/analysis/d13-true-qp3-f20-fixed-u-closure) to reconstruct the same caps ZIP. On LP64 with Python and GMP:

    sha256sum -c SHA256SUMS
    c++ -O3 -std=c++17 fast_progression.cpp -lgmpxx -lgmp -o legacy
    c++ -O3 -std=c++17 index_selector.cpp -o selector
    python3 -IB verify_qp3_j16.py D13_fixed_U_mixed_q_order_caps.zip ./legacy ./selector
    python3 -IB verify_qp3_j17.py D13_fixed_U_mixed_q_order_caps.zip ./legacy

The checkers regenerate all per-interval rows and assert the SHA-256 digests in RECEIPTS.txt. To materialize either full JSON receipt, add `--receipt new-output.json`. Both root runs additionally byte-compared their generated receipts to the sealed originals.
