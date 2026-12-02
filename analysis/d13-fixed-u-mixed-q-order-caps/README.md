# Offline replay
Reconstruct the exact parent archive from pinned-parent.json. It contains the exact previous
proof ZIP, the byte-pinned interpolation source, and the new verifier.

```sh
python3 -I -B unpack_parent.py
sha256sum -c SHA256SUMS
c++ -O3 fast_progression.cpp -lgmpxx -lgmp -o fast_progression
python3 verify_mixed_q_order_caps.py D13_fixed_U_mixed_p2p3_low_complete.zip ./fast_progression
```

Python 3.8+, a C++ compiler and GMP C++ headers/libraries suffice.
The new entry executes no full j=48/49 or p2*p3 predecessor scan. Old
closures have standalone replay instructions inside the nested ZIPs.
