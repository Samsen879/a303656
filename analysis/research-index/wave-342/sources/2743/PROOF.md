# A303656 ordinary witness support has lower density greater than 1.3429%

Let \(a(n)\) count the original ordinary witnesses
\[
 n=x^2+y^2+3^c+5^d,\qquad
 0\le x\le y,\qquad c,d\ge0 .
\]
All four coordinates are integers. In particular \((c,d)=(1,2)\) and \((3,0)\) are two labels for the numerical shift 28. This is the ordinary witness convention counted by the public A303656 definition. [OEIS definition](https://github.com/oeis/oeisdata/blob/main/seq/A303/A303656.seq#L5)

The result is
\[
 \liminf_{X\to\infty}\frac{\#\{n\le X:a(n)>0\}}{X}
   > \frac{13429}{10^6}.
\]
The calculation gives a lower limit for the support of ordinary witnesses. The correlation estimate used below is one-sided.

## 1. Local collision series for distinct numerical shifts

Take \(X\ge2\) integral. Let \(\mathcal L_X\) contain all original labels \((c,d)\) with \(s_{c,d}=3^c+5^d\le X\), and \(N_X=|\mathcal L_X|\). In the full exponent rectangle with upper coordinates \(C=\lfloor\log_3 X\rfloor\) and \(D=\lfloor\log_5 X\rfloor\), every label away from the top row and column has shift at most \(X/3+X/5<X\). Thus \(N_X=(C+1)(D+1)+O(\log X)\).

Write \(\sigma_{-j}(h)=\sum_{m\mid h} m^{-j}\) for \(h>0\). For \(j=1,2\) take ordered distinct-shift sums
\[
 D_j(X)=\sum_{\substack{\lambda,\mu\in\mathcal L_X\\s_\lambda\ne s_\mu}}
          \sigma_{-j}(|s_\lambda-s_\mu|).
\]
If \(Q_m(X)\) counts all congruent pairs of original labels modulo \(m\) and \(E(X)\) counts pairs with equal numerical shift, then exactly
\[
 D_j(X)=\sum_{m\le X}\frac{Q_m(X)-E(X)}{m^j}.
\]
Write \(\nu_m\) for the distribution of \(3^c+5^d\bmod m\) from the Cartesian product of the full eventual residue cycles of each power. All pairs in this product have equal weight. Put \(\kappa_m=\sum_r\nu_m(r)^2\). For fixed \(m\), each exponent completes asymptotically uniform cycles along its axis of the rectangle and initial preperiods have vanishing relative size. The deleted edges also have vanishing relative size. Hence \(Q_m(X)/N_X^2\to\kappa_m\). For each shift and each \(d\) there is at most one \(c\), so \(E(X)\le(D+1)N_X=o(N_X^2)\).

For \((q,3)=1\), use \(\ell(q)=\operatorname{ord}_q(3)\), with \(\ell(1)=1\). Write \(m=3^v q\) with \(3\nmid q\). Fix one entire label and the other label's \(d\). To obtain a congruence modulo \(m\), the second \(c\) must satisfy an equation \(3^c\equiv r\bmod q\), where its possible values form at most one class modulo \(\ell(q)\). The feasible \(c\)'s are an initial interval of integers. Summing their counts gives
\[
 \frac{Q_m(X)}{N_X^2}\le\frac1{\ell(q)}+\frac{D+1}{N_X},
 \qquad
 \kappa_m\le\frac1{\ell(q)}.
\]
Section 2 bounds the convergent series \(S=\sum_{3\nmid q}1/(q\ell(q))\), and \(\sum_m1/(m\ell(q))=(3/2)S\).

Here is the tail argument for taking the limit in \(D_1(X)\). For fixed \(T\) and \(0<\epsilon<1\), the normalized sum over \(T<m\le X^\epsilon\) is bounded by the convergent envelope tail over \(m>T\), plus \(O(\epsilon)+o(1)\) from the finite-rectangle error and the harmonic sum. For \(m>X^\epsilon\), each nonzero difference \(h\le X\) contributes at most \(\tau(h)X^{-\epsilon}\ll_\epsilon X^{-\epsilon/2}\). The standard elementary bound \(\tau(h)\ll_\eta h^\eta\) follows by using \(e+1\le2^e\le p^{\eta e}\) for \(p\ge2^{1/\eta}\) and absorbing the finite maxima of \((e+1)p^{-\eta e}\) for the remaining primes. Taking \(X\to\infty\), then \(\epsilon\downarrow0\) and \(T\to\infty\) proves the limit. For \(D_2\) the tail is directly dominated by \(\sum_{m>T}1/m^2\). Consequently
\[
 \frac{D_j(X)}{N_X^2}\longrightarrow K_j
     =\sum_{m\ge1}\frac{\kappa_m}{m^j}\qquad(j=1,2).
\]
Every \(\kappa_m\) is computed jointly modulo \(m\). For instance \(\kappa_{21}=2/27\), while \(\kappa_3\kappa_7=31/432\).

## 2. Certified upper bounds on the two series

Use \(U=16384\) and \(P=177147\). For \(n\le U\), let \(A_n\) be the part of \(3^n-1\) with primes at most \(P\), let \(R_n=(3^n-1)/A_n\), and set \(M_n=\sigma_{-1}(A_n)\). The total reciprocal mass \(J_n\) of integers with primes at most \(P\) and exact order \(n\) satisfies
\[
 M_n=\sum_{d\mid n}J_d .
\]
This follows because \(q\) divides \(3^n-1\) exactly when \(\ell(q)\mid n\). The finite sum \(S_{\mathrm{sm}}=\sum_{n\le U}J_n/n\) is exact.

To bound the remaining contribution of orders at most \(U\), let \(k_n\) be the greatest integer with \((P+1)^{k_n}\le R_n\). At most \(k_n\) distinct primes divide \(R_n\), and each contributes a factor at most \(1+1/P\) in \(\sigma_{-1}(R_n)\). The certificate checks \(k_n<P\), so the binomial series bound \((1+1/P)^{k_n}\le1/(1-k_n/P)\) applies. For each exact order \(n\), the sum of reciprocal nonsmooth integers at that order is at most the reciprocal mass of all nonsmooth divisors of \(3^n-1\). Consequently their total contribution to \(S\) up to order \(U\) is at most
\[
 S_{\mathrm{res}}=\sum_{n\le U}\frac{M_n k_n}{n(P-k_n)}.
\]

For the high orders, put \(B_V=\prod_{i=1}^V(3^i-1)\). For integers \(V\ge4096\) we have
\[
 \sigma_{-1}(B_V)\le\frac{77}{24}\bigl(7+6\log(V+1)\bigr).
\]
To see this, first use \(\theta(x)=\sum_{p\le x}\log p\le4\log(2)x<3x\). The binomial coefficient \(\binom{2n}{n}\) is divisible by the product of primes in \((n,2n]\) and is at most \(2^{2n}\). Summing at powers of two and rounding \(x\) up to the next power proves the displayed \(\theta\) bound. Partial summation gives \(\sum_{p\le y}(\log p)/p\le3(1+\log y)\). For \(y=(V+1)^2\) and \(\delta=(6+3\log y)^{-1}\), this implies
\[
 \sum_{p\le y}\frac{\log p}{p-1}
 \le 3(1+\log y)+2\sum_{n\ge2}\frac{\log n}{n^2}
 \le 6+3\log y .
\]
The last series is less than \(5/4\) by its first term and the integral from \(2\) to infinity. The ratio of the Euler products over \(p\le y\) at \(1\) and \(1+\delta\) is at most \(e\). Indeed each log ratio is at most \((1-p^{-\delta})/(p-1)\le\delta\log p/(p-1)\). The product at \(1+\delta\) is at most \(\zeta(1+\delta)\le1+1/\delta=7+3\log y\) by the integral comparison. The log contribution of primes \(p>y\) dividing \(B_V\) is at most \(2\log B_V/(y\log y)\). This is at most \(1/\log(V+1)\) since \(\log B_V\le V(V+1)\). Use \(\log(V+1)>7\), \(e<11/4\), and \(e^u\le(1-u)^{-1}\) for \(0\le u<1\) to get the factor \((11/4)(7/6)=77/24\).

For \(2^jU<\ell(q)\le2^{j+1}U\), the integer \(q\) divides \(B_{2^{j+1}U}\). Thus that range contributes at most \(\sigma_{-1}(B_{2^{j+1}U})/(2^jU)\). Writing \(U=2^r\), using \(\log 2<7/10\), and summing the geometric and linear geometric series gives
\[
 S_{\mathrm{high}}=
 \frac{77}{24U}\left(14+\frac{21}{5}(2r+6)\right)
\]
as an upper bound for all orders exceeding \(U\). This simultaneously proves convergence of \(S\) and gives the explicit bound \(S\le S_{\mathrm{sm}}+S_{\mathrm{res}}+S_{\mathrm{high}}\).

For \(M=4096\), evaluate \(K_{j,M}=\sum_{m\le M}\kappa_m/m^j\) and \(H_M=\sum_{m\le M}1/(m\ell(m/3^{v_3(m)}))\) exactly. Then
\[
 T=\frac32(S_{\mathrm{sm}}+S_{\mathrm{res}}+S_{\mathrm{high}})-H_M,\qquad
 K_1\le K_{1,M}+T,\qquad K_2\le K_{2,M}+T/(M+1).
\]
These are checked using exact rational arithmetic. The full \(K_1\) tail after \(M\) is below \(0.088146\) and the resulting upper bound for \(2K_1+K_2\) is below \(6.0126\).

The program obtains all prime powers in \(A_n\) by sieving primes at most \(P\). For odd \(p\ne3\), find \(\ell(p)\) by removing factors of \(p-1\) using modular powering. For \(\ell(p)\mid n\), the exponent of \(p\) is \(v_p(3^{\ell(p)}-1)+v_p(n/\ell(p))\). This identity follows by binomial expansion of a number congruent to 1 modulo \(p\), since raising to a power coprime to \(p\) preserves the valuation of its difference from 1 and raising to \(p\) adds one. The prime 2 has valuation \(1\) for odd \(n\), and \(2+v_2(n)\) for even \(n\). For even \(n\) use \(9^{n/2}-1\), where raising to an odd power preserves the initial valuation 3 and each doubling adds one because \(9^a+1\equiv2\bmod8\). The geometric reciprocal factors multiply to \(M_n\). No factorization of \(R_n\) is needed. For the local convolution, the integer product of two indicators encoded in base \(2^{16}\) computes their ordinary convolution without carries. Folding indices modulo \(m\) counts the full joint cycle. Small cases are independently checked with direct enumeration.

## 3. A uniform upper bound for nonzero-shift correlations

Let \(r(b)\) count the canonical pairs \(0\le x\le y\) with \(x^2+y^2=b\), setting \(r(b)=0\) for \(b<0\). For \(s\ne t\) in \([0,X]\), the pair of canonical vectors \(U_0,V_0\) contributing to
\[
 C_{s,t}(X)=\sum_{n\le X}r(n-s)r(n-t)
\]
has \(\|U_0\|,\|V_0\|\le\sqrt X\) and difference of squared lengths \(h=t-s\). The wedge of canonical vectors in a disk of radius \(R\) has diameter at most \(R\). For lengths \(u\ge v\) and angle at most \(\pi/4\), the squared distance is at most \(u^2+v^2-uv\le u^2\). Hence \(D=U_0-V_0=g\mathbf v\) for \(g\ge1\), primitive signed \(\mathbf v\in\mathbb Z^2\), and \(\|\mathbf v\|\le\sqrt X/g\). With \(S_0=U_0+V_0\) we have \(\mathbf v\cdot S_0=h/g\), so \(g\mid |h|\). Furthermore \(S_0\equiv D\bmod2\), and \(S_0\) is in the same wedge within the disk of radius \(2\sqrt X\). Integral solutions of the line equation differ by multiples of \((-v_2,v_1)\). The parity restriction doubles its step because \(\mathbf v\) is primitive. The diameter bound then allows at most \(1+\sqrt X/\|\mathbf v\|\) values of \(S_0\) for the chosen difference. The pair \((D,S_0)\) recovers the original vectors.

For \(R\ge1\), elementary disk lattice counting and Möbius inversion give
\[
 \sum_{0<\|\mathbf v\|\le R}^{\mathrm{primitive}}1
   =\frac{\pi R^2}{\zeta(2)}+O(R(1+\log R)).
\]
Unit squares around the lattice points yield the disk-count error \(O(R+1)\). For nonzero lattice vectors, Möbius inversion sums this error over scaled disks of radii \(R/d\), \(d\le R\); the omitted tail of \(\sum_d\mu(d)/d^2\) costs \(O(R)\) in the main term. The absolutely convergent Euler product identifies the sum with \(1/\zeta(2)\). Partial summation gives the reciprocal-length count
\[
 \sum_{0<\|\mathbf v\|\le R}^{\mathrm{primitive}}\|\mathbf v\|^{-1}
   =\frac{2\pi R}{\zeta(2)}+O((1+\log R)^2).
\]
Apply both bounds with \(R=\sqrt X/g\) and retain the separate \(1/g^2\) and \(2/g\) contributions. Divisors \(g>\sqrt X\) have no admissible direction. Extending the positive leading sum to all \(g\mid |h|\) and using \(\tau(|h|)\ll X^{1/4}\) gives the uniform inequality
\[
 C_{s,t}(X)\le
 \frac{\pi}{\zeta(2)}X\bigl(2\sigma_{-1}(|t-s|)+\sigma_{-2}(|t-s|)\bigr)
 +O\bigl(X^{3/4}\log^2(2X)\bigr).
\]

## 4. Equal numerical shifts and the lower limit

For equal shifts, \(\sum_{b\le X}r(b)^2=O(X\log(2X))\) follows from the same wedge and parity argument with \(h=0\). Identical vectors account for \(O(X)\). For each primitive nonzero direction, there are at most \(\sqrt X/\|\mathbf v\|\) scales \(g\), and at most \(1+\sqrt X/\|\mathbf v\|\) sums per scale. Summing the product using shells of maximum coordinate \(j\), with \(8j\) lattice points at each \(j\le\sqrt X\), gives the stated bound.

For distinct labels with equal shifts, interchange the labels if needed to write \(c<c'\) and \(d>d'\). From
\[
 3^c(3^{c'-c}-1)=5^{d'}(5^{d-d'}-1)
\]
we get \(c=v_3(5^{d-d'}-1)\). This is zero when the gap \(d-d'\) is odd, and is \(1+v_3((d-d')/2)\) when even, by the odd-prime binomial identity applied to 25. Hence \(c=O(1+\log\log(2X))\), and \(c,d,d'\) determine \(c'\) if it exists. With identical labels included this gives \(E(X)=O((\log X)^2(1+\log\log(2X)))\). Their total equal-shift contribution is \(o(XN_X^2)\). The uniform nonzero-shift bound and Section 1 now yield
\[
 \limsup_{X\to\infty}\frac{\sum_{n\le X}a(n)^2}{XN_X^2}
 \le \frac{\pi}{\zeta(2)}(2K_1+K_2).
\]

The count of canonical pairs of squared length at most \(Y\) is \((\pi/8)Y+O(\sqrt{Y+1})\). This follows from the disk lattice estimate and sign and swap symmetries, allowing \(O(\sqrt{Y+1})\) boundary points on the axes and diagonals. The sum of the shifts in \(\mathcal L_X\) is \(O(X\log X)\) by the geometric sums on the two exponent axes. Therefore \(\sum_{n\le X}a(n)/(XN_X)\to\pi/8\). Cauchy–Schwarz gives the lower limit
\[
 \liminf_{X\to\infty}\frac{\#\{n\le X:a(n)>0\}}{X}
 \ge \frac{\pi\zeta(2)}{64(2K_1+K_2)} .
\]
The verifier substitutes the exact upper certificate from Section 2 and uses rational lower bounds on the numerator. For \(\pi/4\) it uses \(\arctan(1/2)+\arctan(1/3)\) with the first 12 alternating terms of each expansion. For \(\zeta(2)\) it uses \(\sum_{j=1}^{128} j^{-2}+1/129\) by integral comparison. This proves the integer threshold in the opening result. The argument leaves an asymptotic main term for \(\sum a(n)^2\) and existence of a density open.

## Replay

Run the standard-library verifier with Python 3.8 or later. The replay checks small joint distributions, a failure of CRT multiplicativity for the local mass, small exact order masses by direct divisor enumeration, repeated original shift labels, and the parity line count.

```sh
python3 -B verify.py | diff -u ROOT_REPLAY.txt -
sha256sum -c SHA256SUMS
```
