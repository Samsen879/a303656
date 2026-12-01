# A coupled two-axis restoration criterion on the exact native lattice

**A two-axis restoration criterion covers every target address of a finite panel with a suitable period filtration.** On a native five-prime panel, two coupled lifts cover all targets and leave at least **22 of 81** terminal residue pairs. A single physical refinement at \(379^2\) and \(271^2\) defeats both of the coordinate slices through the original anchor. Thus the two-axis cover repairs a failure of each anchored one-axis route.

### Two-axis criterion

Start in a fixed live class \(c=c_*+Lx,\ d=d_*+Dy\). For each fresh inert prime \(p\), let
\[
a_p=\operatorname{ord}_p(3^L),\qquad b_p=\operatorname{ord}_p(5^D).
\]
Choose divisibility filtrations \(1=U_0\mid\cdots\mid U_m\) and \(1=V_0\mid\cdots\mid V_m\) containing all the final axis orders. Assign each prime to the **first** stage \(j\) at which \(a_p\mid U_j\) and \(b_p\mid V_j\). Any row assigned to stage zero must already pass the fixed-class test.

At one lift write \(u=U_j/U_{j-1}\), \(v=V_j/V_{j-1}\) and set
\[
\alpha_p=\frac{a_p}{\gcd(a_p,U_{j-1})},\qquad
\beta_p=\frac{b_p}{\gcd(b_p,V_{j-1})}.
\]
The new rows are either \(x\)-only, \(y\)-only, or mixed, according to which of \(\alpha_p,\beta_p\) exceed one. Define
\[
A=u-\sum_{x\text{-only }p}u/\alpha_p,\qquad
B=v-\sum_{y\text{-only }p}v/\beta_p.
\]
A sufficient condition at every stage is
\[
A,B>0,\qquad
\sum_{\text{mixed }p}
\min\!\left(\frac{u}{\alpha_p A},\frac{v}{\beta_p B}\right)<1.
\]

To prove it, fix any surviving parent. On its \(u\times v\) child grid, an axis row deletes at most \(u/\alpha_p\) columns or \(v/\beta_p\) rows. The remaining rectangle has \(A'\ge A\) columns and \(B'\ge B\) rows. A mixed row hits at most \(u/\alpha_p\) points on each horizontal line and \(v/\beta_p\) on each vertical line, since the corresponding prime-power base read has exactly that multiplicity. Its fraction of the rectangle is therefore at most the summand above. Strict inequality leaves a child. Earlier rows cannot change on this lift, so induction gives one common terminal exponent class for every target vector.

When both active reads of every mixed row are injective, the criterion simplifies to **fewer than \(\max(A,B)\) mixed rows**. This threshold is sharp for arbitrary matching-shaped bad sets: the complete \(A\times B\) rectangle decomposes into \(\max(A,B)\) matchings. Native arithmetic may yield a stronger cap because a row’s actual target fibers need not realize all such matchings.

### Native crossed-period test

Use the published slice-179 address \(n\equiv644012603\bmod695533608\), the live anchor \((10,8)\), and \(L=D=2940465204810\). This preserves the original phase and all five physical rows. The new reduced orders are

| Physical prime | \((a_p,b_p)\) | Stage |
|---:|---:|---:|
| 379 | \((3,1)\) | 1 |
| 271 | \((1,3)\) | 1 |
| 1567 | \((3,3)\) | 1 |
| 163 | \((9,3)\) | 2 |
| 811 | \((9,9)\) | 2 |

Use \(1\mid3\mid9\) on both axes. The first lift leaves a \(2\times2\) rectangle after the strips, and the mixed row removes at most two points. In the second lift, prime \(163\) still reads the old \(y\bmod3\), but is \(x\)-only **within each child grid**. It leaves a \(2\times3\) rectangle, from which \(811\) removes at most two points. This is a joint lift on one parent, with no independence assumption between the old and new reads. Exact union replay over the five literal target-fiber menus improves the guaranteed terminal count from the two-stage bound of eight to **22**. [#2052, original address and winner](https://github.com/Samsen879/a303656/pull/2052/files)

For the one-axis countercontrol, set \(n\) equal to the anchor shift plus \(379\bmod379^2\) and plus \(271\bmod271^2\), on the same physical refinement. The slice \(x=0\bmod3\) has \(v_{379}=1\) for every \(y\). The slice \(y=0\bmod3\) has \(v_{271}=1\) for every \(x\). Both statements hold at prime-square depth, so these are true-norm obstructions on the respective slices. The two-axis criterion still supplies a common unit class for every completion of that address at the other three primes.

Run `python3 -I -B verify.py` to replay the exact physical target-fiber masks, the valuation-one common refinement and literal positive norm control.

Targets absent from a row’s image delete nothing, so the exact maximum in the replay need only range over nonempty fibers.

For any covered finite panel, fix the physical depths and refine the surviving exponent class by the full prime-power periods. The unit reads persist. The fixed-cell Boolean theorem then gives a positive fraction of actual integers with \(\gg(\log X)^{3/2}\) true labels in each refined address, in the stated below-\(\sqrt X\) label bands and near-linear windows. The residue-grid count proves the compatibility needed for that theorem. It supplies no residual covariance estimate or decay rate when the panel grows with \(X\).

This is a finite compatibility result. The arithmetic positives transfer through #2065, not through independence of target residues or labels. The stationary anchored one-axis comparison is scoped to the specified two slices.
