# Offline replay

Extract the ZIP into its own directory. It contains three byte-pinned
input archives and the unchanged shared-shift worker. The replay uses
Linux LP64, Python 3.9+, a C++17 compiler, and GMP development files.

```sh
sha256sum -c SHA256SUMS
python3 -I -B unpack_parents.py
bin_dir=$(mktemp -d)
unzip -p D13_fixed_U_qp2_low_prime_split.zip fast_progression.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/legacy"
unzip -p D13_fixed_U_qp2_periodic_mask_product.zip periodic_product.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/periodic"
c++ -std=c++17 -O3 shared_shift_product.cpp -lgmpxx -lgmp -o "$bin_dir/batch"
python3 verify_qp2_block31_769.py D13_fixed_U_qp2_periodic_mask_product.zip D13_fixed_U_qp2_low_prime_split.zip "$bin_dir/legacy" "$bin_dir/periodic" "$bin_dir/batch" --compare
```

With `--compare` every window is independently replayed using the old
periodic worker and compared as a complete modular residue. Without this
option only the first paired batch is independently compared, while all
16 new window digests and all original controls are still checked.
`--plan-only` replays the CRT masks and exact original all-depth ledger.
