# Offline replay
 
Restore the three byte-pinned input ZIPs from the exact #2661 parent manifest at https://github.com/Samsen879/a303656/tree/18b5f97427a4cb0548f3a7394600efd14fd3c070/analysis/d13-fixed-u-769-blocks-32-33. Root independently ran both arithmetic paths for all 24 original windows; one true fixed-U pair remains.

This archive includes all three frozen inputs, full exact receipts,
proof, unchanged dual-CRT C++ worker and Python verifier.
Requirements are Linux LP64, Python 3.9+, C++17 and GMP.

```sh
sha256sum -c SHA256SUMS
bin_dir=$(mktemp -d)
unzip -p D13_fixed_U_qp2_low_prime_split.zip fast_progression.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/legacy"
unzip -p D13_fixed_U_qp2_periodic_mask_product.zip periodic_product.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/periodic"
c++ -std=c++17 -O3 paired_crt_depth_product.cpp -lgmpxx -lgmp -o "$bin_dir/dual"
python3 verify_qp2_block30_193.py D13_fixed_U_qp2_periodic_mask_product.zip D13_fixed_U_qp2_low_prime_split.zip "$bin_dir/legacy" "$bin_dir/periodic" "$bin_dir/dual" --jobs 5 --expect block30_193_receipts.json
```

Use --check-only with --expect for receipt arithmetic and exact old
phase and endpoint controls without the full products. --pilot-only
recomputes a single window in both directions. --receipt NEW_FILE
writes fresh full receipts. The default full command recalculates
every complete window's product both ways and checks original anchors
and qp3 nonsquares.
