# Offline replay

Frozen source: Samsen879/a303656 at 21ca85cc4eb2058ea165ceedabeb60425532a54d.

This package contains a new engine and proof. It reads the existing
D13_fixed_U_qp2_low_prime_split.zip (SHA-256 pinned in the verifier).
Use Python 3.8+, an LP64 C++17 compiler and GMP C++ headers and libraries.

```sh
sha256sum -c SHA256SUMS
python3 -I -B unpack_parent.py
unzip -p D13_fixed_U_qp2_low_prime_split.zip fast_progression.cpp > fast_progression.cpp
c++ -std=c++17 -O3 fast_progression.cpp -lgmpxx -lgmp -o fast_progression
c++ -std=c++17 -O3 periodic_product.cpp -lgmpxx -lgmp -o periodic_product
python3 verify_qp2_periodic_mask.py D13_fixed_U_qp2_low_prime_split.zip ./fast_progression ./periodic_product
```

The default verifies both complete folded lanes. Add `--compare` for
the independent-column arithmetic and timing on the complete shorter
lane. `--controls-only` verifies the original anchors and controls and
the exact congruence partitions without running either large product.
No remote writes or high-layer computation are needed.
