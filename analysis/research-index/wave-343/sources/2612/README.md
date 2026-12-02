# Offline replay

Extract into an empty directory. Python 3.8+, a compiler on an LP64
system (64-bit C++ long), and GMP development headers/libraries suffice.

```sh
sha256sum -c SHA256SUMS
python3 -I -B unpack_parent.py
c++ -O3 fast_progression.cpp -lgmpxx -lgmp -o fast_progression
python3 verify_phase47.py D13_fixed_U_mixed_p2p3_low_complete.zip ./fast_progression
```

Use optional positional arguments 1 or 17 to test only that CRT side.
Use --serial to run native jobs one at a time. Use --check-controls-only
to verify both anchors, the literal prefix and signed negative, and
the exact partition without running the large products. The replay
otherwise runs at most one large and one smaller job simultaneously
and can take several minutes. Old closures have their own exact
replay instructions in the nested archives.
