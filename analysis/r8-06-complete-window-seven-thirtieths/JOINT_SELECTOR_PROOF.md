# R8-06: joint optimal allocation and actual constant-mean selector

## Result and scope

Freeze the original common17 mean

\[
m=6504068/6868085,
\qquad \frac1{1+\tau_y}\le b_y\le1-\frac45\tau_y,
\qquad \sum_{y=0}^{16}b_y=17m
\tag{1}
\]

on every actual fiber. Keep b5, all shared exponent clocks and all eight complete-conductor prices from `SECTOR_NORM_PROOF.md`. Jointly optimizing the actual marker and the positive Cauchy allocation gives a certified centered17 cyclic/old3-transient coefficient

\[
\boxed{C<\frac{81565607}{5000000000}=0.0163131214}.
\tag{2}
\]

This includes the same length inflation `1+10^-18` as the previous theorem. It improves both the original waterfill's eight-sector coefficient `0.0165616213` and the fixed-allocation stronger selector's `0.016397808`. No complete exceptional-density number is asserted here without the other raw, endpoint, head, scalar and transient terms.

There is also a rigorous near-matching lower certificate. For **every** positive allocation p summing to one and **every** real marker family satisfying (1), the best coefficient in this exact eight-sector Cauchy scheme, before the negligible length inflation, lies in

\[
\boxed{[0.016313121368809297008128,
        0.016313121368855673906389]}.
\tag{3}
\]

The width is `4.6376898261e-14`. This is a joint optimization obstruction, not merely the numerical stationarity of one table. It fixes m and the eight conductor prices; it is not a lower bound for all mathematical proofs or for actual exceptional densities.

## 1. Original actual projections and optimization domain

For an allowed old history h=(c0,d0,r8), define

\[
\chi_h(k,x,y)=b_5(x)\bigl(b_h(k,x,y)-m\bigr),
\quad 0\le k<8,\quad x\bmod5,\quad y\bmod17.
\]

The actual target is R64=r8+8k. Use the eight orthogonal projectors

\[
P_{j,0}=(A_j-A_{j-1})B_0,
\qquad
P_{j,1}=(A_j-A_{j-1})(I-B_0),
\]

where A_j averages k modulo2^j, A_-1=0 and B0 averages x modulo5. Normalize squared norms by680. Thus

\[
E_i(h;b)=\|P_i\chi_h\|_2^2,
\quad
q_h(p,b)=\sum_i\frac{\rho_i}{p_i}E_i(h;b).
\tag{4}
\]

The order is (j,e)=(0,0),(0,1),(1,0),(1,1),...,(3,1), and

\[
\rho_{j,e}=\frac8{17\,5^e}d_j,
\qquad(d_0,d_1,d_2,d_3)=(1,1/10,1/20,1/40).
\]

Each of the180 actual old histories has40 separate box-and-mean fibers. The entire problem is

\[
\mathcal C^2=\inf_{p_i>0,\ \sum_i p_i=1}\quad
\inf_{\{b_h\}\text{ satisfying (1)}}\quad
\max_h q_h(p,b_h).
\tag{5}
\]

No parity/rotation reduction is assumed in the primal check. Every history and every fiber is regenerated from direct Gaussian residue counts and the same shared u,v modulo8.

## 2. Explicit rational candidate

The frozen allocation has denominator10^18 and numerators

```
475707386584965978
 60652662145780972
211761121222817181
 23158172197315668
139068057116048156
 14409152168025949
 68729533274827529
  6513915290218567
```

They are positive and sum to10^18. The marker candidate is recorded in `joint_selector_proposal.json.gz`. Its `grid` is10^12 and its 180-by40-by17 integer entries use precisely the schema and deterministic rational clipping/mean-repair rule in `WEIGHTED_SELECTOR_PROOF.md`. Its additional fields are `allocation_grid=10^18`, the eight `allocation` numerators, and a rational mixture used only by the lower certificate.

The exact repaired table is `joint_selector_exact_table.json.gz`. This is a complete finite definition of a physical selector. The numerical optimizer is unnecessary for replay. The proposal's SHA256 is

```
dce1b777868d405769f26b05a6eaa9501c565469ad7db6f3edf36ca291e67928
```

The standard-library checker `verify_joint_selector.py` reconstructs all7,200 actual tau vectors, all original boxes, all exact means, all eight projection energies, the unconditional variance and the raw second-moment maximum. It proves

\[
\max_h q_h(p,b_h)(1+10^{-18})
<\left(81565607/5000000000\right)^2.
\]

The maximum occurs among the actual histories (1,d0,0), d0 odd. The near-tied other type is (0,0,6), together with its actual table rotations. Both are present in the original physical chooser controls: native seeds14 and40.

## 3. Every other interface remains explicit

Every entry satisfies b_new<=1−4tau/5. Therefore the pointwise original weighted-raw domination

\[
a^2b_5^2b_{\rm new}^2(Y_X-H_Q)^2
\le
 a^2b_5^2(1-4\tau/5)^2(Y_X-H_Q)^2
\]

preserves the entire original W286 raw bound, including its tail, diagonal, prefix and low-frequency payments. A full-window application may retain the original `Gamma=3788911/4647375` without relying on an R7 raw contraction.

The lower box gives b_new(1+tau)>=1. Every17 mean is exactly m, so the centered remainder still has exact17 depth one. All entries depend only on the allowed phase and actual low target residues; the period still divides680m0. Thus the same original filtration, band budgets, full terminal conductor,36-phase endpoint expansion and physical two endpoints remain applicable.

The maximum unconditional variance is exactly the same as the previous fixed-p stronger table:

\[
\Sigma_{\rm new}=
\frac{31227866788729076869845682122372691663463467}
{38243501112470906378007000000000000000000000000}
<\frac{816553554993}{10^{15}}.
\]

It is slightly larger than the old waterfill Sigma and must be used in the separate new5 transient. The precise replacement is formula(5) of `WEIGHTED_SELECTOR_PROOF.md`; the split5 mean part and split5 separate transient are unchanged. Keeping the old smaller Sigma would be invalid.

The exhaustive new table also retains exactly the forced-fiber maximum of E17 b² and hence the optional sharper raw number77733855371917/96323140763325. The conservative original raw domination above is enough and does not require that refinement.

## 4. Joint convexity from one square

For p,p*>0 and vectors x,x*,

\[
\frac{\|x\|^2}{p}
-\frac{\|x^*\|^2}{p^*}
-\frac{2\langle x^*,x-x^*\rangle}{p^*}
+\frac{\|x^*\|^2}{(p^*)^2}(p-p^*)
=
\frac1p\left\|x-\frac p{p^*}x^*\right\|^2\ge0.
\tag{6}
\]

Set x=sqrt(rho_i) P_i chi_h. Since chi_h is affine in b_h, this proves the full joint tangent inequality in both p and b without appealing to a numerical optimization theorem.

Choose the two actual histories A=(0,0,6), B=(1,1,0), with

\[
\lambda=61676571182873201/125000000000000000,
\quad 0<\lambda<1,
\]

and define F= lambda q_A+(1−lambda)q_B. Every max_h q_h is at least F. At the rational candidate (p*,b_A*,b_B*), sum (6) over all sectors and both histories. This gives

\[
F(p,b_A,b_B)\ge
F^*+g_p\cdot(p-p^*)
+\lambda g_A\cdot(b_A-b_A^*)
+(1-\lambda)g_B\cdot(b_B-b_B^*).
\tag{7}
\]

Here

\[
(g_p)_i=-\frac{\rho_i}{(p_i^*)^2}
 [\lambda E_i(A;b_A^*)+(1-\lambda)E_i(B;b_B^*)],
\]

and g_A,g_B are the exact gradients of q_A,q_B with p fixed at p*. All of these are rational.

## 5. Exact minimization of the tangent

The p part in (7) is minimized over the simplex at the least coordinate of g_p:

\[
\inf_{p>0,\ \sum p=1}g_p\cdot(p-p^*)
=\min_i(g_p)_i-\sum_i p_i^*(g_p)_i
=\min_i(g_p)_i+F^*.
\tag{8}
\]

Use of an infimum is harmless at a boundary vertex; it remains a lower bound for every strictly positive p. This term is approximately−2.06411e-20 at the rational certificate.

The marker linear problems separate into80 original fibers. On a fiber, start at its17 rational lower bounds and assign the remaining required mass to coordinates in nondecreasing exact gradient order, stopping at each upper bound. This is an exact linear optimum: any transfer from a filled coordinate to an unfilled receiving coordinate has nonnegative cost. The replay explicitly verifies all these exchange inequalities and all box-and-sum conditions.

The weighted sum of these80 minima is approximately−1.513083154e-15. Combining it with (8) and F* gives a positive rational lower bound L for every admissible p and every admissible marker family. Taking exact integer-square-root outward bounds proves

\[
\sqrt L\ge0.016313121368809297008128.
\]

The all180-history primal certificate gives

\[
\mathcal C\le0.016313121368855673906389.
\]

This proves (3). Only two real histories are needed for the lower side; all histories are checked for the upper side. No floating convergence status or finite-grid restriction is assumed in the lower theorem.

## 6. Short replay and the next strict boundary

```
python3 -I -B verify_sector_norm.py
python3 -I -B verify_joint_selector.py
python3 -I -B joint_selector_dual.py
```

The first command only supplies the prior comparison certificate; the new upper and lower claims are exact finite rational checks. The marker table itself and all necessary projection matrices are reconstructed or included in the scripts. Neither NumPy nor SciPy is needed for the certificate replay.

The strict next boundary is now changing the common mean, the admissible boxes/profile argument, or the actual complete-conductor norm prices/filtration. Further optimization of the marker or the eight p values at this same mean and these prices cannot lower this scheme's coefficient beyond (3). This does not rule out a different norm inequality, a finer sector split, or a different full-window ledger.
