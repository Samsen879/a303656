# Offline replay
 
The three input ZIPs are recoverable from the byte-pinned #2661 parent manifest at https://github.com/Samsen879/a303656/tree/18b5f97427a4cb0548f3a7394600efd14fd3c070/analysis/d13-fixed-u-769-blocks-32-33. Input ZIP names and hashes remain sealed here. Root cold-replayed both independent complete arithmetic paths for all 48 full windows; four true ledger pairs remain.

The archive contains all three frozen input archives, full receipts,
the proof, C++ worker and Python verifier. Requirements are Linux
LP64, Python 3.9+, a C++17 compiler, and GMP development files.

```sh
sha256sum -c SHA256SUMS
bin_dir=$(mktemp -d)
unzip -p D13_fixed_U_qp2_low_prime_split.zip fast_progression.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/legacy"
unzip -p D13_fixed_U_qp2_periodic_mask_product.zip periodic_product.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/periodic"
c++ -std=c++17 -O3 paired_crt_product.cpp -lgmpxx -lgmp -o "$bin_dir/dual"
python3 verify_qp2_block31_289.py D13_fixed_U_qp2_periodic_mask_product.zip D13_fixed_U_qp2_low_prime_split.zip "$bin_dir/legacy" "$bin_dir/periodic" "$bin_dir/dual" --jobs 5 --expect block31_289_receipts.json
```

The full run recomputes all 48 full residues twice using the two CRT
identities and independent accumulation rules. With --expect it also
checks every full replay residue against the exact pinned receipt.
Add --check-only to rebuild the local sets and arithmetic receipt
without running the full products, or --receipt NEW_FILE to write
fresh raw receipts. Use --pilot-only to recalculate only the first
window with both identities. The bundled input verifiers replay
the original six-phase scopes, two anchors, and the qp3 control.
