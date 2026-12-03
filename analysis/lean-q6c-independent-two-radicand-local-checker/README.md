# Original two-radicand obstruction

This Lean 4.28.0 Std module checks the original A-side radicands at an
exact reconstructed trace T. It uses R0 = sigma - T² and R1 = R0 + 52A.

`report` computes the residues of A, sigma and T first. The ensuing
products and the canonical square-root enumeration only use residue-size
integers. Each output bit is true exactly when its radicand has a square
root modulo the supplied positive modulus. The two roots may differ.
Modulus zero returns no report. The proof applies to primes and composite
moduli, including higher powers.

A false bit excludes an integer square for that radicand and rules out
the original A-side at the fixed trace. `aSide_iff_signedInverse` gives
the exact converse at the integer level: in the original window retain
L < 0 < M, M + L > 0, the two exact squares, and the literal divisions
a = (M-L)/26 and b = (M+L)/2. This equivalence is for the A-side. The
S-side and the remaining original D13 witness conditions are external.

## Controls

Both exact traces are imported from the hash-pinned source bundles. The
checker shares their native A and sigma.

| Control | Modulus | R0 residue | R1 residue | Modular square bits |
|---|---:|---:|---:|---|
| f34 | 31 | 11 | 29 | false, false |
| f36 | 37 | 8 | 8 | false, false |
| f34 | 3 | 1 | 1 | true, true |
| f36 | 3 | 1 | 1 | true, true |

The mod-3 passes are genuine native false positives if used to
promote an integer witness. Synthetic controls exercise each single
obstruction, a case that passes modulo 3 and fails modulo 9, a genuine
integer A-side, and an exact-square pair L = -2, M = 28 whose 26 division
fails.

## Replay
Use Lean 4.28.0 Std. Run `sh replay.sh` for the standalone theorem, or `sh replay.sh /path/to/compact-f34-dir /path/to/compact-f36-dir /path/to/D13_fixed_U_mixed_q_order_caps.zip` for the native controls. The compact pinned directories are from [#3353](https://github.com/Samsen879/a303656/pull/3353) and [#3356](https://github.com/Samsen879/a303656/pull/3356). All generated Lean data is transient.
