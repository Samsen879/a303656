# Offline replay
 
Recover the three frozen input ZIPs from the exact #2661 parent manifest at https://github.com/Samsen879/a303656/tree/18b5f97427a4cb0548f3a7394600efd14fd3c070/analysis/d13-fixed-u-769-blocks-32-33. Root freshly compiled and double-replayed all 48 original windows; every full residue and the pinned receipt matched. No further pair is open in the fixed-U positive-R negative-L high-t low-qp2 ledger, not in D=13 as a whole.

The ZIP bundles the three frozen inputs, C++ worker, Python verifier,
proof, and all complete residues. Requirements are Linux LP64,
Python 3.9+, C++17, and GMP development files.

```sh
sha256sum -c SHA256SUMS
bin_dir=$(mktemp -d)
unzip -p D13_fixed_U_qp2_low_prime_split.zip fast_progression.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/legacy"
unzip -p D13_fixed_U_qp2_periodic_mask_product.zip periodic_product.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/periodic"
c++ -std=c++17 -O3 paired_crt_wide_product.cpp -lgmpxx -lgmp -o "$bin_dir/dual"
python3 verify_qp2_block31_17.py D13_fixed_U_qp2_periodic_mask_product.zip D13_fixed_U_qp2_low_prime_split.zip "$bin_dir/legacy" "$bin_dir/periodic" "$bin_dir/dual" --jobs 5 --expect block31_17_receipts.json
```

The full command reconstructs the genuine scope and recomputes both
products on each of 48 complete windows. It compares full residues
against the pinned receipt. Add --check-only with --expect to audit
scope, endpoints, controls and stored residue arithmetic without
re-running the large products. --pilot-only recalculates one window
in both directions. --receipt NEW_FILE emits a fresh exact receipt.
