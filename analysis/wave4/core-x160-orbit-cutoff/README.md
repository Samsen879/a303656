# CORE-X160 — Orbit-dependent head and reflected tail

A303656 remains unresolved. On the balanced, unextended P53 rectangle used in [X156](https://github.com/Samsen879/a303656/pull/3972), the actual joint power-orbit density gives a pointwise correction on two growing cutoff ranges. The late range retains an explicit complete-mass offset.

## Setup

Write the retained residual as \(m_{ij}=n-9^i-25^j>0\), and use the balanced product weights \(w_{ij}=a_i b_j\) with total \(W\). Each coordinate weight is nonincreasing, lies in \([0,1]\), and sums to half the coordinate length. Both lengths are \(\gg L=\log n\) on the X154 CRT family. Use the X156 facts that the retained residuals are \(5\bmod8\) and that the allowed divisor filter is preserved by complementation. Denote the allowed set by \(Q\). Its moduli are coprime to 15. Let \(P_n(t)\) be the signed actual prefix, including divisors equal to \(t\), and put \(\tau_n=P_n(\infty)/W\).

For \(q\in Q\), let \(r_q(n)\) be the fraction of the joint period rectangle \(\operatorname{ord}_q(9)\times\operatorname{ord}_q(25)\) on which \(9^i+25^j\equiv n\bmod q\). Use period one at \(q=1\). Define
\[
F_n(u)=\sum_{q\in Q,\ q\le u}\chi_4(q)r_q(n),\qquad
G_n(t)=\sum_{q\in Q,\ q\le n/t}\chi_4(q)r_q(n)
 \frac{\sum_{i,j}w_{ij}\mathbf1_{m_{ij}>tq}}{W}.
\]
The strict inequality is required even when \(tq\) is an integer.

## Pointwise estimates

Uniformly for \(u,t>0\) with \(u\ge1\) and \(n/t\ge1\),
\[
\left|P_n(u)/W-F_n(u)\right|\ll u^2/L,\qquad
\left|P_n(t)/W+G_n(t)-\tau_n\right|\ll (n/t)^2/L.
\]
For the proof fix a modulus \(q\) and let \(f(i,j)\) be its hit indicator. Put \(g(j)\) equal to its period mean in \(i\). For either the full rectangle or the mask \(m_{ij}>tq\), call the mask \(M_{ij}\). Each section in one coordinate is an initial segment. The multipliers \(a_i M_{ij}\) in the first coordinate are nonincreasing. The partial sums of \(f(i,j)-g(j)\) have absolute value at most \(\operatorname{ord}_q(9)\). Summation by parts therefore bounds the first replacement error after normalization by \(2\operatorname{ord}_q(9)/I\), with \(I\) the first length.

Next the multiplier in the second coordinate is \(b_j\sum_i a_iM_{ij}\), nonincreasing and bounded by \(\sum_i a_i\). The sequence \(g(j)-r_q(n)\) has absolute partial sums bounded by \(\operatorname{ord}_q(25)\). Another summation by parts gives normalized error at most \(2\operatorname{ord}_q(25)/J\). This reasoning uses the exact height mask on actual cells. Each order is at most \(q\) and summing the errors through the relevant cutoff gives the estimates.

For the late formula, \(d>t\) is equivalent to \(m_{ij}>tq\) for its complementary divisor \(q=m_{ij}/d\). The allowed filter and character sign are preserved. This gives \(P_n(t)/W=\tau_n-G_n(t)+O((n/t)^2/L)\). In particular the late formula does not approximate \(m_{ij}\) by \(n\).

## Absolute sign and scope

For \(1\le Y<\sqrt n\), use \(F_n(t)\) on \([1,Y]\) and \(\lambda-G_n(t)\) on \([n/Y,n]\), where \(\lambda\) is a scalar reference level. The early normalized discrepancy has absolute value \(O(Y^2/L)\). On the late range it equals \(\tau_n-\lambda+O(Y^2/L)\). Thus its negative part differs uniformly from \((\lambda-\tau_n)_+\) by \(O(Y^2/L)\). These statements hold for any number of disjoint blocks of the two ranges at the same target.

The normalized early squared negative energy and the late squared negative energy at \(\lambda=0\) are each \(O(Y^4/L^2)\), by integrating the pointwise error against \(dt/t\). Here \(\tau_n\ge0\) follows from the sum-of-two-squares divisor identity and completeness of the filter on the retained residuals. At the positive P53 reference level \(\lambda=\widetilde C\), late absolute negativity instead depends on \(\widetilde C-\tau_n\). Using X154's stated lower bound \(\widetilde C\gg L^{-1/60}\), the uniform uncertainty is \(o(\widetilde C)\) for \(Y=L^\alpha\), \(0<\alpha<59/120\). This controls cutoff-dependent variation while preserving the possibility of a common negative offset. The positive reference level and the intervening cutoffs remain unresolved for global CE.

## Exact cross-check

The orbit correction must use the joint modulus. For the same CRT residues \(n\equiv1\bmod19\), \(n\equiv2\bmod31\), the joint residue modulo 589 is 343.

| Modulus | Orbit lengths | Hits by distinct orbit intersection | Hits by independent full exponent-square enumeration |
|---:|:---|---:|:---|
| 19 | 9, 9 | 4 | 4 of 81 |
| 31 | 15, 3 | 3 | 15 of 225 |
| 589 | 45, 9 | 1 | 5 of 2025 |

The joint density \(1/405\) differs from the product \(4/1215\). The two computations cycle the distinct residue sets and enumerate all exponent pairs over the least common period, respectively. This uses the X154 family with no broad target scan or settlement.
