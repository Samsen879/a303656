# Even and odd second-moment budgets for ordinary A303656 witnesses

Separate parity budgets improve the mod-\(60\) Cauchy–Schwarz lower support limit to **\(86.476316\%\)** in both \([1,X]\) and \((X,2X]\). This improves the \(86.370224\%\) certificate that used one shared budget. The result is asymptotic and has no certified numerical onset.

Let \(r(k)\) count \(0\le a\le b\) with \(a^2+b^2=k\), setting \(r(0)=1\) and \(r(k)=0\) for \(k<0\). The original labelled shifts are \(s_\lambda=3^c+5^d\), \(\lambda=(c,d)\), with all four coordinates nonnegative integers. Set \(a(n)=\sum_\lambda r(n-s_\lambda)\), and let \(N_X\) count labels with \(s_\lambda\le X\). Both labels \((1,2),(3,0)\) of shift \(28\) occur throughout. [Public witness definition](https://github.com/oeis/oeisdata/blob/main/seq/A303/A303656.seq#L5)

## Exact parity split

The map \((a,b)\mapsto(b-a,b+a)\) gives \(r(2k)=r(k)\). Its inverse sends \((u,v)\) to \(((v-u)/2,(v+u)/2)\). Those coordinates are integral for even squared norm, since \(u,v\) have the same parity. This includes \(k=0\).

All shifts are even. Put \(a_{1/2}(m)=\sum_\lambda r(m-s_\lambda/2)\), keeping the original labels. For real \(X\),
\[
 \sum_{\substack{X<n\le2X\\2\mid n}}a(n)^2
 =\sum_{\lfloor X/2\rfloor<m\le\lfloor X\rfloor} a_{1/2}(m)^2 .
\]
Thus both physical endpoints, the even-class capacity \(\lfloor X\rfloor-\lfloor X/2\rfloor\), and the two copies of the half-shift \(14\) are exact. Subtracting from the full moment gives the odd contribution. There is an identical reduction on the initial interval.

For \(h=2^j d>0\) with \(d\) odd, the canonical unconditional shifted-correlation coefficient is
\[
 F(h)=\frac{|2^{j+1}-3|}{8\,2^j}\sigma_{-1}(d),\qquad
 \sigma_{-1}(d)=\sum_{v\mid d}\frac1v.
\]
This is the signed coefficient divided by \(64\). Each nonboundary canonical vector has eight signed ordered images. The axes, diagonal and zero norm contribute \(O_\epsilon(X^{1/2+\epsilon})\) for any fixed cut and gap at most \(2X\), since a prescribed squared norm has \(O_\epsilon(X^\epsilon)\) representations by the Gaussian divisor bound. Chamizo's theorem gives \(O_\epsilon(X^{71/96+\epsilon})\) uniformly for the unrestricted signed count when cut and gap are at most \(2X\). The four ranges give exponents at most \(2/3,64/89,71/96,71/96\) by using the range condition \(h^{89/64}\le y\) in the second range, with \(y\) the cut in the smaller norm. The zero-length cut follows directly from the zero norm. [Chamizo, equation (1.2), Theorem 1.1 and Lemma 2.3](https://doi.org/10.1007/s00009-021-01959-3)

For an even positive gap \(h\) the even coefficient per unit original length is exactly \(F(h/2)/2\), by the half-shift reduction. The odd coefficient is
\[
 F(h)-F(h/2)/2=\frac18\mathbf1_{4\mid h}\sigma_{-1}(h/2^{v_2(h)}).
\]
The difference is zero at \(v_2(h)=1\), and is \(\sigma_{-1}(d)/8\) at every \(v_2(h)\ge2\). These formulas use the unrestricted correlation on two exact lattice counts. No twisted correlation is assumed.

## Limiting energies and positive envelopes

Write \(\kappa_q=\sum_r\nu_q(r)^2\), where \(\nu_q\) is the shift distribution from the Cartesian product of both eventual exponent cycles modulo \(q\). Use \(C_e,C_o\) for the two second-moment coefficients in the normalization \(X N_{2X}^2\) on the physical window. Their sum is \(C\). The half-shift energy normalized by its own length is \(2C_e\). Expanding the preceding divisor coefficients gives
\[
 C_o=\frac18\sum_{\substack{d\ge1\\d\text{ odd}}}\frac{\kappa_{4d}}d,\qquad
 C_e=\sum_{\substack{d\ge1\\d\text{ odd}}}
       \frac{\kappa_d/16-\kappa_{4d}/32}{d}
       +\frac38\sum_{8\mid q}\frac{\kappa_q}{q}.
\]
Indeed, for the total \(C\) the coefficients are \(1/(16q)\) on odd \(q\), zero on \(q\equiv2\bmod4\), and \(3/(8q)\) on \(q\equiv0\bmod4\). In the signed divisor expansion the terms for \(d,2d\) pair exactly, since all shifts are even and \(\kappa_{2d}=\kappa_d\). The paired coefficient on \(4d\) is \(3/(32d)\); subtracting the odd coefficient changes it to \(-1/(32d)\).

To justify the limits, for \(q=3^v u,\ 3\nmid u\) write \(\ell(u)=\operatorname{ord}_u(3)\) and \(\ell(1)=1\). Freezing one label and the other \(d\) bounds the normalized finite collision count by \(1/\ell(u)+O(1/\log X)\), since the unfixed \(c\) runs through an initial interval and the congruence modulo \(u\) occupies at most one class modulo \(\ell(u)\). At fixed \(q\) the count tends to \(\kappa_q\) by completing the exponent cycles, and pairs with equal numerical shift have vanishing relative weight. The order envelope \(\sum_q1/(q\ell(u))\) is summable by the estimate proved below. For a fixed cutoff \(T\), the finite tail \(T<q\le X^\delta\) is bounded by the envelope tail and \(O(\delta)\). Beyond \(X^\delta\), each nonzero gap \(h\le2X\) contributes \(O(\tau(h)X^{-\delta})=O_\delta(X^{-\delta/2})\). Taking \(X\to\infty\), then \(\delta\downarrow0\) and \(T\to\infty\), gives the claimed series for the average of either parity coefficient.

The uniform analytic errors are \(o(XN_{2X}^2)\) after summation. Replacing the more precise available length by \(X\) costs \(O(X(\log X)^3(1+\log\log X))\) using \(\sum_\lambda s_\lambda=O(X\log X)\) and \(\sup_{h\le2X}\sigma_{-1}(h)\ll1+\log\log X\), the latter by splitting prime factors at \(\log(2X)\). For equal numerical shifts, distinct labels ordered with \(c<c'\), \(d>d'\) have \(c=v_3(5^{d-d'}-1)=O(1+\log\log X)\). Counting \(c,d,d'\) gives at most \(O((\log X)^2(1+\log\log X))\) such pairs including identical labels. Their correlation is \(O(X\log X)\) by writing a nonzero difference vector of two equal-norm points as an integer multiple of a primitive vector and counting sum vectors on its perpendicular integral line. In a shell of maximum coordinate \(j\), there are \(O(j)\) directions with \(O((1+\sqrt X/j)^2)\) choices of multiple and sum, and identical vectors cost \(O(X)\). These equal-shift terms are therefore \(o(XN_{2X}^2)\) in either parity. The same coefficients on the initial interval follow by the identical argument, with its own \(N_X\).

For odd \(d\) the projection of even residues mod \(4d\) to residues mod \(d\) has two slots per fiber. Their squared mass lies between one half and one times the square of the total mass. Consequently
\[
 \kappa_d/2\le \kappa_{4d}\le\kappa_d.
\]
This gives a nonnegative paired even contribution between \(\kappa_d/(32d)\) and \(3\kappa_d/(64d)\). For a positive upper envelope use three weights
\[
 w_e(q)=\tfrac{3}{64}\mathbf1_{q\text{ odd}}+\tfrac38\mathbf1_{8\mid q},
 \quad
 w_o(q)=\tfrac12\mathbf1_{q\equiv4\bmod8},
 \quad
 w_C(q)=\tfrac1{16}\mathbf1_{q\text{ odd}}+\tfrac38\mathbf1_{4\mid q}.
\]
The positive tails are bounded using \(w(q)/(q\ell(q/3^{v_3(q)}))\). With modulus cutoff \(M=4096\), the even pairs with \(d\le M/4\) are computed exactly. For \(M/4<d\le M\), compute \(\kappa_d\) and use the two-sided fiber bounds. The \(q\equiv0\bmod8\) terms are exact through \(M\). Beyond \(M\) retain the \(w_e\) envelope. For the odd and total brackets, compute the exact prefixes through \(M\) and apply \(w_o,w_C\) to the remaining tails.

## Reproducible order bound

Each of the three weights depends only on \(v_2(q)\), so the factor from summing powers of \(3\) is \(3/2\). Reduce to \(\sum_{3\nmid u}w(u)/(u\ell(u))\). For the low orders \(n\le U_0=16384\), let \(A_n\) be the factor of \(3^n-1\) made of primes at most \(P=177147\), and \(R_n=(3^n-1)/A_n\). The weighted divisor mass
\[
 M_n^w=\sum_{d\mid A_n}w(d)/d
 =\sigma_{-1}(A_n/2^{v_2(A_n)})\sum_{i=0}^{v_2(A_n)}2^{-i}w(2^i)
\]
is the sum of the exact smooth-order masses \(J_m^w\) for \(m\mid n\). This uses \(d\mid3^n-1\) if and only if \(\ell(d)\mid n\). The verifier subtracts the proper divisor orders in increasing order. For odd \(p\ne3\), the prime powers in \(A_n\) are found by \(o=\operatorname{ord}_p(3)\) and \(v_p(3^n-1)=v_p(3^o-1)+v_p(n/o)\) when \(o\mid n\), by binomial expansion. At \(p=2\) the power is \(2\) for odd \(n\) and \(2^{2+v_2(n)}\) otherwise, from the corresponding expansion for \(9^{n/2}\). The smooth contribution is \(\sum_{n\le U_0}J_n^w/n\).

For the omitted primes use \(k_n=\lfloor\log_{P+1}R_n\rfloor\), found by integer comparison. At most \(k_n<P\) distinct primes divide \(R_n\); all are odd, so multiplying a smooth divisor by a residual divisor preserves its weight. The excess factor is bounded by
\[
 \sigma_{-1}(R_n)-1\le(1+1/P)^{k_n}-1\le k_n/(P-k_n).
\]
Thus the nonsmooth low-order contribution is at most \(\sum_{n\le U_0}M_n^w k_n/[n(P-k_n)]\). The replay rounds each term in these two sums upward at scale \(10^{24}\).

For high orders use \(B_V=\prod_{i\le V}(3^i-1)\) and the public bound
\[
 \sigma_{-1}(B_V)\le (77/24)(7+6\log(V+1))\qquad(V\ge4096).
\]
One proof uses the central-binomial Chebyshev bound \(\theta(x)\le4\log 2\,x<3x\), giving \(\sum_{p\le y}\log p/(p-1)\le6+3\log y\) by partial summation and \(\sum_{n\ge2}2\log n/n^2<3\). With \(y=(V+1)^2\), compare the Euler product over \(p\le y\) at \(1\) to its value at \(1+(6+3\log y)^{-1}\). Their ratio is at most \(e\), and the latter is at most \(7+3\log y\) by integral comparison with the zeta series. The primes above \(y\) in \(B_V\) contribute at most \(2\log B_V/(y\log y)\le1/\log(V+1)\) to the log product. Since \(\log(V+1)>7\) and \(e<11/4\), the combined constant is at most \((11/4)(7/6)=77/24\). In the block \(2^jU_0<\ell(u)\le2^{j+1}U_0\) every \(u\) divides \(B_{2^{j+1}U_0}\). Bounding the logarithm by \((j+2+\log_2 U_0)(7/10)\) and summing the two geometric series gives the high-order unweighted upper \(3773/122880\). This also proves convergence of the order envelope. [Public #2743 order certificate](https://github.com/Samsen879/a303656/pull/2743/files)

For each such \(B_V\), \(e=v_2(B_V)\ge V\ge16\). The unweighted factor for \(2^e\) is \(2-2^{-e}\). The corresponding factors for \(w_e,w_o,w_C\) are \(9/64-(3/8)2^{-e}\), \(1/8\), and \(1/4-(3/8)2^{-e}\). Thus multiply the high-order upper by \(9/128,\ 8192/131071,\ 1/8\), respectively. The odd multiplier uses the lower bound \(2-2^{-16}\) on the unweighted factor. As all other prime factors are odd the corresponding weighted-divisor inequality holds for the whole product. Finally multiply each envelope by \(3/2\) and subtract its exact prefix through \(M\). The resulting directed brackets are
\[
\begin{aligned}
 0.086383029271 &< C_e < 0.092701431602,\\
 0.172766058542 &< 2C_e < 0.185402863204,\\
 0.087016801503 &< C_o < 0.092299749332,\\
 C &< 0.184361195934 .
\end{aligned}
\]

## Optimization with parity budgets

Write \(\mu=\pi/8\) and let \(\mu f_r\) be the normalized first moment in represented class \(r\bmod60\). Each class has normalized capacity \(1/60\). For the first profile set
\[
 A_3(r)=\begin{cases}4/9&3\mid r\\5/18&3\nmid r,\end{cases}\quad
 \rho_4=(1/4,1/2,1/4,0),
\]
and \(A_{5,e}(r)=4/25+(1/10)\mathbf1_{r\bmod5\in\{1,4\}}\), \(A_{5,o}(r)=4/25+(1/10)\mathbf1_{r\bmod5\in\{2,3\}}\). Then
\[
 f_r=\frac{A_3(r)}2\big[\rho_4(r-2)A_{5,e}(r)+\rho_4(r)A_{5,o}(r)\big].
\]
Here the mod-\(3\) shift depends on \(d\) and is independent of the mod-\(4,5\) shifts, which share the parity of \(c\). The norm distributions themselves factor by CRT. The first moments on the actual windows follow from counting disk points in residue cosets and dividing by eight outside the axes and diagonal. The sum of the area corrections is \(O(\sum_\lambda s_\lambda)=O(X\log X)\). The exact class denominator on \((X,2X]\) is \(\lfloor(2X-r)/60\rfloor-\lfloor(X-r)/60\rfloor\).

For each \(r\), let \(z_r\) be a subsequential limit of its normalized second moment. Put \(m_r=\mu f_r\). Cauchy–Schwarz gives
\[
 z_r\ge60m_r^2,\qquad
 \liminf\text{ support fraction}\ \ge\ 
 \min \sum_r m_r^2/z_r
\]
where the minimum obeys the certified total and parity budgets. Equivalently one can apply finite Cauchy–Schwarz in every class and pass to a subsequential limit. All \(m_r>0\) and all second moments are bounded.

Use \(U=0.184361195934\), odd cap \(U_o=0.092299749332\), and even cap \(0.092701431602\). At the minimizer the odd energy is \(U_o\) and the even energy is \(U_e=U-U_o=0.092061446602\), which obeys its own upper and lower brackets. For each parity \(p\) put the high first-profile classes at \(z_r=60m_r^2\), and allocate the remaining budget to the other classes as \(z_r=\lambda_p m_r\). The verifier checks the following exact data.

| Parity | Classes at their Jensen floor | Remaining first-profile mass \(b_p\) | Mandatory energy coefficient \(K_p\) |
| --- | ---: | ---: | ---: |
| Even | 8 | \(47/150\) | \(98/375\) |
| Odd | 18 | \(2/15\) | \(847/1800\) |

The even high classes have \(f_r\ge7/300\); the odd ones have \(f_r\ge4/225\). The slopes are \(\lambda_p=(U_p-\mu^2K_p)/(\mu b_p)\). In each group \(\lambda_p\) lies between the largest \(60m_r\) off the high set and the smallest \(60m_r\) on it. In addition \(\lambda_o<\lambda_e\). To see why this proves the joint minimum, use the supporting tangents of the convex functions \(m_r^2/z_r\). In group \(p\) the slope at a free class is \(-1/\lambda_p^2\), and the slope on a floor class is at least that value, with only nonnegative displacement allowed there. Thus the total objective's increase is at least
\[
 -(\Delta_e+\Delta_o)/\lambda_e^2
 -(\lambda_o^{-2}-\lambda_e^{-2})\Delta_o\ge0,
\]
since the total and odd budgets are saturated and any feasible displacement has \(\Delta_e+\Delta_o\le0,\ \Delta_o\le0\). The candidate also satisfies the even budget. Hence the bound from these budgets and capacities is
\[
 \frac{13}{30}
 +\frac{\mu^2(47/150)^2}{U_e-(98/375)\mu^2}
 +\frac{\mu^2(2/15)^2}{U_o-(847/1800)\mu^2}
 >0.86476316.
\]
The script checks the active-set inequalities, slope ordering, and strict improvement over the old certificate via rational lower and upper values for \(\mu^2\), obtained from 12 and 13 alternating terms of \(\arctan(1/2)+\arctan(1/3)=\pi/4\). This is a proof of a lower support limit. It uses exact original labels and second-moment budgets for the two parities, while the individual mod-\(60\) second moments are allowed to vary within those constraints.

## Replay

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. The single script performs the rational order and residue calculations and a fractional physical-window control. It checks the two zero-norm atoms at shift \(28\) and the exact parity reduction on \((107/4,107/2]\).
