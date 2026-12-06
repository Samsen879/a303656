# Offline replay
 
The three byte-pinned parent ZIPs are recoverable from the exact #2661 manifest at https://github.com/Samsen879/a303656/tree/18b5f97427a4cb0548f3a7394600efd14fd3c070/analysis/d13-fixed-u-769-blocks-32-33. Root ran both paths for all 24 full original windows. Only (769,29) is closed by this artifact.

The ZIP includes the frozen inputs, source, proof, and all 24 complete
residues. Requirements are Linux LP64, Python 3.9+, C++17, and GMP.

```sh
sha256sum -c SHA256SUMS
bin_dir=$(mktemp -d)
unzip -p D13_fixed_U_qp2_low_prime_split.zip fast_progression.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/legacy"
unzip -p D13_fixed_U_qp2_periodic_mask_product.zip periodic_product.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/periodic"
c++ -std=c++17 -O3 paired_crt_depth_product.cpp -lgmpxx -lgmp -o "$bin_dir/dual"
python3 verify_qp2_block29_769.py D13_fixed_U_qp2_periodic_mask_product.zip D13_fixed_U_qp2_low_prime_split.zip "$bin_dir/legacy" "$bin_dir/periodic" "$bin_dir/dual" --jobs 5 --expect block29_769_receipts.json
```

This recomputes both complete paths for all windows against the pinned
receipts. --check-only with --expect checks recovered rows, prior ledger,
original controls and receipt arithmetic. --pilot-only recomputes one
window in both directions. --receipt NEW_FILE emits new full receipts.
