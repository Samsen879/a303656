# Finite stock covers and modular exclusion

`checkCover_iff` states exactly what the executable checker verifies.
Every listed edge contains the ID of a selected block present in the
supplied stock table. The modulus used in the whole-unit reporter is
the product of those selected block moduli.

A `CandidateWitness` supplies a listed edge and a receipt present in the
reported list. The domain classification must supply the following facts
for each candidate in the intended window.

- The stated local product is congruent to that receipt's recorded factor
  modulo the selected stock product.
- For every stock block whose ID belongs to the candidate's edge, a prime
  divides both the local product and that block's modulus. The prime can
  vary with the block.

`shared_prime` uses a checked intersection to select a block. It proves
that the resulting prime divides the selected block modulus, the combined
modulus, and the recorded receipt factor. The transfer to the recorded
factor uses the congruence modulo the combined modulus and the fact that
the prime divides that modulus. This permits reduced receipt factors.
`wholeUnit_excludes` then shows that an accepted whole-unit report
excludes each candidate supplied by the classification. The report uses
the prior interval ledger and exact modular product checker.

## Control

The edge labels `[30,31]` and `[31,33]` and selected cover `[31]` are
the original D13 j=10 (1,1) rank geometry in
`D13_fixed_U_qp3_j10_s1_sixth_raw.zip`. Its `rank.json` SHA-256 is
`0c8c35419738761524413d84f8f146609fe2962bc8c500039ab818be6f77fa52`.
The executable fixture uses synthetic stock moduli 2, 3, and 5.

| Selected IDs | Combined modulus | Exact control |
| --- | --- | --- |
| `[31]` | 3 | Hits both edges. A right-edge candidate with local product 15 gives no unit report. A separate receipt with factor 7 gives residue 1 and an accepted unit report. |
| `[30,33]` | 10 | Hits both edges. The same candidate is obstructed by prime 5 through block 33. |
| `[30]` | 2 | Misses `[31,33]`. The candidate still has an edge witness, and its residue 1 gives an accepted unit report. |

The native candidate classification, stock-order arithmetic, authenticity
of the stock and receipt inputs, and the native local product congruences
are external. The scope of exclusion is the supplied candidate predicate
and checked whole window.

## Cold replay

Run with Lean 4.28.0 Std release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`.

```sh
LEAN=/path/to/lean-4.28.0/bin/lean sh replay.sh
```

An Elan shim using the pinned `lean-toolchain` also works without
setting `LEAN`. The script checks the source hashes, builds in a temporary
directory, audits 42 declarations, and runs the executable controls.
The four library sources are unchanged from
`D13-modular-receipt-fold.zip`, SHA-256
`9eb94b52a11b8c25ecaafc33fdbba2e2490c94373e9c94fe2687335ce36dc65f`.
