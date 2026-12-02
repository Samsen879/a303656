# Ordinary two-square mod-3 determinant arithmetic

This bundle checks the integer lattice reduction in [PR #2763](https://github.com/Samsen879/a303656/pull/2763) and [PR #2765](https://github.com/Samsen879/a303656/pull/2765). The two published proofs were read at commits `0460d18d1fe42ee99dad85ae5a0d3dd6fc7def33` and `9b18e294fa932f42e32f5589b74e75bf52d26995` and matched their source checksums.

## Integer bijection and physical endpoint

`Gap H` is the type of signed ordered vector pairs with squared-norm gap 2H. For odd H, `forward` and `inverse` are exact inverses between that type and `Determinant H`, whose matrices have determinant H and whose reduction modulo 2 is the identity or the swap matrix. The map first forms D = U − V and S = U + V. The gap forces both components of D and S to be odd. The conversion uses D = (a+b,a−b) and S = (d−c,d+c). Both inverse divisions are integral on the specified domains.

Write t = s+2H and n = s+‖U‖². Lean proves n−t = ‖V‖², ‖M‖²_F = 2(n−s−H), and ‖M‖²_F−2H = 2(n−t). The lower endpoint n=t is exactly V=0 and Frobenius square 2H. In the reverse direction the physical point is s+H+‖M‖²_F/2. The bound at X has squared radius T² = 2(X−s−H), so T²−2H = 2(X−t). The rational open-closed endpoint test uses a positive cleared denominator. The positive-part identity also handles a window crossing t.

## Exact finite mod-3 checks

Lean enumerates all 81 residue matrices once and checks these distributions in Frobenius residue order 0, 1, 2.

| Determinant modulo 3 | Counts |
| --- | --- |
| 0 | 1, 16, 16 |
| 1 | 16, 4, 4 |
| 2 | 16, 4, 4 |

For nonzero determinant residue, the 16 matrices belong to the physical residue distinct from s and t. For the singular control at H=3 and shifts (2,8), the physical order 0, 1, 2 gives 16, 16, 1. Extending the nonsingular formula would give 4 in physical residue 2, whereas the exact count is 1.

The executable checks both parity classes at n=t, and checks a fractional window with X=123/4 against the matrix inequalities. The kernel also checks an even-H example outside the required parity classes and the clipped radius difference for a rational cut below t.

The results concern the integer transformation, physical endpoints, and finite residue tables. The singular table is raw modulo 3; it is not a table of liftable classes. The zero matrix is eliminated by the determinant condition modulo 9 in [#2768](https://github.com/Samsen879/a303656/pull/2768).

## Replay

Run with Lean 4.28.0 Std, commit `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`, from the extracted directory.

```sh
LEAN=lean sh replay.sh
```

The script checks source hashes, compiles clean sources, audits theorem dependencies, and runs the finite controls. The included toolchain pin can also be used with Elan.
