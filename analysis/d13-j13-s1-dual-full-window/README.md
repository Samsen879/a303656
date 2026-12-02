# Dual exact replay of the two original j=13, s=1 signed windows

The packed-bitset and independent three-prime CRT wheel paths agree block for block in 703 closed blocks per sign. The two paths retained 3,837,367 and 3,838,845 retained addresses, respectively. Both exact terminal gcds with the original residual stock equal one. Combined with [#2747](https://github.com/Samsen879/a303656/pull/2747), this closes the entire original j=13 low-s signed sector; 828 original low-s signed intervals outside the closed sectors still remain. It is not a closure of D13.

Reconstruct the original caps ZIP and cross-phase receipt from [#2691](https://github.com/Samsen879/a303656/pull/2691) and [#2719](https://github.com/Samsen879/a303656/pull/2719). Put both files in a directory named `parent`; their exact hashes are enforced. The two short actual benchmark controls are included.

    sha256sum -c SHA256SUMS
    c++ -O3 -std=c++17 fast_progression.cpp -lgmpxx -lgmp -o legacy
    c++ -O3 -std=c++17 index_selector.cpp -o selector
    c++ -O3 -std=c++17 packed_union.cpp -lgmpxx -lgmp -o packed
    c++ -O3 -std=c++17 wheel_union.cpp -lgmpxx -lgmp -o wheel
    timeout 720 python3 -IB verify_qp3_j13_s1_full.py parent ./legacy ./selector ./packed ./wheel replay --expect full_receipt.json
    python3 -IB verify_full_ledgers.py full_receipt.json replay/packed_exact.jsonl replay/wheel_exact.jsonl

The two large regenerated ledgers and paired checkpoints are not shipped redundantly; the exact byte digests are in full_receipt.json.
