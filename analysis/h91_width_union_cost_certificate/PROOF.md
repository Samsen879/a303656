# Exact endpoint-union cost for nearby frozen H91 widths

Use the signed endpoint semantics of [#3126](https://github.com/Samsen879/a303656/pull/3126) and the width band and feasible LCM signatures of [#3131](https://github.com/Samsen879/a303656/pull/3131). The outgoing band is the closed interval [1000000003000000,1000000004048575]; the incoming band is its translate by W. The primary objective is the number of distinct endpoint events after gating by the common clipped veto, plus genuine high-layer reads. A secondary diagnostic nets same-step outgoing/incoming events before adding reads. These are counts, not wall-time.

Represent true odd shells by a root class minus its child class. For each boundary coordinate let x,y be unsynchronized odd multiplicities and let g be the common clipped veto multiplicity. The initial sum x+y needs no correction if x+y+g≤1. At higher multiplicity the desired two-side contribution is 1[x>0 and g=0]+1[y>0 and g=0], and the unmatched diagnostic takes the absolute difference of these two indicators. The required overlap sites are exactly found by noncoprime CRT joins of the shell pairs, with both children removed; overlapping rows are unioned by label at a site. The actual repairs are charged when a next-depth hit can affect the original predicate. This uses no whole-window enumeration.

For global certification write F_out,F_in for the two full literal veto-union counts, G for the common clipped veto union count, E for gated endpoint events, and R for higher-layer reads. On either side pointwise, full failure is bounded by its gated unsynchronized event, its common veto, and a positive correction (which requires a read). Hence E+R ≥ F_out+F_in−2G. The exact outgoing F_out is 125,240. Every incoming band has at least 132,388 raw odd row events by the parent-minus-child floor bounds. All such windows overlap a fixed extended input band, over which the multiplicity-defect list is computed exactly; a signed range-event sweep gives a maximum sliding defect of 7,611. Thus F_in is bounded below uniformly. For any complete feasible LCM signature, G is at most the sum of its actual clipped odd shell counts. These exact uniform bounds retain only the width 1999999996826844 at cost at most 131,533. Direct evaluation there returns 131,473 gated events and 60 reads, while every other width has certified cost at least 140,171.

The comparison with row-based ranking genuinely reverses. Two widths with identical synchronization signature have these exact ledgers:

| Width | Old row-event savings | Gated endpoints + reads | Unmatched + reads |
|---|---:|---:|---:|
| 2000000003238800 | 109,728 | 142,627 | 132,725 |
| 2000000006444778 | 109,722 | 142,596 | 131,370 |

The optimum of the primary objective has unmatched cost 123,009 on the scored shortlist. Global unmatched optimality is not proved by this certificate: simultaneous opposite events may further lower a different width's cost. The actual triple-overlap and tiny direct full-panel controls exercise this distinction.

```sh
set -o pipefail
sha256sum -c SHA256SUMS.txt
python3 -I -B h91_width_union_certificate.py | cmp ROOT_REPLAY.txt -
```
