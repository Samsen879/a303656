# Offline replay

The exact parent is recoverable from pinned-parent.json. Run:

```sh
python3 -I -B unpack_parent.py
sha256sum -c SHA256SUMS
unzip -p D13_fixed_U_interpolated_phases.zip fast_progression.cpp > fast_progression.cpp
c++ -O3 fast_progression.cpp -lgmpxx -lgmp -o fast_progression
python3 verify_low_complements.py D13_fixed_U_interpolated_phases.zip ./fast_progression
```

Requires Python 3.8+, a C++ compiler, GMP C++ development files, and unzip.
To recheck the j=48 and j=36 certificates and all inherited closures, extract
and use the instructions in the byte-pinned nested archives. This increment
reruns both source anchors and the exact mixed negative by itself.
