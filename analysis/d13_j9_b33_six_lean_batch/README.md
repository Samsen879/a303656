# D13 j=9 block-33 bounded lane receipts

This is the block-33 batch from
[PR #2991](https://github.com/Samsen879/a303656/pull/2991/files),
head `fd82b364060fc7088691f68b7b1c86ac1e089604`, for the original signed
key `(1,17)`. The source imports the existing eight-lane projection.

## Replayed

- The exact carry-in and six new primary residues are imported under
  the published source pins. Lean checks the 4,074-bit stock, the
  seven receipt identities, original half-open indices, factor
  endpoints, and the numeric gcds.
- Lean recomputes the two bounded modular folds, including the fold
  with the actual continuation `tile-00.json` omitted. The exporter
  checks both numeric fold hashes against the published commitments.
- `exact_gaps` verifies the following half-open complements.

| Lane label mod 17 | Gap in the full batch |
|---|---|
| 2 | `[134217728,1338978633)` |
| 13, 12, 5, 4, 15 | `[67108864,1338978633)` on each lane |
| 3 | `[0,1338978633)` |
| 14 | `[0,1338978632)` |

The exact totals are **469,762,048 covered** and **10,242,067,015
remaining**. Omitting tile 00 restores exactly
`[67108864,134217728)` in lane 2. The other lanes are unchanged.
The omission leaves 402,653,184 covered and 10,309,175,879 remaining.
The actual duplicate continuation also fails the partial receipt
checker.

## Conditionally excluded

`PartialBatch` proves the complement and count identities for an
arbitrary sorted list of nonempty half-open receipts in a fixed
window. Its omission theorem restores exactly the removed interval.
A unit fold of faithful residues excludes divisors at the supplied
indices even when the whole-window report fails.

`candidate_requires_published_gap` applies that result to the
prior eight-lane cover. If the exact numerical residues equal the
true modular products on their own lane intervals, a surviving
candidate under the original projection premises must lie in one
of the displayed gaps at a unique lane and address. It also retains
the corresponding cofactor upper bound.

The hash checks establish equality to the pinned compact bytes.
The link to actual GMP product execution, authentic source receipts,
and the original square and candidate-classification hypotheses
remain external. No engine, native scan, seam products or retile
products were replayed here. Every lane still has a gap. Block 33 and
the full $j=9$ signed window remain open.

## Offline inputs and replay

The selected compact members are from
`D13_j9_factor33_six_source.zip`, SHA-256
`813bfca40c46d803647f19145d292d00cf4d46edc9d8e5b594a7673d04d681b1`.
The ancestor metadata and carry are byte-equal to the corresponding
members of `D13_j9_factor33_first_source.zip`, SHA-256
`70ec290ecd86ddc7cdcb83bb66d930161c82dfd83af74b598f514a2f0172129d`.
The scripts read only the included plain-text compact inputs.
`export_batch.py` records the published member hashes, verifies
scope and coordinate bindings, and emits the exact Lean literals.
The inherited projection source is byte-for-byte from
`D13-j9-block33-projection.zip`, SHA-256
`c2a889c82a34c2e7de1e0931015c0a23c5d716e7418398486aa4b67ba1f87595`.

Use Python 3 and Lean 4.28.0 Std. With Lean on PATH, run
`bash replay.sh`. With elan:

```sh
elan toolchain install "$(cat lean-toolchain)"
bash replay.sh
```

The replay verifies `SHA256SUMS`, including the toolchain marker,
regenerates both data modules, and builds in an empty directory.
It audits 24 declarations using the standard Lean kernel axiom
allowlist. Numeric residue checks use `decide +kernel`.
