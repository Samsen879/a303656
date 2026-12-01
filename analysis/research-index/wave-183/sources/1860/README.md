# Transfer true native κ mixed moments beyond the square-root conductor range

Uses polylogarithmic true κ progressions and a thin-band conductor-energy estimate to transfer the native mixed moment uniformly through D≤√T(log X)^(3/4−ε) on actual short cells. Quantifies the signed residual decomposition but not its centered sign or the global zero-rate. Root fixtures replayed; independent proof audit queued.

The native mixed moment transfers uniformly to squarefree inert conductors up to \(D=\sqrt T(\log X)^{3/4-\varepsilon}\), where \(T\) is the actual number of targets in the fixed physical cell. The extension past \(\sqrt T\) comes from a thin-band bound on the proxy’s conductor energy. It requires a true \(\kappa\) progression estimate only for polylogarithmic moduli.

This gives a quantitative signed decomposition of the actual covariance. The centered covariance that remains after the subtraction is still open.

### Statement

Keep the [native \(3^c+5^d\) rectangles](https://github.com/Samsen879/a303656/pull/1819), with label multiplicity and original denominators \(N_i\). Put \(L=\log X\). Let \(C\) be a fixed cell modulo \(M=216Q\) in either \(71\) or \(179\bmod216\), with \(Q\) supported on inert primes. Use the literal window \(I=(x,x+Y]\subset[X/2,X]\), \(Y\ge X/L^A\), and inner products normalized by \(T=|C\cap I|\). A label is open when the target phase minus that label is a unit modulo \(M\). Closed labels contribute zero to the actual \(\kappa\) count.

For permitted squarefree inert \(d\) coprime to \(M\), define
\[
 Z_{d,s}(n)=\prod_{p\mid d}\frac{1-p\mathbf1_{n\equiv s\bmod p}}{p-1},
 \qquad
 F_{i,D}(n)=\frac{b_M}{N_i}
       \sum_{s\ {\rm open}}\sum_{d\le D}Z_{d,s}(n),
 \qquad
 U_i(n)=\frac{\sqrt L}{N_i}\sum_s\kappa(n-s).
\]
Here \(\kappa\) is the Boolean indicator of integers all of whose prime factors are \(1\bmod4\), and \(b_M\) is its normalized first moment on the open progression. Let \(\mathcal G_{ij}\) be the limiting native local Gram, with complete **shared** exponent periods used in each conductor.

For any fixed \(0<\varepsilon<3/4\), uniformly in the actual window and
\[
             L^2\le D\le\sqrt T\,L^{3/4-\varepsilon},
\]
one has, for some \(c>0\) and \(E_X=\exp(-c\sqrt{\log L})\),
\[
\begin{aligned}
 \langle U_i,F_{j,D}\rangle_I&=\mathcal G_{ij}+O(E_X),\\
 \langle F_{i,D},F_{j,D}\rangle_I&=\mathcal G_{ij}+O(E_X),\\
 \langle U_i-F_{i,D},U_j-F_{j,D}\rangle_I
     &=\langle U_i,U_j\rangle_I-\mathcal G_{ij}+O(E_X).
\end{aligned}
\]
Constants may depend on the fixed cell, window exponent, rectangle parameters and \(\varepsilon\). The polylogarithmic progression input makes the threshold ineffective.

### True mixed moment on the small panel

Set \(D_0=\lfloor L^2\rfloor\). For \(q=Md\) with \(d\le D_0\), every genuine \(\kappa\) hit is a unit modulo \(q\) and is \(1\bmod4\). The principal character and the lift of \(\chi_4\) act identically on this support. Their contribution is the **same actual unconditioned \(\kappa\) count** for each eligible unit class, divided by \(\phi(q)/2\). This keeps all principal lower-order terms common across the moduli.

For every other character \(\chi\bmod q\), the series of \(\kappa\chi\) is
\[
 \big[L(z,\chi)L(z,\chi\chi_4)\big]^{1/2}
 \prod_{p\equiv3(4)}(1-\chi(p)^2p^{-2z})^{1/2}.
\]
Both \(L\)-functions are nonprincipal. The classical zero-free region and Siegel’s bound give a zero-free rectangle of width \(c/\sqrt L\) and height \(H=\exp(c'\sqrt L)\), uniformly for \(q\le ML^2\). For an exceptional real zero, use Siegel with an exponent strictly smaller than \(1/4\). In the rectangle, the bound \(|L(z,\chi)|\ll\log(qH)\) follows by summing up to \(qH\) and using periodic cancellation beyond it. Thus one can shift truncated Perron to \(1-c/\sqrt L\) with no singularity. At a real endpoint \(u\asymp X\), replace \(u\) by \(\lfloor u\rfloor+1/2\) in Perron. The cutoff count is unchanged, and the truncation error with coefficients bounded by one is \(O(XL/H)\). This gives \(O_N(XL^{-N})\) for every fixed \(N\), at **both** shifted endpoints \(x-s,x+Y-s\).

On the unit classes for \(n-s\bmod d\), the exact mean of \(Z_{d,t}(n)\) is
\[
 K_d(t-s)=\prod_{p\mid d}
       \frac{p\mathbf1_{p\mid t-s}-1}{(p-1)^2}.
 \tag{1}
\]
Indeed, at a prime dividing \(t-s\) the prohibited residue is already outside the unit classes. Otherwise one of the \(p-1\) unit classes hits it. This is also the complete-period inner product of \(Z_{d,s}\) and \(Z_{d,t}\).

Fixed-modulus Selberg–Delange, taking enough terms before subtracting endpoints, gives the actual open first moment \(b_M+O(1/L)\) after normalization by \(\sqrt L/T\). Since \(|Z_{d,t}|\le1\), summing progression errors over at most \(\sum_{d\le D_0}d=O(L^4)\) residues is harmless for the stated windows. Consequently the actual mixed head equals the finite-label average of \(b_M^2\sum_{d\le D_0}K_d(t-s)\), up to \(O(L^{-1}\sqrt{\log L})\). [De la Bretèche and Tenenbaum, *Remarks on the Selberg–Delange method*](https://arxiv.org/abs/2010.12929)

### Conductor tails and the square-root extension

Here are the bounds needed to make the extension independent of a common CRT period.

Let \(\rho_X(e)\) be the actual label-pair proportion with both labels open and \(e\mid(t-s)\), and let \(\rho(e)\) use complete exponent periods. Put \(r_e=\max(\operatorname{ord}_e(3^8),\operatorname{ord}_e(5^{216}))\). Freeing one index with that period gives \(\rho(e)\le1/r_e\) and \(\rho_X(e)\le1/r_e+O(1/L)\). When the periods are short compared with the exponent intervals, the four finite residue histograms have relative error \(O_M(r_e/L)\). Multiplying by the collision proportion absorbs \(r_e\). For longer periods the two direct collision bounds suffice. Thus, including the numerical diagonals,
\[
 |\rho_X(e)-\rho(e)|\ll_M L^{-1}
 \tag{2}
\]
uniformly in \(e\).

The limiting Euler expansion of (1) has an absolutely summable tail in conductor,
\[
 \sum_{d>Z} \left|\operatorname{Avg}_{\rm shared} K_d(t-s)\right|
       \ll \exp(-c\sqrt{\log Z}).
 \tag{3}
\]
To see this, expand each \(K_d\) over \(e\mid d\). The absolute weights on \(e\) and \(d/e\) are respectively \(\prod_{p\mid e}p/(p-1)^2\) and \(\prod_{p\mid d/e}(p-1)^{-2}\). The latter has a finite half-power moment. In an order shell \(V\le\operatorname{ord}_e(3^8)<2V\), the former is supported on primes dividing \(\prod_{j<2V}(3^{8j}-1)\), whose logarithm is \(O(V^2)\). Its total Euler weight is \(O(\sqrt{\log(4V)})\) even with tilt \(e^{1/\log(4V)}\), where the base of this power is the integer conductor \(e\). Split the prime product at \((4V)^4\), using inert-prime Mertens below and the logarithmic product bound above. The complete collision probability contributes \(1/V\). For \(e>\sqrt Z\), apply the tilt on shells with \(\log(4V)\le\sqrt{\log Z}\), and use \(1/V\) on the rest. This proves (3).

For any conductor band \(\mathcal B\), (2) bounds the finite-label error in its diagonal energy by
\[
  \frac{O_M(1)}{L}\sum_{d\in\mathcal B}w_*(d),
  \qquad
  w_*(d)=\prod_{p\mid d}\frac{p+1}{(p-1)^2}.
\]
This is the sum of the absolute expansion coefficients of (1). Fixed Selberg–Delange for the multiplicative function \(d\,w_*(d)\) gives
\(\sum_{d\le U}w_*(d)=c_M\sqrt{\log U}+O_M((\log U)^{-1/2})\). Its Dirichlet series has the factor \((\zeta/L(\,\cdot\,,\chi_4))^{1/2}\) times an absolutely convergent Euler product near \(1\). The thin band \(\sqrt T<d\le D\) therefore costs only \(O_M(\log L/L^{3/2})\) in finite-label diagonal energy. Using the cumulative weight at \(D\) would instead cost \(O_M(L^{-1/2})\).

On the actual progression \(n=r+Mj\), all Fourier terms of \(Z_{d,s}\) have exact reduced denominator \(d\), since \((M,d)=1\). The large sieve for separated frequencies bounds the physical squared norm by \(O(1+D^2/T)\) times diagonal energy. For \(D_0<d\le\sqrt T\), this factor is bounded and (3) controls the tail. For \(\sqrt T<d\le D\), it is \(O(L^{3/2-2\varepsilon})\), giving squared norm \(O(L^{-2\varepsilon}\log L)\) from the thin-band estimate. Thus \(\|F_{j,D}-F_{j,D_0}\|_{2,I}\ll E_X\). On the head, distinct frequencies are separated by \(D_0^{-2}\), and the literal finite geometric sums give a Gram error \(O(D_0^2\log(2D_0)/T)\) times the diagonal norm budget. [Montgomery and Vaughan, *The large sieve*](https://doi.org/10.1112/S0025579300004708)

The true normalized counts \(U_i\) have bounded physical \(L^2\) norm. For distinct numerical labels the ordinary pair upper sieve gives \(O(\mathcal C_{h,M}/L)\), whose native pair average is bounded by the same order-shell argument. In applying it to finite pairs, primes above \(L^3\) contribute \(O(L^{-2})\) to \(\sum_{p\mid h}1/p\) for \(0<|h|\le X\); the remaining absolute Euler coefficient sum is \(O(\sqrt{\log L})\), so (2) applies. Equal labels have only diagonal multiplicity in each rectangle and contribute \(O(\sqrt L/N_i)\). Cauchy–Schwarz now transfers the actual mixed head, and polarization gives the signed residual identity.

### Exact endpoint control

This replay checks the local unit mean, the split between same and different conductors, and the actual two-endpoint Gram. Its finite arithmetic check uses native labels and does not estimate the true \(\kappa\) covariance.

Run `python3 -I -B check.py` in this directory.

Executed output:

```text
71 8192 207917/145800
179 8192 7657/32400
```

The proved comparison concerns the **aggregate proxy tested against the true count**. It leaves individual progression errors at the largest conductors and the sign of the true residual uncontrolled. No exception bound changes.
