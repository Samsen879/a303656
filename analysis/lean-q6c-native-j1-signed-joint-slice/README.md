# Joint receiver cut on the original shallow j=1 chart

This transfer uses archived signed key (74593,17), state 1, for receiver
1694572635. It works on the stock product coordinate u, so none of the
earlier fixed circle points or synthetic controls are used.

## Source pins

- [#3345](https://github.com/Samsen879/a303656/pull/3345), head
  `f1d04a83737148482d88799dd21f0f23b95cddb6`, supplies the exact signed
  band. Its included receipt has SHA-256
  `af84eedc89473fbac9374afdf408097da07489a7cab17033c7165135170b02df`.
- [#3016 handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json),
  as inherited in #3021 and the archived j=1 replay, supplies the
  common exact denominator and physical e endpoints. The included
  handoff SHA-256 is
  `06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65`.
- The exporter takes the original `D13_fixed_U_mixed_q_order_caps.zip`
  pinned at `0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957`.
  It regenerates the original receiver, verifies the inherited N hash
  and matches the actual A, S, sigma and L endpoints to the frozen f34
  data. It authenticates the chart inputs without rerunning stock engines.

## Verified transfer

Use E = originalDenominator * 74593, Q = N/E, and retain the original
quotient premise u*k=Q. Then e=E*u, d=H*e, t=g*k, and the literal trace
is T=g*k-13*H*E*u. Lean verifies the exact factor products, tag 17,
and clipping from the closed e window to the signed u band
[1835404339067241249680465,1874877200996097484460561] with stride 279072.

The joint cut uses root labels modulo 2288 = lcm(208,286) and the
original doubled norms modulo 176. The same pair must satisfy the
literal divisions by 26 and 2. Two actual CRT slices of the chart are:

| u mod 2288 | First u | Last u | Addresses | Joint result |
|---|---:|---:|---:|---|
| 1 | 1835404339067241256936337 | 1874877200996097484460561 | 989113918639245 | empty |
| 17 | 1835404339067241286797041 | 1874877200996097474413969 | 989113918639244 | contains (86,190) |

Both slices have exact step 39907296. The exclusion on the first
slice is a lower-square obstruction, and the exact finite joint cut
is empty there. Separately, the lower-square obstruction proves
all physical addresses with u mod 11 in {1,3,4,7,8,10} fail the
A-side under the same quotient premise.

At the first address of the second slice, u=17 and k=289 modulo 2288
satisfy the original quotient modulo 2288, with trace residue 716.
The labels (86,190) survive at the combined modulus and project
coherently to the dyadic and 11-adic tests. Their four reduced inverse
coordinates are (4,138,65,76), with doubled norms (114,162) modulo 176.
The L label has an exact negative representative inside the original
L window. This witness is to the joint local label system. Exact
factor divisibility, the original integer roots and any broader
signed-key closure remain separate.

## Replay

Run `sh replay.sh /path/to/compact-joint /path/to/compact-receiver /path/to/compact-f34 /path/to/original-archive.zip` with pinned source directories [#3374](https://github.com/Samsen879/a303656/pull/3374), [#3364](https://github.com/Samsen879/a303656/pull/3364), [#3353](https://github.com/Samsen879/a303656/pull/3353), and the original #2691 archive. Both Lean data files are transient and checked against exact byte digests before building. Lean 4.28.0 Std audits 20 declarations.
