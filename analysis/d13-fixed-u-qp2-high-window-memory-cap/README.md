# Offline cold replay

Frozen source: Samsen879/a303656 at 21ca85cc4eb2058ea165ceedabeb60425532a54d.
This small certificate reads the two existing ZIP inputs
D13_fixed_U_qp2_periodic_mask_product.zip and D13_fixed_U_qp2_low_prime_split.zip
with SHA-256 pins in the verifier. Neither input is reproduced here.
The comparison needs Python 3.8+, Linux LP64, C++17, and GMP development
headers and libraries.

Extract these new files into a directory with the two previous archives, then:

```sh
sha256sum -c SHA256SUMS
python3 -I -B unpack_parents.py
bin_dir=$(mktemp -d)
unzip -p D13_fixed_U_qp2_low_prime_split.zip fast_progression.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/legacy"
unzip -p D13_fixed_U_qp2_periodic_mask_product.zip periodic_product.cpp | c++ -x c++ -std=c++17 -O3 - -lgmpxx -lgmp -o "$bin_dir/periodic"
python3 verify_qp2_high_window.py D13_fixed_U_qp2_periodic_mask_product.zip D13_fixed_U_qp2_low_prime_split.zip "$bin_dir/legacy" "$bin_dir/periodic"
```

The default recomputes both full schedules and compares the complete
residue. Optional `--capped-only` verifies the capped schedule against
the pinned full residue digest. `--controls-only` checks the exact
partitions, original controls and the literal prefix. Neither the
older (3281,32) pair nor any high phase is replayed.
