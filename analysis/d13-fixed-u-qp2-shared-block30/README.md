# Offline replay

Unpack this ZIP into a new directory. It contains the three byte-pinned
input archives and the unchanged shared-shift worker. Requirements
are Linux LP64, Python 3.9+, a C++17 compiler and GMP development files.

```sh
sha256sum -c SHA256SUMS
python3 -I -B unpack_parents.py
bin_dir=$(mktemp -d)
unzip -p D13_fixed_U_qp2_low_prime_split.zip fast_progression.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/legacy"
unzip -p D13_fixed_U_qp2_periodic_mask_product.zip periodic_product.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/periodic"
c++ -std=c++17 -O3 shared_shift_product.cpp -lgmpxx -lgmp -o "$bin_dir/batch"
python3 verify_qp2_block30_shared.py D13_fixed_U_qp2_periodic_mask_product.zip D13_fixed_U_qp2_low_prime_split.zip "$bin_dir/legacy" "$bin_dir/periodic" "$bin_dir/batch" --compare
```

The full comparison checks equality of every literal modular residue
between the shared and old independent-window workers. Without
`--compare`, the old worker is run for the first mixed batch only.
Both modes verify all 18 shared-window digests and every original
control. Use `--plan-only` to replay the input controls, literal
CRT projections and packed-input schedules without a full product.
