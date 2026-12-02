# Exact split of the odd mod-60 support budget by the represented residue modulo 4

The ordinary A303656 lower support limit is **greater than \(86.476316661\%\)** in both \([1,X]\) and \((X,2X]\). The improvement from splitting the odd group is about \(3.6448884\times10^{-9}\) as a fraction. This comparison holds with the previous total and odd budget caps held exactly fixed. The two individual odd moment upper caps differ, although their intervals still allow their true moments to be equal.

## Exact odd projections of the original labelled sum

Write \(r(k)\) for the number of \(0\le a\le b\) with \(a^2+b^2=k\), and set \(r(k)=0\) for \(k<0\), with \(r(0)=1\). The original shifts are \(s_\lambda=3^c+5^d\) for \(\lambda=(c,d)\), and \(a(n)=\sum_\lambda r(n-s_\lambda)\). Let \(N_Y\) count original labels with shift at most \(Y\). In particular \((1,2)\) and \((3,0)\) are two labels at shift \(28\). [Public witness definition](https://github.com/oeis/oeisdata/blob/main/seq/A303/A303656.seq#L5)

If \(j\in\{1,3\}\), let \(S_j\) consist of the original labels with \(s_\lambda\equiv j-1\bmod4\). This is precisely \(c\) odd for \(j=1\), \(c\) even for \(j=3\). For an odd norm, canonical two-square representations require that the norm be \(1\bmod4\). Thus only \(S_j\) contributes to \(n\equiv j\bmod4\), and on the other odd residue the sum restricted to \(S_j\) is zero.

For real \(X\), on writing \(a_j(n)=\sum_{\lambda\in S_j}r(n-s_\lambda)\) and \(a_{j,1/2}(m)=\sum_{\lambda\in S_j}r(m-s_\lambda/2)\), the exact projection identity is
\[
 \sum_{\substack{X<n\le2X\\n\equiv j\bmod4}}a(n)^2
 =\sum_{\lfloor X\rfloor<n\le\lfloor2X\rfloor}a_j(n)^2
  -\sum_{\lfloor X/2\rfloor<m\le\lfloor X\rfloor}a_{j,1/2}(m)^2 .
\]
It uses the bijection \((a,b)\mapsto(b-a,b+a)\) on the canonical wedge, giving \(r(2k)=r(k)\) with its zero atom. The inverse has integral coordinates since the two coordinates of a representation of even norm have the same parity. The identity applies to any labelled multiset of even integer shifts. In this sequence both shift-\(28\) labels go into \(S_1\) and both half-shifts remain at \(14\). The finite replay checks these two contributions at odd \(n=29\) and even \(n=28\).

For \(h=2^v d>0\), \(d\) odd, the unconditional canonical correlation coefficient per unit length is
\[
 F(h)=\frac{|2^{v+1}-3|}{8\,2^v}\sigma_{-1}(d).
\]
It comes from the signed correlation divided by \(64\), with each canonical vector off the axes and diagonal giving eight signed ordered images. The excluded boundary pairs cost \(O_\epsilon(X^{1/2+\epsilon})\) by the Gaussian divisor bound. In any fixed physical cut with gaps and length at most \(2X\), Chamizo's theorem gives an \(O_\epsilon(X^{71/96+\epsilon})\) uniform error. In the second of its four ranges use the condition \(h^{89/64}\le y\) to bound \(h^{39/128}y^{1/2}\) by \(y^{64/89}\). In the other ranges the exponents are at most \(2/3,71/96,71/96\) after bounding \(h,y\) by \(2X\). The endpoint with smaller norm zero is explicitly counted. [Chamizo, equation (1.2), Theorem 1.1 and Lemma 2.3](https://doi.org/10.1007/s00009-021-01959-3)

Within \(S_j\) all nonzero gaps have \(4\mid h\). The exact difference between the two counts gives coefficient \(F(h)-F(h/2)/2=\sigma_{-1}(d)/8\); this uses the unconditional result twice and no residue-twisted estimate. The available lengths at the original and halved endpoints are exactly in ratio two, up to rounding included in the error. Replacing the available length on the original window by \(X\) costs \(O(X(\log X)^3(1+\log\log X))=o(XN_{2X}^2)\), by the shift sum \(O(X\log X)\) and \(\sup_{h\le2X}\sigma_{-1}(h)\ll1+\log\log X\). For the latter bound apply the \(O(\log y)\) prime Euler product to \(y=\log(2X)\); the remaining primes contribute \(O(1)\) to its log. Identical numerical shifts contribute \(o(XN_{2X}^2)\) even when their labels differ. Indeed, equal shifted values with \(c<c'\), \(d>d'\) satisfy \(c=v_3(5^{d-d'}-1)=O(1+\log\log X)\). This gives \(O((\log X)^2(1+\log\log X))\) labelled equal-shift pairs. The equal-norm square correlation is \(O(X\log X)\) by counting primitive difference directions and perpendicular sum vectors with lengths \(O(\sqrt X)\), with identical vectors costing \(O(X)\). The same arguments work on the initial interval.

## Exact positive series and directed separate caps

Let \(\nu_q(r)\) be the shift distribution from the two eventual exponent cycles modulo \(q\). For \(q=4d\) with \(d\) odd let
\[
 \kappa_{q,j}=\sum_{\substack{r\bmod q\\r\equiv j-1\bmod4}}\nu_q(r)^2.
\]
These masses are normalized using **all** original labels. The expansion of \(\sigma_{-1}\) in the previous coefficient gives the exact limiting energies normalized by \(XN_{2X}^2\)
\[
 C_j=\frac18\sum_{\substack{d\ge1\\d\text{ odd}}}\frac{\kappa_{4d,j}}d
 \qquad (j=1,3).
\]
For fixed \(d\), both labels in \(S_j\) are congruent modulo \(d\) exactly when their shifts agree in the allowed mod-\(4d\) residues. The finite congruence frequencies converge to the stated squared masses; a factor of \(1/4\) would be required if one instead used probabilities normalized within \(S_j\). The sum \(C_1+C_3=C_o\) is the prior odd energy.

For \(q=3^v u,\ 3\nmid u\), put \(\ell(u)=\operatorname{ord}_u(3)\), with \(\ell(1)=1\). Fixing the exponent of \(5\) gives \(\nu_q(r)\le1/\ell(u)\). The corresponding finite count has additional normalized error \(O(1/\log X)\) by counting \(c\) in an initial interval and one residue class of period \(\ell(u)\). The summable envelope \(\sum_q1/(q\ell(u))\) gives passage from finite divisor expansions to the series. In more detail the contribution \(T<q\le X^\delta\) has tail bounded by the envelope and \(O(\delta)\). After \(X^\delta\), the absolute reciprocal-divisor tail at any nonzero gap \(h\le 2X\) is \(O_\delta(\tau(h)X^{-\delta})=O_\delta(X^{-\delta/2})\). Take \(X\to\infty\), then \(\delta\downarrow0\) and \(T\to\infty\).

The shift mass on each allowed residue mod \(4\) is \(1/2\), since \(q=4d\) has an even order in the \(3\)-cycle. Hence the same envelope gives an individual tail bound
\[
 \kappa_{q,j}\le\frac{1}{2\ell(u)}.
\]
Use \(M=4096\), and let \(P_j\) be the exact prefix of \(C_j\) through \(q=M\). The verifier computes \(P_j\) by exact folded convolution of the power indicator polynomials. It uses integer multiplication in base \(2^{16}\), so the ordinary convolution has no carry, and then squares only the residue counts in the chosen mod-\(4\) class. Small cases are independently enumerated. At \(q=164\), the difference of the two local contributions to the odd series is \(3/2099200\), illustrating why no termwise symmetry is available.

Let \(T_o\) be the previous positive order-envelope cap on the total odd tail after \(M\). The imported, standalone order replay computes it with weight \(w_o(q)=1/2\) when \(v_2(q)=2\), zero elsewhere, in the sum \(\sum_q w_o(q)/(q\ell(u))\). This weight is \(q/(8d)\) for \(q=4d\). The calculation groups exact orders through \(16384\), keeping all prime powers up to smooth-prime cutoff \(177147\) in \(3^n-1\) at each order. Subtracting lower divisor-order masses gives the exact smooth contribution. At low orders, the reciprocal-divisor contribution of the remaining \(k\) or fewer large primes is bounded by \(k/(177147-k)\) times the smooth divisor mass, with \(k=\lfloor\log_{177148}R\rfloor\) for the remaining integer \(R\). The odd residual primes preserve the weights. All operations use integers or upward rounded rational sums.

The high-order sum uses the public unweighted bound \(3773/122880\), from dyadic blocks and \(\sigma_{-1}(\prod_{i\le V}(3^i-1))\le(77/24)(7+6\log(V+1))\). In each product the valuation \(e\) at \(2\) is at least \(V\ge16\). Its odd-weight factor is \(1/8\), versus an unweighted \(2-2^{-e}\), giving ratio at most \(8192/131071\). Combining low and high, multiplying by \(3/2\) for the powers of \(3\), and subtracting the finite envelope gives \(T_o<0.0052829478273129\). This is also the convergence argument for the underlying order envelope using the same proof with all weights equal to one. The included previous replay additionally verifies the total cap \(U\) and even cap \(0.092701431602\). [Public unweighted order certificate](https://github.com/Samsen879/a303656/pull/2743/files)

The individual directed caps are \(C_j\le P_j+T_o/2\). To compare fairly to the previous fit, keep the previous odd cap \(O=0.092299749332\) exactly, and put
\[
 \Delta=P_1-P_3,\qquad U_1=(O+\Delta)/2,\qquad U_3=(O-\Delta)/2.
\]
Since \(P_1+P_3+T_o<O\), these are valid upper budgets with \(U_1+U_3=O\). They assign the same rounding slack to each class. The replay gives
\[
\begin{array}{c|c|c}
j&\text{directed lower bound for } C_j&\text{outward upper bound for } U_j\\ \hline
1&0.0435099989910165&0.0461514729050474\\
3&0.0435068025129218&0.0461482764269527
\end{array}
\]
and \(0.0000031964780947<\Delta<0.0000031964780948\). The proof uses this difference of the prefix-based *caps*. No assumption about the sign of \(C_1-C_3\) is needed.

## Sharp three-group allocation within mod 60

Let \(m_r=\mu f_r\) be the first-moment coefficient of class \(r\bmod60\), where \(\mu=\pi/8\). The coefficient follows by taking disk area in each norm residue coset and averaging actual exponent cycles. For clarity the exact profile is
\[
 f_r=\frac{A_3(r)}2[\rho_4(r-2)A_{5,e}(r)+\rho_4(r)A_{5,o}(r)].
\]
Here \(A_3=4/9\) on multiples of \(3\) and \(5/18\) elsewhere, \(\rho_4=(1/4,1/2,1/4,0)\), and \(A_{5,e},A_{5,o}\) are \(4/25\) plus \(1/10\) on \(\{1,4\},\{2,3\}\bmod5\), respectively. The mod-\(4,5\) shift coordinates share the same \(c\)-parity; the mod-\(3\) shift depends on \(d\). This is the joint first profile, not the product of independent mod-\(4,5\) shift marginals. All physical class capacities are \(\lfloor(2X-r)/60\rfloor-\lfloor(X-r)/60\rfloor\). They are asymptotic to \(X/60\). The first-moment asymptotics follow with \(o(XN_{2X})\) error from the lattice boundary count and the geometric shift sum.

The two odd groups have identical first profiles as multisets. To see this, keep \(r\bmod3\), change \(r\bmod4\) between \(1\) and \(3\), and multiply \(r\bmod5\) by \(2\) in the direction \(1\to3\), swapping \(\{2,3\}\) with \(\{1,4\}\) and fixing the zero class.

For each class, let \(z_r\) be any subsequential limit of its normalized squared moment. Then \(z_r\ge60m_r^2\), the sum over classes is at most \(U=0.184361195934\), and the new odd groups have upper caps \(U_1,U_3\). Cauchy–Schwarz reduces the lower support problem to bounding \(\sum_r m_r^2/z_r\) from below under these constraints and the even cap. Set \(U_e=U-O=0.092061446602\), below the valid even upper bound. Use \(\mu^2 K_g\) for the sum of the Jensen floors in a group's chosen high-mean subset and \(\mu b_g\) for its remaining first mass.

| Group | Classes at their Jensen floor | \(b_g\) | \(K_g\) |
| --- | ---: | ---: | ---: |
| Even | 8 | \(47/150\) | \(98/375\) |
| \(1\bmod4\) | 9 | \(1/15\) | \(847/3600\) |
| \(3\bmod4\) | 9 | \(1/15\) | \(847/3600\) |

The exact replay verifies the stated groups and puts the remaining classes at \(z_r=\lambda_g m_r\), where \(\lambda_g=(U_g-\mu^2 K_g)/(\mu b_g)\). Each \(\lambda_g\) is strictly between the largest \(60m_r\) among its free classes and the smallest \(60m_r\) among its floor classes. Both odd slopes are strictly less than \(\lambda_e\). This is the sharp minimum under these moment constraints. The supporting tangent of \(m_r^2/z_r\) gives slope \(-1/\lambda_g^2\) at a free class and at least that on a floor class, where displacements are nonnegative. With \(\delta_g\) the displacements in group budgets, the total objective has increase at least
\[
 -\lambda_e^{-2}(\delta_e+\delta_1+\delta_3)
 -(\lambda_1^{-2}-\lambda_e^{-2})\delta_1
 -(\lambda_3^{-2}-\lambda_e^{-2})\delta_3.
\]
This is nonnegative as the total and both odd caps are saturated, so the summed displacement and each odd displacement are nonpositive. The even allocation also satisfies its own cap.

Set \(D=O-(847/1800)\mu^2>|\Delta|\). The two remaining odd energy budgets are \((D+\Delta)/2,(D-\Delta)/2\). Their first masses are both \(\mu/15\). The change in the optimized support guarantee from the odd subdivision alone is therefore
\[
 \frac{\mu^2 (2/15)^2 D}{D^2-\Delta^2}
 -\frac{\mu^2(2/15)^2}{D}
 =\frac{\mu^2(2/15)^2\Delta^2}{D(D^2-\Delta^2)}>0 .
\]
The even term and every saturated-class capacity are the same as in the earlier fit. With directed rational bounds for \(\pi\) from 24 and 25 alternating terms of \(\arctan(1/2)+\arctan(1/3)\), the earlier fit lies near \(0.8647631629682869\) and the new lower certificate lies in \([0.8647631666131752,0.8647631666131753]\). The gain exceeds \(3.644\times10^{-9}\) independently of any rounding of the previous published percentage. The improvement concerns the original support. It is asymptotic and gives no certified numerical onset.

## Replay

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. The included `parity_input.py` replays the previous unrestricted/even/odd budget and order calculations. The new script checks the exact odd projections and endpoints, both original shift labels, the directed separate odd upper bounds, and the sharp optimization.
