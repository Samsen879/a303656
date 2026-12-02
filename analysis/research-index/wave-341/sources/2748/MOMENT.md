# The ordinary second moment of A303656

Let \(r(k)=\#\{(x,y)\in\mathbb Z^2:0\le x\le y,\ x^2+y^2=k\}\), with \(r(0)=1\) and \(r(k)=0\) for \(k<0\). Use the original shift labels \(\lambda=(c,d)\), \(c,d\ge0\), with \(s_\lambda=3^c+5^d\). Put
\[
a(n)=\sum_\lambda r(n-s_\lambda),\qquad
\mathcal L_X=\{\lambda:s_\lambda\le X\},\qquad N_X=|\mathcal L_X|.
\]
In particular the two labels \((1,2),(3,0)\) at shift \(28\) remain distinct. [Public A303656 definition](https://github.com/oeis/oeisdata/blob/main/seq/A303/A303656.seq#L5)

For each \(q\ge1\), let \(\nu_q\) be the exact distribution of \(3^c+5^d\bmod q\) on the Cartesian product of the two eventual exponent cycles. Set \(\kappa_q=\sum_r\nu_q(r)^2\). Write \(q=2^j d\) with \(d\) odd. The result is
\[
 \sum_{n\le X} a(n)^2\sim \mathfrak C\, X N_X^2
 \sim \frac{\mathfrak C}{(\log3\log5)^2} X(\log X)^4,\qquad
 \mathfrak C=\frac18\sum_{q\ge1} b_q\kappa_q,
 \quad b_{2^jd}=\frac1d
 \begin{cases}
  1&j=0,\\
  -1/2&j=1,\\
  3/2^j&j\ge2.
 \end{cases}
\]
The series converges absolutely and \(\mathfrak C>0\). This proof uses Chamizo's unconditional uniform shifted-correlation theorem as its analytic input. The accompanying elementary determinant proof gives an independent check for gaps \(2\bmod4\).

## Transfer of the signed theorem

Let \(R(k)=\#\{U\in\mathbb Z^2:\|U\|^2=k\}\), including \(R(0)=1\). For \(s<t\le X\), \(h=t-s\), and \(x=X-t\), the signed count equals \(\sum_{0\le k\le x}R(k)R(k+h)\). Chamizo's equation (1.2) gives the signed main coefficient for \(h=2^j d\) as \(8|2^{j+1}-3|2^{-j}\sigma_{-1}(d)\), where \(\sigma_{-1}(d)=\sum_{v\mid d}v^{-1}\). Theorem 1.1 with \(\theta\le7/64\) bounds the error uniformly for \(1\le h,x\le X\) by \(O_\epsilon(X^{71/96+\epsilon})\). Its four ranges yield exponents at most \(2/3,\ 64/89,\ 71/96,\ 71/96\), respectively. In the second range use \(h^{89/64}\le x\), so \(h^{39/128}x^{1/2}\le x^{64/89}\). The fourth range \(x<h\) uses \(h^{13/32}x^{1/3}\). The \(k=0\) term is \(R(h)=O_\epsilon(X^\epsilon)\), so the same error bound applies when \(0\le x<1\). For a real \(x\ge1\), one may apply the theorem to \(\lfloor x\rfloor\); replacing that integer by \(x\) in the main term adds only \(O_\epsilon(X^\epsilon)\). [Chamizo, equation (1.2), Theorem 1.1 and Lemma 2.3](https://doi.org/10.1007/s00009-021-01959-3)

The elementary representation bound \(R(k)=O_\epsilon((1+k)^\epsilon)\) follows from unique factorization in the Euclidean ring \(\mathbb Z[i]\). For \(k>0\) each representing Gaussian integer divides \(k\). A rational prime has at most two Gaussian prime factors counted with multiplicity because the norm of the rational prime is \(p^2\). Thus the number of possible divisors up to units is at most \(\prod_{p^e\parallel k}(2e+1)^2\ll_\epsilon k^\epsilon\), by absorbing finitely many small primes into the constant.

A canonical square pair away from the axes and diagonals has eight signed, ordered images. In the signed correlation there are \(O(\sqrt X)\) choices for one boundary vector and \(O_\epsilon(X^\epsilon)\) choices for the other vector of prescribed squared length. This also accounts for the zero vector. Dividing the main term by \(64\) therefore gives, uniformly in the original shifts \(s\ne t\),
\[
 C_{s,t}(X)
 =\sum_{n\le X}r(n-s)r(n-t)
 =(X-\max(s,t))F(|s-t|)+O_\epsilon(X^{71/96+\epsilon}),
\]
where
\[
 F(2^j d)=\frac18\,|2^{j+1}-3|\,2^{-j}\sigma_{-1}(d)
 =\frac18\sum_{q\mid 2^jd} b_q.
\]
To see the divisor identity, the successive partial sums of the \(2\)-power coefficients are \(1,1/2\), and \(2-3/2^j\) for \(j\ge2\). In particular \(1/16\le F(h)\le \sigma_{-1}(h)/4\) for every \(h>0\).

## The limiting labelled average

Let \(Q_q(X)\) count ordered pairs of labels in \(\mathcal L_X\) with congruent numerical shifts modulo \(q\). Let \(E(X)\) count ordered pairs with equal numerical shifts. Then
\[
 \frac1{N_X^2}\sum_{\substack{\lambda,\mu\in\mathcal L_X\\s_\lambda\ne s_\mu}}
 F(|s_\lambda-s_\mu|)
 =\frac18\sum_{q\le X} b_q\,\frac{Q_q(X)-E(X)}{N_X^2}.
\]
The label set differs from the full rectangle with upper coordinates \(C=\lfloor\log_3 X\rfloor,\ D=\lfloor\log_5 X\rfloor\) only on its top row or column. Every label with neither coordinate at its upper bound has shift at most \(X/3+X/5\). Hence \(N_X=(C+1)(D+1)+O(\log X)\). For fixed \(q\), completing the exponent periods in that rectangle gives \(Q_q(X)/N_X^2\to\kappa_q\). Preperiods and removed edges have vanishing relative size. Also \(E(X)\le (D+1)N_X\) because, at a prescribed shift and \(d\), there is at most one \(c\). Thus the normalized congruence count with equal shifts removed tends to \(\kappa_q\).

Write \(q=3^v u\), \(3\nmid u\), and \(\ell(u)=\operatorname{ord}_u(3)\) with \(\ell(1)=1\). Fix one entire label and the other \(d\). A congruence modulo \(q\) implies \(3^c\equiv r\bmod u\) for the remaining \(c\), whose allowed values form an initial interval. Solutions occupy at most one class modulo \(\ell(u)\). Summing gives
\[
 Q_q(X)/N_X^2\le\ell(u)^{-1}+(D+1)/N_X,\qquad \kappa_q\le\ell(u)^{-1}.
\]

Here is an elementary convergence proof for the envelope. The product over primes at most \(y\) satisfies
\[
 \prod_{p\le y}(1-p^{-1})^{-1}\ll 1+\log y.
\]
The central binomial coefficient and dyadic summation give Chebyshev's bound \(\sum_{p\le t}\log p\ll t\). By partial summation, \(\sum_{p\le y}\log p/(p-1)\ll1+\log y\). To estimate the product, compare it to the Euler product at \(1+\delta\), \(\delta=(1+\log y)^{-1}\). The log of their ratio is at most \(\sum_{p\le y}\delta\log p/(p-1)=O(1)\), and the product at \(1+\delta\) is at most \(\zeta(1+\delta)\le1+1/\delta\).

Put \(B_V=\prod_{i\le V}(3^i-1)\). The contribution of primes larger than \(y=(V+1)^2\) to the log of the product over primes dividing \(B_V\) is at most \(2\log B_V/(y\log y)=O(1)\), since each such prime costs at least \(\log y\) in the factorization and \(\log B_V=O(V^2)\). It follows that \(\sigma_{-1}(B_V)\ll1+\log V\). For \(2^j<\ell(u)\le 2^{j+1}\) the integer \(u\) divides \(B_{2^{j+1}}\); the contribution to \(\sum_{3\nmid u}1/(u\ell(u))\) is \(O((j+1)2^{-j})\). The order \(1\) terms are finite. Summing the powers of 3 gives \(\sum_q 1/(q\ell(u))<\infty\). Since \(|b_q|\le3/q\), this proves absolute convergence of the proposed series.

For a finite truncation threshold \(T\) and fixed \(0<\delta<1\), bound the discarded terms \(T<q\le X^\delta\) in absolute value by the order-envelope tail over \(q>T\) times \(3\), plus \(O(\delta)+o(1)\) from the harmonic sum times \((D+1)/N_X\). For \(q>X^\delta\), expand back into pairs with nonzero difference \(h\le X\). Each pair contributes in absolute value at most \(3\tau(h)X^{-\delta}\ll_\delta X^{-\delta/2}\). The elementary divisor bound follows from \(e+1\le p^{\eta e}\) for large primes and absorbing the finite maxima for small primes. Take \(X\to\infty\) first, then \(\delta\downarrow0\) and \(T\to\infty\); this proves convergence of the labelled average to \(\mathfrak C\).

All original shifts are even, so \(\kappa_{2d}=\kappa_d\) for odd \(d\). The two initial \(2\)-adic terms can therefore be paired to give a positive form
\[
 \mathfrak C=\frac1{16}\sum_{\substack{d\ge1\\d\ {\rm odd}}}\frac{\kappa_d}{d}
       +\frac38\sum_{\substack{j\ge2\\d\ {\rm odd}}}\frac{\kappa_{2^jd}}{2^jd}.
\]
In particular \(\kappa_1=1\) gives \(\mathfrak C\ge1/16\). Each \(\kappa_q\) is a joint residue collision probability. The script checks \(\kappa_{21}=2/27\) and \(\kappa_3\kappa_7=31/432\).

## Completing the moment

The uniform correlation errors sum to \(O_\epsilon(N_X^2 X^{71/96+\epsilon})\). In the main term one can replace \(X-\max(s_\lambda,s_\mu)\) by \(X\) at cost \(O(X(\log X)^3(1+\log\log X))\). Indeed the shift sum is \(O(X\log X)\) by geometric summation in the exponent rectangle, \(\max(s,t)\le s+t\), and \(\sup_{h\le X}\sigma_{-1}(h)\ll1+\log\log X\) for \(X\ge3\). For the last bound use the prime product estimate above with \(y=\max(2,\log X)\). Primes larger than \(y\) dividing \(h\) contribute at most \(2\log X/(y\log y)=O(1)\) to the log of the product.

For equal numerical shifts, \(E(X)=O((\log X)^2(1+\log\log X))\). To prove this, take distinct labels with \(c<c'\), \(d>d'\). Their equality shows \(c=v_3(5^{d-d'}-1)\). This equals zero for odd \(d-d'\) and \(1+v_3((d-d')/2)\) otherwise, by expanding powers of \(25\) at \(1\bmod3\). Hence \(c=O(1+\log\log X)\), and \(c,d,d'\) determine \(c'\) if it exists. Include both orders and the \(N_X\) identical label pairs.

The equal-shift norm count is \(O(X\log(2X))\). To see this, for \(U,V\) in the disk of radius \(\sqrt X\) with equal squared lengths, the \(U=V\) pairs cost \(O(X)\). Otherwise write \(D=U-V=g w\) with \(w\) a primitive nonzero integer vector. There are at most \(2\sqrt X/\|w\|\) choices for \(g\), and the sum \(S=U+V\) lies on the line \(w\cdot S=0\) with consecutive integral solutions separated by \(\|w\|\). In the disk of radius \(2\sqrt X\) this gives at most \(1+4\sqrt X/\|w\|\) choices. Summing over maximum-coordinate shells with \(8j\) lattice points gives \(O(X\log(2X))\). Thus the equal-shift terms together are \(O(X(\log X)^3(1+\log\log X))=o(XN_X^2)\).

Combining the distinct-shift limiting average, the uniform analytic error and the equal-shift bound proves the theorem. One consequence by Cauchy–Schwarz is a lower support proportion of at least \(\pi^2/(64\mathfrak C)\). Here the first moment is \(\sum_{n\le X}a(n)\sim(\pi/8) XN_X\), since the canonical disk count up to squared length \(Y\) is \((\pi/8)Y+O(\sqrt{Y+1})\) and the shift sum is \(O(X\log X)\). Existence of a support density and pointwise positivity remain separate questions.

## Replay

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. The script checks finite exact identities. The uniform analytic estimate is invoked from the cited paper.
