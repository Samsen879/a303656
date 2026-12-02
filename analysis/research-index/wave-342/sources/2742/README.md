# Fully replay the original signed low-s qp3 j=14 phase

All 74 native windows match the two independent methods. There are five previously certified empty windows and 69 additional exact exclusions. At this frontier 897 intervals outside the low-s qp3 closed phases still remain. No broader closure is claimed.

Reconstruct the caps ZIP and the cross-phase receipt from [#2691](https://github.com/Samsen879/a303656/pull/2691) and [#2719](https://github.com/Samsen879/a303656/pull/2719). Put both files in the same directory named `parent` below. The two exact hashes are enforced. [#2723](https://github.com/Samsen879/a303656/pull/2723) describes the reference product interface; [#2731](https://github.com/Samsen879/a303656/pull/2731) pins the previous full closure at j=15.

    sha256sum -c SHA256SUMS
    c++ -O3 -std=c++17 fast_progression.cpp -lgmpxx -lgmp -o legacy
    c++ -O3 -std=c++17 index_selector.cpp -o selector
    timeout 600 python3 -IB verify_qp3_j14_full.py parent ./legacy ./selector --expect qp3_j14_receipt.json

The cold root comparison measured 93.41 seconds for the reference products and 28.93 for the six-rule path, not including shared setup. A separate sealed receipt checks all 1,074,339 terminal addresses and both actual witness controls. Recorded timings are specific to this machine.
