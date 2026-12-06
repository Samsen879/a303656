# Offline replay

Extract this ZIP into a new directory. It includes the three byte-pinned
input archives and the unchanged shared-shift worker. Requirements are
Linux LP64, Python 3.9+, a C++17 compiler, and GMP development files.

```sh
sha256sum -c SHA256SUMS
python3 -I -B unpack_parents.py
bin_dir=$(mktemp -d)
unzip -p D13_fixed_U_qp2_low_prime_split.zip fast_progression.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/legacy"
unzip -p D13_fixed_U_qp2_periodic_mask_product.zip periodic_product.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/periodic"
c++ -std=c++17 -O3 shared_shift_product.cpp -lgmpxx -lgmp -o "$bin_dir/batch"
python3 verify_qp2_block33_shared.py D13_fixed_U_qp2_periodic_mask_product.zip D13_fixed_U_qp2_low_prime_split.zip "$bin_dir/legacy" "$bin_dir/periodic" "$bin_dir/batch" --compare
```

With `--compare` the old engine independently recomputes all 23
complete window residues. Without that option it independently
checks only the first shared batch; all 23 new window digests
and the original controls are still checked. Use `--plan-only`
to replay the exact CRT and all-depth count without the large products.
