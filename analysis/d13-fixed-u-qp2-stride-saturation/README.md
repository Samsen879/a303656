# Offline replay

Only this new small archive is delivered. It reads the existing
D13_fixed_U_qp2_low_prime_split.zip (SHA-256 recorded in the verifier)
and the unchanged GMP progression worker, used only for the inherited
controls. The workflow is read-only against the frozen repository.

In a directory containing the existing prime-split ZIP and this
archive's extracted files:

```sh
sha256sum -c SHA256SUMS
python3 -I -B unpack_parent.py
unzip -p D13_fixed_U_qp2_low_prime_split.zip fast_progression.cpp > fast_progression.cpp
c++ -O3 fast_progression.cpp -lgmpxx -lgmp -o fast_progression
python3 verify_qp2_stride_saturation.py D13_fixed_U_qp2_low_prime_split.zip ./fast_progression
```

Use Python 3.8+ and an LP64 C++ compiler with GMP development headers.
The replay verifies every compatible local profile and the entire
extra projection ledger. It does not replay older product exclusions.
