# Offline replay

This new archive reads D13_fixed_U_qp2_periodic_mask_product.zip
and D13_fixed_U_qp2_low_prime_split.zip as pinned inputs. Requires
Linux LP64, Python 3.8+, a C++17 compiler and GMP development files.

```sh
sha256sum -c SHA256SUMS
python3 -I -B unpack_parents.py
bin_dir=$(mktemp -d)
unzip -p D13_fixed_U_qp2_low_prime_split.zip fast_progression.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/legacy"
unzip -p D13_fixed_U_qp2_periodic_mask_product.zip periodic_product.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/periodic"
c++ -std=c++17 -O3 shared_shift_product.cpp -lgmpxx -lgmp -o "$bin_dir/batch"
python3 verify_qp2_block29_shared.py D13_fixed_U_qp2_periodic_mask_product.zip D13_fixed_U_qp2_low_prime_split.zip "$bin_dir/legacy" "$bin_dir/periodic" "$bin_dir/batch"
```

The default executes both complete modes and compares all fourteen
residues. Add `--batch-only` to verify the new mode against the
pinned digests without rerunning the old mode. `--controls-only`
checks the sources, exact windows and original/natively indexed
controls. No remote writes or higher-layer runs are used.
