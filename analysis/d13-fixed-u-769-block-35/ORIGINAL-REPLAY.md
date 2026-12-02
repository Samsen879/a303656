# Offline replay

Unpack the ZIP into a new directory. The raw residue ledger includes
the full modulus and the full residue of all 96 windows, with the
literal arithmetic labels. The package also includes the three
frozen input archives. Requirements are Linux LP64, Python 3.9+,
a C++17 compiler, and GMP development files. No external inputs
are required.

```sh
sha256sum -c SHA256SUMS
bin_dir=$(mktemp -d)
unzip -p D13_fixed_U_qp2_low_prime_split.zip fast_progression.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/legacy"
unzip -p D13_fixed_U_qp2_periodic_mask_product.zip periodic_product.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/periodic"
c++ -std=c++17 -O3 block35_tree_product.cpp -lgmpxx -lgmp -o "$bin_dir/tree"
python3 verify_qp2_block35_769.py D13_fixed_U_qp2_periodic_mask_product.zip D13_fixed_U_qp2_low_prime_split.zip "$bin_dir/legacy" "$bin_dir/periodic" "$bin_dir/tree" --jobs 5 --expect block35_receipts.json
```

The full replay visits all accepted terms and independently compares
four full windows with the old interpolation engine. It checks the
full raw residues against the pinned ledger, without relying only
on hashes. Add --receipt /some/new/file.json to emit a new exact
receipt. Use --pilot-only for only the four old-engine comparisons.
With --expect block35_receipts.json --check-only the program replays
the original controls and CRT before checking the 96 stored residues,
their gcds, and exact recombination, without recalculating the large
products. That short mode is a receipt audit.
