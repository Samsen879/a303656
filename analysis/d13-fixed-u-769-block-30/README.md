# Offline replay
 
Recover the three sealed parent ZIPs from the exact #2661 manifest at https://github.com/Samsen879/a303656/tree/18b5f97427a4cb0548f3a7394600efd14fd3c070/analysis/d13-fixed-u-769-blocks-32-33. Cold root replay recomputed both paths for every complete window. This closes (769,30) only, leaving three physical ledger pairs.

This archive bundles all three frozen inputs, exact full receipts,
C++ worker, proof and Python verifier. Requirements are Linux LP64,
Python 3.9+, a C++17 compiler and GMP development files.

```sh
sha256sum -c SHA256SUMS
bin_dir=$(mktemp -d)
unzip -p D13_fixed_U_qp2_low_prime_split.zip fast_progression.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/legacy"
unzip -p D13_fixed_U_qp2_periodic_mask_product.zip periodic_product.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/periodic"
c++ -std=c++17 -O3 paired_crt_depth_product.cpp -lgmpxx -lgmp -o "$bin_dir/dual"
python3 verify_qp2_block30_769.py D13_fixed_U_qp2_periodic_mask_product.zip D13_fixed_U_qp2_low_prime_split.zip "$bin_dir/legacy" "$bin_dir/periodic" "$bin_dir/dual" --jobs 5 --expect block30_769_receipts.json
```

The full replay recomputes all 24 windows in both directions and
compares their full residues to the pinned receipt, with both actual
anchors and the qp3 control. Add --check-only for arithmetic
receipt verification with exact endpoint and old-ledger checks
without recomputing the large products, or --receipt NEW_FILE to
write an additional exact receipt. --pilot-only tests a single window
with both identities after authentic context construction.
