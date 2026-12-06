# D13 j=9 block-33 round 24 Lean replay

This plain-text increment uses the prior [#2991](https://github.com/Samsen879/a303656/pull/2991) source patch as its base. Its SHA-256 is `4838eb34f21a979d43eb9c4d33842993adcf717371ece501889fc83033023bd6` and its pinned PR head is `fd82b364060fc7088691f68b7b1c86ac1e089604`. Apply both patches in order from an empty directory. The replay is offline and uses Python 3, Bash, GNU sha256sum and Lean Std 4.28.0.

```sh
git apply --whitespace=error /path/to/D13-j9-block33-six-lean.patch
git apply --whitespace=error /path/to/D13-j9-block33-round24-lean.patch
cd D13-j9-block33-six-lean
bash replay_round24.sh
```

With Elan, the included `lean-toolchain` selects the release. Set `LEAN` to the full path of an installed Lean binary if needed. Replay checks all input hashes, byte-compares fresh generated Lean data, then compiles in an empty directory with warnings treated as errors. The new declaration audit permits `propext`, `Classical.choice` and `Quot.sound`.

The #2996 manifest in `round24/SHA256SUMS` is pinned to head `e0245aa90e0752779e85f1c877278c81b6a7c7a9` and has SHA-256 `a601743bb3346e429c41d40175a5673140b30c30765b54ddbe4de05d8ca3d4cb`. The increment carries the exact compact files used by the proof. The exporter checks their byte hashes against that manifest, checks the references to the plan, old fold, stock and signed projection, and binds the full and omitted receipt tables to the individual file hashes. The old seven receipts and cumulative fold are regenerated using the existing pinned exporter. [#2996](https://github.com/Samsen879/a303656/pull/2996)

The exporter folds the supplied residues modulo the 4,074-bit stock and verifies the published lowercase hexadecimal SHA-256 commitments, with no prefix or newline. Lean independently proves the equality of both folds to the generated integer literals, each fold's gcd of one, unit status for every supplied residue, exact half-open coverage and gap endpoints, and both totals.

| Input | Receipts | Covered addresses | Remaining addresses | Fold SHA-256 |
| --- | ---: | ---: | ---: | --- |
| #2991 carry and #2996 delta | 31 | 2,080,374,784 | 8,631,454,279 | `3db4ec3970fe638fe056c5be4abb1b8676bedfe57f07119119f45678f5e16781` |
| Same carry and delta with tile 00 omitted | 30 | 2,013,265,920 | 8,698,563,143 | `accf0fa5213a7c798cac17ded5604650459521b9768c004a944fd3d88686ba88` |

The lane-3 omission restores precisely `[0, 67108864)`. Its existing gap `[201326592, 1338978633)` and all other lane gaps remain in place. The whole-lane reporter rejects both inputs on every lane. The full block-33 branch remains open.

`PartialBatch.join_receipts` combines sorted receipt lists that share a boundary, allowing gaps on either side of that boundary. It lifts unit status and the existing `Authentic` premise to the combined list. `D13Block33Round24.divisor_requires_gap` applies the result to any divisor with a valid index in one of the existing lanes. It takes the equality of each supplied residue to the true progression product as an explicit premise for each batch. The original signed square and candidate-to-lane assumptions remain those of the prior projection.

Hash checks identify the published compact bytes. Raw receipt provenance, which native engine produced them, and faithfulness of the GMP products remain external. The replay uses the supplied residues and performs no progression-product recomputation.
