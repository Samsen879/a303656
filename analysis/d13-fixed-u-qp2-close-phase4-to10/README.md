# Offline qp2 replay

Extract the ZIP into an empty directory. The input ZIP is the exact
byte-pinned mixed-q order cap certificate. Its nested sources retain the
previous proofs. The new entry runs the original controls and the new
disjoint singleton partitions. No network access is needed.

```sh
sha256sum -c SHA256SUMS
python3 -I -B unpack_parent.py
c++ -O3 fast_progression.cpp -lgmpxx -lgmp -o fast_progression
python3 verify_qp2_singleton_low.py D13_fixed_U_mixed_q_order_caps.zip ./fast_progression
```

Requires Python 3.8+, an LP64 C++ compiler (64-bit long), and GMP C++
headers/libraries. Set `--controls-only` as the last argument to check
the original controls, raw quotient distinction and exact partitions
without replaying the modular products. The full entry uses two native
workers per group and may take several minutes. Digests are generated
from exact modular residues and all reported individual gcds.
