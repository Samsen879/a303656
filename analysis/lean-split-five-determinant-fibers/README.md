# Split-prime mod-5 determinant fibers

This Lean 4.28.0 Std bundle checks the finite arithmetic in the ordinary
two-square correlation calculation. The source is the
[split local weights and native controls of PR #2783](https://raw.githubusercontent.com/Samsen879/a303656/481bf6615cd12084901c644752ca65153679dd2d/analysis/ordinary-split-prime-mod5-individual-correlation/PROOF.md).

## Counts and hypotheses

Write $Q(x,y)=x^2+y^2$ over `Fin 5`. The invertible change of variables
$(x,y)\mapsto(x+2y,x-2y)$ makes $Q$ the product of the new coordinates.
The two coordinate axes have nine points in their union, eight of them
nonzero. Every nonzero product has four pairs.

The gap is $t-s=2H$. The determinant $J$ in the odd chart is $H$.
In the even chart, available when $H$ is even, it is $H/2$. Thus the
determinant and the gap have the same valuation at 5. The two reduced chart
maps are inverses in Lean. The theorem `physical_class` links their matrix
constraints to the vector norms $j-s$ and $j-t$.

| Reduced condition | Fiber counts |
| --- | --- |
| $J\not\equiv 0\pmod 5$ | 36 at each of $j=s,t$ and 16 at each of the other three residues, for 120 classes |
| $J\equiv 0\pmod 5$, raw | 81 at $j=s=t$ and 16 at each other residue, for 145 classes |
| $5\mid J$ and $25\nmid J$, liftable | 80 at $j=s=t$ and 16 at each other residue, for 144 classes |

The raw common residue consists of $9^2$ pairs. The zero pair maps to the
zero matrix. Each of the other 80 matrices is nonzero and singular, hence
rank one. The fraction of liftable reduced classes at the common residue
is $80/144=5/9$.

## Lift certificate

`IsLift` uses entry representatives in `[0,25)` and fixes the determinant
modulo 25. In the theorem `unit_lift_digit`, the low-digit matrix is $B$.
Write the lift as $B+5E$. Then
`det(B+5E) = det(B) + 5 D_B(E) + 25 det(E)`. At any nonzero reduced
matrix, a cofactor is a unit modulo 5. Fix any three high digits and solve
the resulting affine equation in the fourth. Lean proves existence and
uniqueness of that bounded digit, and conversely proves that every lift
of the zero matrix has determinant divisible by 25. This applies in
particular to targets 5 and 10. The replay ranges over the 625 reduced
matrices to establish the mod-5 tables. The mod-25 proof uses the affine
identity.

## Native checks

- At shifts 4 and 14, from labels (1,0) and (2,1), $n=24$ has vectors
  $(2,4)$ and $(1,3)$. Both are nonzero isotropic modulo 5. The chart
  gives `[[1,0],[2,5]]` of determinant 5. Its rank-one reduction also has
  a lift to determinant 10 via `[[1,0],[2,10]]`.
- At shifts 2 and 52, from labels (0,0) and (3,2), $n=52$ gives the
  two first vectors $(5,5)$ and $(1,7)$, each with second vector
  $(0,0)$. Both integer determinants are 25. The first matrix reduces
  to zero and the second reduces to rank one. This is a counterexample
  to extending the zero-class exclusion to gaps of valuation two.
- The unit control uses shifts 2 and 4 at $n=4$, with determinant 1.

## Replay

From the unpacked directory, run `./replay.sh` with the pinned Elan
toolchain, or pass an explicit Lean binary.

```sh
LEAN=lean sh replay.sh
```

The script checks the source manifest, builds from source in a fresh
temporary directory, audits 37 declarations, and runs the executable
controls. The finite table proofs use kernel reduction via
`decide +kernel`. `Affine.lean` reuses the general integer congruence
lemma from the previous singular-lift bundle. All Lean modules depend
only on Std and the other source files in this bundle.
