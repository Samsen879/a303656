# D13 fixed-U qp3: shared height bands and exact cross-phase counting

This replay compresses 27 native projection rules to six for the union and recovers 36,405 nonempty phase bands from 2,427 common records. It verifies an actual counterexample to treating the cross-phase union as a single admissible progression. No additional exact-divisor intervals are closed.

Use the exact frozen [caps manifest at #2691](https://github.com/Samsen879/a303656/tree/34e9a45740dab59c18303239e30d568f2b555aa5/analysis/d13-true-qp3-f20-fixed-u-closure) to reconstruct the caps ZIP. Regenerate both endpoint JSON files from [#2711](https://github.com/Samsen879/a303656/pull/2711) by supplying `--receipt j16_endpoint.json` and `--receipt j17_endpoint.json` respectively. The two receipts and the new full cross-phase receipt are pinned by the checker. On LP64:

    sha256sum -c SHA256SUMS
    c++ -O3 -std=c++17 fast_progression.cpp -lgmpxx -lgmp -o legacy
    python3 -IB verify_qp3_cross_phase.py D13_fixed_U_mixed_q_order_caps.zip ./legacy j16_endpoint.json j17_endpoint.json

The cold replay additionally compared all generated receipt bytes with the original sealed receipt, SHA-256 82e0ef40d83058c0ca1f12aef98e6fb51f0e816da1769b31df046e119fe7d034.
