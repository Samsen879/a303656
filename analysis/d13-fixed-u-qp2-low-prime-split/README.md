# Offline replay

Extract this ZIP into an empty LP64 directory. Its nested ZIP pins the
unchanged input and previous evidence. Requires Python 3.8+, a C++
compiler and GMP C++ headers/libraries.

```sh
sha256sum -c SHA256SUMS
python3 -I -B unpack_parent.py
c++ -O3 fast_progression.cpp -lgmpxx -lgmp -o fast_progression
python3 verify_qp2_low_prime_split.py D13_fixed_U_qp2_singleton_low.zip ./fast_progression
```

The default certifies all 18 groups. Optional `--ledger-only` checks the
old anchors, native controls, new local classes and exact partitions
without recalculating the large products. `--only17` and `--only11`
select the two disjoint product portions. For a spot replay of one whole
pair use `--pair=443713,29`. `--serial` reduces parallel
memory use. For block 35 the single-worker schedule is always used.
