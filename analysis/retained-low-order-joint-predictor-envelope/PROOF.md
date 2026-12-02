A joint-order bound reduces the **squared predictor envelope for the unpaid retained gates by more than 39%** against the order-only comparison. With the same frozen raw norm, the absolute pairing bound drops from an envelope above \(0.00278\) to **strictly below \(0.002167\)**. This pays the remaining predictor term at a smaller bound. It still exceeds the \(1/9500\) slot already assigned to the selected tail and the full residual.

### Joint-order estimate

Let \(\mathcal L\) be the fresh retained gates outside the previously paid high-order class and final five. For \(p\in\mathcal L\), write
\[
a=\operatorname{ord}_p9,\qquad b=\operatorname{ord}_p(5^{18}),
\qquad m=\max(a,b),\qquad h=[a,b].
\]
Let \(\rho_p\) be the collision probability of the unmasked sum of the two phase orbits modulo \(p\). The bound below is uniform over the selected phase.

The frozen posterior domination \(\gamma\lambda_i\le(C_*/z)\mu_i\) remains valid after the past survival mask. Centering the predictor and applying the \(1\)-Lipschitz score bound gives
\[
\mathbb E_Q\|U_p\|_{2,p}^{2}
 \le \frac1p\min\!\left(\frac{300}{49m},
                         \frac{125}{7}\rho_p\right).
\]
The second coefficient is \((25/7)^2(7/5)\) from the inverse second moment. This estimate integrates the actual future scalar in the hinge. Its proof only drops the future survival factor \(c_p^2\le1\) from the upper bound. [Frozen posterior normalization](<pinned/SIGNED_BONFERRONI_TRANSFER.md>) · [Inverse-moment input](<pinned/ADAPTIVE_SOFT_SQUARE_PROOF.md>)

For \(m\ge128\), I obtain
\[
\boxed{\displaystyle
\rho_p\le \frac1{ab}
   +\frac{281}{100}(mh)^{-2/3}+\frac4p .}
\]
To see the two-order dependence, separate the equal-coordinate pairs, of mass \(1/(ab)\). For the others, divide each difference by its starting orbit element. If the two resulting nonzero differences lie in matching cosets of the joint subgroup of size \(h\), there are \(ab/h\) possible starting pairs. The phase multipliers only permute the coset matching. If \(N_m\) is the largest occupancy of a translated joint coset on the larger axis, the nonzero contribution is at most \(N_m/(mh)\).

Here is the explicit root bound at these smaller orders. In the range \(4(mh)^2\le p^3\) set
\[
E=(mh)^{1/3},\quad A=\lfloor E/2^{1/3}\rfloor,\quad
B=\lfloor h/A\rfloor,\quad M=2A,\quad L=\lceil4A/B\rceil.
\]
For the equations \(x^m=\alpha,\ (x-1)^h=\beta\), use monomials \(x^{i+mj}(x-1)^{h\ell}\) with \(i<A,\ j<B,\ \ell<L\). Clearing derivative denominators gives at most \(4A^2-A\) homogeneous constraints for multiplicity \(M\), and there are \(ABL\ge4A^2\) coefficients. The first nonzero \(\ell\)-block has \(AB\le h\) distinct exponents below \(p\), since \(A\ge3E/4\) and \(mh/A\le4E^2/3<p\). Its falling-factorial Vandermonde prevents vanishing to order \(h\) at \(1\), so the auxiliary polynomial is nonzero. The degree divided by \(M\) is less than
\[
\frac{mh}{2A^2}+\frac{2h}{B}
 \le\left(\frac89+\frac{48}{25}\right)E<\frac{281}{100}E .
\]
Here \(A\le4E/5\) and \(A/h<1/6\) follow from \(m\ge128\) and \(m\le h\le m^2\). In the complementary range, character orthogonality and the Jacobi sum bound give \(N_m\le mh/(p-1)+\sqrt p\). Dividing by \(mh>p^{3/2}/2\) costs less than \(4/p\).

### Aggregating the remaining gates

Use reciprocal weight \(1/p\) and total mass \(W=1/50\). Put \(Z=2^{26}\),
\[
K_a=\frac{11}{90Z},\quad K_b=\frac{29}{18Z},\quad
A_0=\frac{K_a}{4}(129/128)^2,\quad C_0=\frac{12}{18Z}.
\]

- For \(m<128\), each of the at most 64 odd orders \(a\) contributes at most \(K_a\) to \(\sum 1/(pm)\), since the corresponding primes divide \(9^a-1\) and \(a\le m\).
- For \(m\ge128\), the reciprocal mass with \(m\le t\) is at most \(A_0t^2\), by summing the odd exponents of \(9\). The mass with \(h\le t\) is at most \(C_0t^{3/2}\). The weighted hexagon bound applied to \(9,5^{18}\) gives log-mass at most \(11t^{3/2}+70t^{1/2}<12t^{3/2}\) for \(t\ge128\). [Weighted hexagon capacity](<pinned/WEIGHTED_HEXAGON.md>)
- Rearranging the two decreasing reciprocal-order weights together gives
  \[
  \sum_{m\ge128}\frac{(mh)^{-2/3}}p
   \le\int_0^W (A_0/u)^{1/3}(C_0/u)^{4/9}\,du
   =\frac92 A_0^{1/3}C_0^{4/9}W^{2/9}
   <\frac{4048}{10^{10}}.
  \]
  This uses the upper bound by the smaller marginal mass for every pair of level sets. The same calculation using \(h\ge m\) alone gives \(3A_0^{2/3}W^{1/3}>486/10^9\).
- For the diagonal, the single-axis layer bounds and Cauchy–Schwarz give \(\sum 1/(pab)\le\sqrt{18K_a\cdot15K_b}<1087/10^{10}\).

Consequently
\[
\sum_{p\in\mathcal L}\mathbb E_Q\|U_p\|_{2,p}^2
\le \frac{300}{49}64K_a+\frac{125}{7}
 \left(\frac{1087}{10^{10}}
      +\frac{281}{100}\frac{4048}{10^{10}}+\frac{4W}{Z}\right)
<\frac{230}{10^7}.
\]
The order-only comparison, \((300/49)(64K_a+2\sqrt{A_0W})\), lies between \(379/10^7\) and \(380/10^7\). A single Cauchy–Schwarz payment with the frozen \(\sum_p\|\Delta_pV\|_Q^2\le\|V\|_Q^2<204/1000\) proves the stated pairing bound. [Frozen raw-square receipt](<pinned/SIGNED_BONFERRONI_CAP.md>)

### Native countercontrol and exact replay

The unpaid retained prime \(77\,283\,359\) has orders \(23663\) and \(38641679\), with the smaller dividing the larger. Its joint order is \(38641679\). The two distinct **literal** labels \((c,d)=(6,0)\) and \((0,104348700)\) both give shift \(730\bmod p\). Both labels enter the original rectangle at \(X=2^{290\,000\,000}\). On phase \((0,0)\), both subgroups consist of squares and their sum avoids zero. Thus \(\rho_p\ge1/(p-1)>1/(ab)\). Multiplying the two individual equality probabilities misses actual collisions in this unpaid gate.


The new bound applies exactly to \(\sum_{p\in\mathcal L}\langle\Delta_pV,U_p\rangle_Q\) on the existing filtration. The low-history pairing, paid tail, full residual, and physical transfer retain their previous allocations. A sharper signed estimate for that same remainder is still needed to close the nonlinear ledger. No new whole-window cap was evaluated.