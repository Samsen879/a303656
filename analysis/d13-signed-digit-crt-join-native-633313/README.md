# CRT compression for signed receiver roots and quotient digits

The Lean 4.28.0 Std module `SignedDigitCRT.lean` factors the previous
joint shortlist at quotient precision lcm(q1,q2) into its two local
tests. The two signed roots live modulo 26q. The four inverse digits
a,b,x,y live modulo q. The linear inverse relations are tested at 26q
for a,x,y and 2q for b. Both doubled norms are checked modulo 2q.

- `project_member` and `lift_member` connect the six-coordinate model
  to the existing shortlist on two signed roots.
- `shortlist_lcm_iff` gives both directions of exact shortlist membership
  by the two local projections of the same signed pair.
- `glue_iff` certifies the CRT join, including noncoprime moduli.
  `bucketKey_iff` shows only the two signed root labels on the overlap
  are needed as a bucket key. The quotient digits on that overlap are
  forced by cancellation at the correct padded precision.
- `unique_canonical_glue` gives a unique canonical six-coordinate result
  for each matched local pair. These theorems do not enumerate the
  combined square-label table.

## Distinct archived transfer

The original shallow `j=1` key (633313,17), state 1, supplies the
published allowed local lift from [#3338 at
cf6848ebfaf0efc0c2e532165b667868e7e2936c](https://raw.githubusercontent.com/Samsen879/a303656/cf6848ebfaf0efc0c2e532165b667868e7e2936c/analysis/d13-j1-633313-17-valuation-sieve/SHA256SUMS.txt).
This uses the real projection u = 216397950583590030920657 from the
archived pair (296731707169,729271410353), with original receiver
1694572635. Lean checks the physical bounds, AP stride and phase 17.
The exact quotient conditions use E = F*633313 and Q = N/E.
The modular trace is 1430394 at the combined root modulus.

| Quotient precision | Signed root modulus |
|---|---:|
| 17^3 | 127738 |
| 17*19 | 8398 |
| 17^3*19 | 2427022 |

The overlap modulus for roots is 442 and for quotient digits it is 17.
The incompatible local tuples have the same lower root label, 136
modulo 442. Their upper labels are 396 and 318, and their a-digits
are 10 and 7 modulo 17. Each tuple passes its own local test. There is
no joint lift.

The coherent local tuples glue to signed labels (24888,2164) at
modulus 2427022. Lean checks their six-coordinate lift via the two
local tests and proves membership of the larger shortlist. No scan
of that modulus is run. The projected pair has gcd 1 with the exact
reduced owner-31 stock at both factors, and the original remainder
N mod (E*u) is nonzero. Thus the passing local projection is not
stock-admitted. No assertion about the entire signed key follows.

## Replay

```sh
sh replay.sh /path/to/Q6cJointReceiverCut-Std.zip /path/to/Q6cReceiverReconstruction-Std.zip /path/to/Q6cNativeF34-Std.zip /path/to/D13_fixed_U_mixed_q_order_caps.zip
```

Omit the last argument for kernel replay on the included native input.
The archived projection receipt and inherited [#3016 handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)
are included with their original bytes. With the original archive,
the exporter verifies the original receiver, exact scales, physical
chart and owner-31 stock, then regenerates the Lean input byte for byte.
Replay uses a fresh directory and checks 19 new declarations.
