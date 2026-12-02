# Offline replay

The ZIP includes three byte-pinned input archives, an unchanged shared
worker and the optional seed-translation worker. Use Linux LP64,
Python 3.9+, a C++17 compiler and GMP development files.

```sh
sha256sum -c SHA256SUMS
bin_dir=$(mktemp -d)
unzip -p D13_fixed_U_qp2_low_prime_split.zip fast_progression.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/legacy"
unzip -p D13_fixed_U_qp2_periodic_mask_product.zip periodic_product.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/periodic"
c++ -std=c++17 -O3 shared_shift_product.cpp -lgmpxx -lgmp -o "$bin_dir/batch"
c++ -std=c++17 -O3 transport_seed_worker.cpp -lgmpxx -lgmp -o "$bin_dir/transport"
python3 verify_qp2_block32_769.py D13_fixed_U_qp2_periodic_mask_product.zip D13_fixed_U_qp2_low_prime_split.zip "$bin_dir/legacy" "$bin_dir/periodic" "$bin_dir/batch" --compare --seed-worker="$bin_dir/transport"
```

--compare recomputes all 15 residues independently, including all
earlier-shifted windows, rather than just the first paired batch.
The shared-window digests are pinned in either full mode. The
--plan-only flag checks raw CRT progressions, all-depth ledger
counts, original controls, and the seven-pair plans without
computing the large products. --transport-control tests one full
same-phase pair with both engines and exits; it requires --seed-worker.

--tile35-plan runs the disjoint block-35 packing diagnostic only.
