# Exact reuse of a signed cover

Apply the local `D13-j9-block33-six-lean.patch` then `D13-j9-cover-transfer-lean.patch` in an empty directory. The base patch SHA-256 is `4838eb34f21a979d43eb9c4d33842993adcf717371ece501889fc83033023bd6`. Use the Lean Std 4.28.0 marker or set `LEAN` to the full path of the release binary.

```sh
git apply --whitespace=error /path/to/D13-j9-block33-six-lean.patch
git apply --whitespace=error /path/to/D13-j9-cover-transfer-lean.patch
cd D13-j9-block33-six-lean
bash replay_transfer3021.sh /path/to/pinned-3021 /path/to/public-inputs
```

The first input directory contains only `SHA256SUMS` and `scope.json` from [#3021 at afce35094cbf8d84491ebf1eda56d9ed6b516f84](https://github.com/Samsen879/a303656/tree/afce35094cbf8d84491ebf1eda56d9ed6b516f84/analysis/d13_j9_low_s_exact_cover_transfer). Their SHA-256 pins are `663813c3a0fdc989a7b1420e8ddc6fc423985bc0561635718ea21b37b4cb4ba1` and `0e4aabeae3d58042fdd08a97a90a2c5b8c4ea68edf40ab12944a633838c373a1`. Use the manifest from the exact Git head, which also lists the published chain note.

The second directory contains eight files with the local names and immutable source links in [#3021 INPUTS.md](https://github.com/Samsen879/a303656/blob/afce35094cbf8d84491ebf1eda56d9ed6b516f84/analysis/d13_j9_low_s_exact_cover_transfer/INPUTS.md). The replay needs `projection.xz`, `stocks.json`, `handoff.json`, `signed-bounds.json`, `block30-fold.json`, `block30-tail.json`, `block33-fold.json`, and `block33-scope.json`. Every consumed file is SHA-256 checked by the exporter. Replay runs offline with those files available and extracts only two rows. It performs no factor scan or engine replay.

## Checked implications

- `CoverTransfer.exact_subset` places a whole new inclusive interval in a checked old progression given the endpoint inequalities, step divisibility, and the exact residue reduction. `true_unit_of_receipt` makes the equality between a recorded fold and the true progression product explicit. `exclude_member` and `exclude_pair` exclude a divisor above one with either orientation.
- `closed_6529` checks the literal scaled height and the necessary CRT geometry for the actual archived key `(6529,1)`. The kernel checks all 112 selected mod-323 band labels. The resulting exclusions of residue one modulo 17 and 19 eliminate the singletons and leave only the four pairs joining `{29,32}` to `{30,33}`. Both role bounds fit the old covers. The proof uses the common floor `B=296728550909` and the conservative cap `floor(h_s/B)=72187981397655`. This cap is slightly wider than the archive's order-aligned cap and still fits all relevant inclusive endpoints. For block 33, the factor in 29 or 32 is one modulo 17, so the product's residue gives the block-33 lane. The already verified lane CRT combines that residue with the doubled order class.
- For `(55777,1)`, Lean checks the exact published projected witness `u=2454565786330534612146433`, its signed height and its mod-32, mod-`3^19`, and mod-323 conditions. Its residue 7 modulo 17 is absent from every old block-33 lane. The integer `296728589953` also demonstrates the uncovered geometry inside the safe cap and the doubled order class.

`NativeCovers` assumes true unit folds on the literal old progressions and the original stock identities. The block-33 premise can be fed by the prior #3016 Lean transfer under its own receipt-faithfulness premise. The archive's unit metadata and source hashes provide provenance, while GMP evaluation and equality to the true old products remain external. The source must also provide the original one-or-two-factor allocation, factor ownership and order classes, the residual floor, and membership of eligible candidates in the archived band projection. The formalization does not establish a prime factor or eligible divisor for the adverse control. It covers the two selected keys and leaves the wider 74-key projection outside the replay.
