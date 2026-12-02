# Replay

Extract this archive from this directory. No network access is needed.

```sh
python3 -I -B unpack_parent.py
sha256sum -c SHA256SUMS
c++ -O3 fast_progression.cpp -lgmpxx -lgmp -o fast_progression
python3 verify_fast_phases.py D13_fixed_U_mixed_and_phase49.zip ./fast_progression
```

Dependencies are Python 3.8 or later, a C++ compiler, and GMP C++ development
headers and libraries. The launcher uses two concurrent native lanes.
The nested predecessor is included verbatim, and retains its own separate
full-replay instructions and source pins. See PROOF.md for exact scope.
