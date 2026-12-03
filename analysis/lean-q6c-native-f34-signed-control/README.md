# Exact native f34 control for Q6c

This source-only transfer checks the original #3337 f34 allocation with
tau 4717 and k 23229617. The published input identifies the first
receiver by tag 1694572635.

## Frozen inputs

- [#3337 manifest at head 8fcbe8146302cfdbd4dc849e9e5ee168fe914e4a](https://raw.githubusercontent.com/Samsen879/a303656/8fcbe8146302cfdbd4dc849e9e5ee168fe914e4a/analysis/q6c-native-divisor-circle-stock-inverse/SHA256SUMS.txt)
  fixes the source report, verifier and receipt. The included receipt
  has SHA-256 `0ef84c53bde3ca6b0e13d87ec3c965efa4201e8d5dbea47683494a55a9e8ad5c`.
- [The immutable #2691 archive reconstruction](https://github.com/Samsen879/a303656/tree/34e9a45740dab59c18303239e30d568f2b555aa5/analysis/d13-true-qp3-f20-fixed-u-closure)
  supplies `D13_fixed_U_mixed_q_order_caps.zip`, SHA-256
  `0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957`.
  The exporter verifies that archive and the three selected original
  field digests before reading numbers. It checks the cyclotomic identities
  for f34 and reduced f36, including the division by 5302369. It rebuilds
  the first anchor's receiver, both closed V and t endpoints, and the
  literal f34 control. The endpoint digests and V digest must match the
  published receipt before it emits Lean data.
- The three Lean dependency sources are copied verbatim from
  `Q6cCommonStockRecovery-Std.zip`, SHA-256
  `fd0d553f2e1c326981370995f43ad5a7474d7724c5fceab4da5a6ff9901c0e7c`.

## Checked arithmetic

Lean 4.28.0 Std checks the full integers by kernel reduction. In
particular, H = F*G uses the 7,304-bit F and 65,710-bit G, and the tested
V is 73,211 bits. The formal check proves the original branch exponents,
the signed CRT and strong plus depth 4718, the exact shallow depth 4717,
the failure of that deep test with the other sign, the lower and upper
integer V brackets, and both adjacent t bracket comparisons. The V
window theorem proves its equivalence to the squared window for
nonnegative V. The t bracket comparisons are integer inequalities
without a separate Lean real-square-root construction.

The original width W satisfies H²·3^245 ≤ W < H²·3^246. The signed
modular residual is divisible by H² and by 3^246, so the established
bounded-recovery lemma yields the exact positive raw pair, dt=S,
both stock gcds F and G, and the common-stock gcd 1. The original
f34 allocation has unitary stock. The exact f34 window contains only
the published V. For the swapped f36 signs the actual representative
H²−V lies above the closed upper endpoint, and the list of all window
lifts in its CRT class is empty.

The original radicands sigma−T² and sigma−T²+52A are 11 and 29 modulo 31.
Lean proves that neither is an integer square. This is the published
false control with exact S-side recovery, and it fails both original
square conditions.

The archive extraction, SHA authentication, original stock identities
and receiver reconstruction are checked by the separate Python exporter.
Lean checks arithmetic on those exact encodings including B, g, A, S,
sigma, and the receiver tag. This transfer covers only the one f34 control
and its swapped CRT class.

## Replay

```sh
sh replay.sh /path/to/D13_fixed_U_mixed_q_order_caps.zip
```

The archive is required. Replay regenerates the Lean data transiently and verifies the exact SHA-256 before compiling. The generated 456,140-byte data file is not committed. The script uses Lean 4.28.0 from PATH, builds from fresh source copies, and audits 16 declarations. Python uses only its standard library.
