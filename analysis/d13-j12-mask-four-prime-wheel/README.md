# Exact j=12 mask partition and four-prime wheel benchmark

The verifier rebuilds exact mask metadata for all 74 original signed j=12 windows. It terminal-scans only three fixed prefixes and does not close any window. The extra prime 47 cuts the exact initial wheel visit count from 19,197,819,906 to 4,901,575,099. Exact short comparisons cover labelled hits and modular products. Timing extrapolations are not coverage.

Reconstruct the original caps ZIP and cross-phase receipt from [#2691](https://github.com/Samsen879/a303656/pull/2691) and [#2719](https://github.com/Samsen879/a303656/pull/2719), and place them in the same directory named `parent`. The two exact hashes and original short control are pinned.

    sha256sum -c SHA256SUMS
    c++ -O3 -std=c++17 fast_progression.cpp -lgmpxx -lgmp -o legacy
    c++ -O3 -std=c++17 index_selector.cpp -o selector
    c++ -O3 -std=c++17 packed_union.cpp -lgmpxx -lgmp -o packed
    c++ -O3 -std=c++17 shared_wheel.cpp -lgmpxx -lgmp -o shared
    timeout 600 python3 -IB verify_qp3_j12_plan.py parent ./legacy ./selector ./packed ./shared --expect j12_plan_receipt.json

Machine timings are examples. The deterministic receipt records exact counts and address/product comparisons.
