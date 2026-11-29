**A nonunit pivot can be eliminated without losing multiplicity if its divided equation contracts on the correct mixed-precision box.** The top digits left by that solve still enter the remaining equations. When the remaining equations are affine in those digits, a second Smith calculation gives the exact number of original points.

The replay below verifies this on literal polynomial systems at \(p=3,5\). In the positive control, the canonical pivot representative fails the remaining equation, yet its top-digit fibre contains exactly \(p\) solutions.

### Exact transfer theorem

Fix a physical chart modulo \(p^E\), with pivot coordinates \(x_i=x_i^0+p^{w_i}y_i\). Thus \(y_i\) is taken mod \(p^{D_i}\), where \(D_i=E-w_i\). Hold the other chart coordinates fixed. Any preceding unit elimination must give a bijection to original coordinates.

Suppose raw pivot row \(P_i\), required mod \(p^{E_i}\) with \(E_i\le E\), is **pointwise** divisible by \(p^{\lambda_i}\) on the chart. Let \(e_i=E_i-\lambda_i\) with \(0<e_i\le D_i\). Assume the divided pivot map is \(y+H(y)\) on
\[
Y=\prod_i\mathbb Z/p^{e_i}\mathbb Z.
\]
This requires two separate checks:

1. **Box compatibility.** The divided values mod \(p^{e_i}\) depend only on \(y\in Y\).
2. **Strict contraction.** If two inputs agree coordinatewise mod \(p^{\min(d,e_i)}\), their \(H\)-values agree coordinatewise mod \(p^{\min(d+1,e_i)}\).

Iterating \(y\mapsto-H(y)\) fixes one common digit at a time and gives a unique pivot residue \(\hat y\in Y\). Its original pivot solutions are exactly
\[
y_i=\hat y_i+p^{e_i}z_i,\qquad z_i\bmod p^{\delta_i},\qquad \delta_i=D_i-e_i .
\]

Suppose the remaining rows, at their required precisions \(p^{L_j}\), satisfy the **literal affine identity** \(Q=b+Mz\) on this fibre. For integral analytic residuals, one sufficient condition is \(2\min_i(w_i+e_i)\ge\max_j L_j\), since every quadratic tail term then vanishes. Take the Smith exponents \(\sigma_j\) of the augmented matrix
\[
[\,M\mid\operatorname{diag}(p^{L_j})\,]
\]
over \(\mathbb Z_p\). The exact number of original solutions is
\[
\boxed{
\begin{cases}
p^{\sum_i\delta_i-\sum_j L_j+\sum_j\sigma_j},
 &-b\in M\mathbb Z_p^n+\operatorname{diag}(p^{L_j})\mathbb Z_p^r,\\
0,&\text{otherwise}.
\end{cases}}
\]
The augmented column lattice has index \(p^{\sum_j\sigma_j}\), so the residual image has size \(p^{\sum_j L_j-\sum_j\sigma_j}\). A compatible fibre is a translate of its kernel in the finite top-digit domain. Changing the chosen pivot representative translates the top digits and changes \(b\) by an image element, preserving the count.

The pivot proof uses raw **values** mod \(p^{E_i}\) and exact pointwise division. Formal coefficient divisibility is unnecessary. Using Taylor expansion to certify the residual identity is a separate step and requires the actual integral residual or an independently proved affine identity.

### Literal small-prime controls

For each \(p\in\{3,5\}\), set \(N(y)=y^p-y\) and use the original equations
\[
P_1=p(y-t)+px+N(y)^3,\qquad
P_2=px-p^2t,\qquad
Q=y+x-p^2
\]
mod \(p^3\), with \(t\) fixed and \(x=pz\). The pivot data are \(D=(3,2)\), \(\lambda=(1,2)\), and \(e=(2,1)\). The divided pivot map is
\[
\left(y-t+pz+\frac{N(y)^3}{p},\ z-t\right).
\]
The division is valid on values even though the substituted \(P_1\) has coefficient \(1\) on \(y^{3p}\). If \(y'-y\) is divisible by \(p^d\), the difference of the two cubes is divisible by \(p^{d+2}\), since both \(N(y')\) and \(N(y)\) are multiples of \(p\). Division therefore gives strict contraction, and the \(pz\) term respects the unequal box depths.

At \(t=0\), the canonical pivot point is \((y,x)=(0,0)\). Its tail is \(-p^2\), and the top digits contribute \(p^2(z_1+z_2)\). The residual image has size \(p\), giving exactly \(p\) full solutions among \(p^2\) pivot solutions. The matched points \((p^2,0)\) and \((0,0)\) share their residue mod \(p^2\) and satisfy both pivot rows. Only the first satisfies \(Q\). At \(t=1\), the tail is \(1\bmod p^2\), so the affine image cannot cancel it.

The nonlinear term is active at the next precision: for the same two pivot equations at \(t=1,x=p\), the literal solution mod \(p^4\) is \(y\equiv1-p-p^2\bmod p^3\). The linear comparison gives \(y\equiv1-p\bmod p^3\). The replay checks both directly.

Three sharp failures delimit the theorem:

| Removed hypothesis | Literal change | Exact failure |
|---|---|---|
| Box compatibility | Replace \(N(y)^3\) by \(N(y)\) in \(P_1\) | \(y=0,p^2\) have the same truncated pivot coordinate and different pivot compatibility. The full \(t=0\) count is \(1\). |
| Strict contraction | Replace \(p(y-t)\) by \(p(y^2-t)\) in \(P_1\) | The normalized map respects the box, but the \(t=0\) pivot count is \(p^3\) in place of \(p^2\). |
| Affine tail | Use \(p^2y=0,\ y^2=0\bmod p^3\) | The derivative of the tail at zero vanishes. There are \(p\) solutions among \(p^2\) pivot candidates. |


For the finite affine homomorphism require each column times its coordinate period `p^delta_i` to vanish at all required row precisions. This follows for a literal affine identity holding on all integer lifts of the physical fibre; when only representative samples have been checked, it must be established separately.

### Replay

Run `python -B smith_nonunit.py`. The small-prime controls are explicit test systems, not new native catalog lifts.
