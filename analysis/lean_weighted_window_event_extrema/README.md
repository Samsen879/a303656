# Fixed-width weighted boundary events

This flat Lean 4.28.0 Std development uses integer weights, which may be zero or signed. For weights with a common positive rational denominator, it applies to their integer numerators.

## Mathematical interface

The fixed-width sum starts at a signed integer. Moving right adds the old upper successor and drops the old lower point. Moving left adds the old lower predecessor and drops the old upper point. Both formulas hold for width zero, where the added and dropped point coincide. Subtracting any constant comparator keeps the same step increments.

A ledger position `t` describes the change from state `t` to state `t+1`. The explicit completeness contract requires strictly increasing positions, each below the horizon, and zero change at steps absent from the ledger. `constant_between` proves constancy across every gap. `scan_prefix` identifies exact output prefixes with sums of the supplied increments. `scan_checkpoints` proves that the event scan equals the initial state followed by every post-event state. `extrema_from_scan` proves that the minimum and maximum of this list bound all allowed states and are both attained.

For products of row factors, `weight_split` retains every active factor and the neutral factor of every other row. `factorized_delta` subtracts the two separately grouped boundary products even when events tie across sides. `complete_from_rows` expresses what a merged position stream must cover. It must list each in-range step at which any row factor differs from its neutral value on either side. The mathematical contract leaves generation and authentication of a supplied stream external.

The synthetic fixture has three active entering factors and two active leaving factors tied at one position. The exact first change is -20. Keeping just the first active factor on each side gives 30. Omitting that position fails completeness. Its exact scan is `[90,70,60,78]`, with a repeated true minimum at two successive shifts.

## Pinned H91 reversal

The [#3082 source and log](https://github.com/Samsen879/a303656/tree/7726d2e0f7a9b1063236f0d68c1e50fb6ed82fcb/analysis/h91_frozen_signed_boundary_shifts) give the old shift -2269918 and the next left shift -2269919. Both windows have width 665920626. The entering point is -335174676 and the leaving point is 330745950. Optional extraction hashes the source and log, reads those two records, and recalculates just the row-15139 orbit from the [frozen #1434 source](https://github.com/Samsen879/a303656/tree/66300dd3286810e938bd60a940e7662cab56aa15/analysis/h91-frozen65000-exact-sparse-density). This yields period 757 and roots 391 and 538. The entering residue is 700 and the leaving residue is 538.

Lean verifies the local factors 15140 and 1 and proves the scaled difference `15139 * otherScale` from the two point-weight equalities. The normalized difference is therefore exactly 15139/15140 with positive denominator `15140 * otherScale`. Given the archived before-shift outward bracket, the conditional theorem proves the sign changes from negative to positive. The other rows' common factor and the before-shift bracket are explicit premises. Authenticity of the complete native event stream and its global extrema are outside this replay.

## Cold replay

Use the included Elan marker or set `LEAN` to a Lean 4.28.0 release binary.

```sh
bash replay.sh
```

This checks hashes and copies source and the toolchain marker to a clean compiler directory. It audits 26 declarations and uses kernel reduction for closed controls.

Optional byte-exact regeneration needs the #3082 `SHA256SUMS`, `README.md`, `replay.py` and `replay.log`, plus the #1434 `verify.py` and `base_plane_verify.py`. All byte pins are in the extractor.

```sh
set -o pipefail
python3 -IB extract_native_reversal.py SOURCE_3082_DIR SOURCE_1434_DIR | cmp NativeReversalData.lean -
```
