# Fully replay the original signed low-s qp3 j=15 phase

The reference 27-rule and compressed six-rule paths agree on all 74 windows, including five inherited zero windows. Every terminal product is a unit against the original residual stock, closing the 69 previously open intervals of this phase. The remaining qp3 ledger outside the closed phases has 966 unresolved intervals. No broader closure is claimed.

Reconstruct the original caps ZIP and cross-phase receipt from [#2691](https://github.com/Samsen879/a303656/pull/2691) and [#2719](https://github.com/Samsen879/a303656/pull/2719). Put both files in the same directory named `parent` below. Both exact hashes are enforced. The reference modular product engine is described in [#2723](https://github.com/Samsen879/a303656/pull/2723).

    sha256sum -c SHA256SUMS
    c++ -O3 -std=c++17 fast_progression.cpp -lgmpxx -lgmp -o legacy
    c++ -O3 -std=c++17 index_selector.cpp -o selector
    timeout 600 python3 -IB verify_qp3_j15_full.py parent ./legacy ./selector --expect qp3_j15_receipt.json

Root's paired cold run with the mutually pinned original inputs measured 14.72 seconds for the reference path versus 6.69 seconds with the new path and comparison; setup included, 32.01 seconds. The sum of recorded peak RSS values was under 160 MiB. These times are measurements, not hardware-independent guarantees.
