# Candidate strict native pair-moment decrement below π/2

A half-dimensional lower sieve on actual primes and a switched two-linear-form upper sieve exhibit a positive natural-scale mass of single-mark false positives, in fixed open native cells. Exact fixtures replayed; independent analytic proof review pending. A decrement is not numerically certified; no signed residual or zero-rate conclusion.

**The original \(\pi/2\) upper bound admits an unconditional strict decrement on the native short-window pair average.** The subtraction comes from actual single-marked false positives: one remainder is \(mpP\), with \(m\) split-only and \(p,P\) inert primes, while the other remainder passes the true \(\kappa\) test. The proof holds in both original \(71/179\bmod216\) slices and in fixed open CRT cells. It gives a positive decrement, without a certified decimal value or a new zero-rate bound.

## Statement

Use the original two exponent rectangles of [#1819](https://github.com/Samsen879/a303656/pull/1819). Let \(L=\log X\), \(I=(x,x+Y]\subset[X/2,X]\), and \(Y\ge X/L^A\). Fix a cell \(C\) given by \(n\equiv r\bmod216\) and \(n\equiv a\bmod Q\), with \(r=71,179\) and \(Q\) fixed and supported on inert primes at least \(7\). Write \(M=216Q\), \(T=|I\cap C|\), \(h=t-s\), and retain label pairs open at \(Q\).

For every fixed \(C_0\), there are fixed \(0<\beta_-<\beta_+<1/2\) and \(c_*>0\) such that, uniformly over the actual windows and open pairs with \(\sum_{\ell\mid h}1/\ell\le C_0\), at least \(c_*T/L\) targets satisfy
\[
n-s=mpP,\qquad
m\text{ odd and split-only},\qquad
p,P\equiv3\bmod4\text{ prime},\qquad
X^{\beta_-}\le p\le X^{\beta_+},\qquad
P>D,\qquad \kappa(n-t)=1,
\]
where \(D=\lfloor\sqrt T/(\log T)^5\rfloor\) is the original Selberg support. Each such target has exactly one sieve mark, \(p\).

Consequently, for the full original cross-rectangle average in a fixed cell with positive open proportions in both families,
\[
\limsup_{X\to\infty}\mathbb E_C[U_1U_2]
\ \le\ \frac{\pi}{2}\mathcal G_{12}(C)-\Delta_C,
\qquad \Delta_C>0 .
\tag{1}
\]
Here \(U_i\) and \(\mathcal G_{12}\) have the previous \(\sqrt L/|\mathcal L_i|\) and actual-cell normalization. This also bounds the corresponding true low-\(K\) pair moment, since it is a subcount.

## Proof

**First count the large prime while sieving the other remainder.** Choose a fixed \(\varepsilon>0\), sufficiently small, and set
\[
\mu=\beta_-=\varepsilon/32,\qquad
\beta_+=\varepsilon/16,\qquad
z=X^{(1-\varepsilon)/2}.
\]
Choose \(m\le X^\mu\) odd and split-only, coprime to \(h\), with \(\sum_{\ell\mid m}1/\ell\le10\). Choose an inert \(p\) in the displayed mark band with \((p,hM)=1\), and put \(k=mp\). Thus \(k\le X^{3\varepsilon/32}\).

Let \(a_C\) denote the residue defining \(C\bmod M\). The exact prime interval and progression are
\[
P\in\left(\frac{x-s}{k},\frac{x+Y-s}{k}\right],
\qquad P\equiv b=(a_C-s)\bar k\pmod M .
\]
This is a unit class and \(P\equiv3\bmod4\). On the other axis put \(v=kP-h=n-t\), and sieve its inert primes up to \(z\). For inert \(\ell\nmid khM\) the forbidden prime class has density \(1/(\ell-1)\). For \(\ell\mid kh\), the forbidden class is absent: either \(v\) is automatically a unit there, or the class would require \(P=\ell\), outside the actual prime interval.

The half-dimensional lower sieve can be used with a fixed reference density. For the absent primes outside \(M\), attach independent artificial marks of probability \(1/(\ell-1)\). Artificial marks only decrease the survivor count. For a sieve divisor \(de\), with \(e\) made up of artificial primes, the remainder is \(g(e)\) times the actual prime-progression remainder for \(d\). The extra sum costs at most \(\prod_{\ell\mid kh}(1+1/(\ell-1))=O_{C_0}(1)\). The reference Euler product and sieve constants are therefore independent of \(h,k,\varepsilon\).

Take lower-sieve level \(X^{1/2-\varepsilon/8}\). This is below \((X/k)^{1/2}\) by a fixed power for the chosen \(\varepsilon\). Maximal Bombieri–Vinogradov applies at each of the two actual endpoints, with moduli \(Md\). Its error is \(O_B((X/k)L^{-B})\), uniformly here, and \(Y/k\ge (X/k)L^{-A}\). The sieve parameter is
\[
s_{\rm sieve}=\frac{1-\varepsilon/4}{1-\varepsilon},
\]
so \(f_{1/2}(s_{\rm sieve})\gg\sqrt\varepsilon\). The prime interval contributes \(\asymp Y/(kL)\), and the reference sieve product contributes \(\asymp_M L^{-1/2}\). Thus the pool with no inert divisor of \(v\) at most \(z\) contains at least
\[
c_1\sqrt\varepsilon\,\frac{Y}{kL^{3/2}}
\tag{2}
\]
points, with \(c_1>0\) independent of small \(\varepsilon\). [Bombieri–Vinogradov](https://doi.org/10.1112/S0025579300005313) · [Half-dimensional sieve and its lower function](https://arxiv.org/pdf/2501.16723#page=23)

**Switch the actual bad tail to two prime forms.** Every \(v\) in (2) is \(1\bmod4\). Since \(z^3>X\), a survivor failing \(\kappa(v)\) must be
\[
v=m'q_1q_2,\qquad z<q_1\le q_2,\qquad m'\le X^\varepsilon,
\]
where \(m'\) is odd and split-only and \(q_1,q_2\) are inert primes. Repetition \(q_1=q_2\) is included. The equation \(m'q_1q_2+h=kP\) gives \((m'q_1,k)=1\). If a prime divides both \(m'q_1\) and \(h\), it must equal \(P\), which is impossible since \(m'\le X^\varepsilon\), \(q_1\le\sqrt X\), and \(P\asymp X/k\).

Fix \(m',q_1\). The original cell and the divisibility by \(k\) give the single exact class
\[
q_2\equiv(kb-h)\overline{m'q_1}\pmod{kM}.
\]
Writing its representative as \(q_2^0\), the two primes to upper-sieve are
\[
q_2=q_2^0+kM j,\qquad
P=(m'q_1q_2^0+h)/k+m'q_1M j.
\]
Their determinant is \(Mh\). The original endpoints give the \(j\)-interval length \(Y/(kMm'q_1)\), uniformly at least a fixed power of \(X\) for small \(\varepsilon\). Outside primes dividing \(Mkm'q_1h\), the two forms have distinct roots. The usual two-dimensional Selberg upper bound is consequently
\[
\ll_{M,C_0}
\frac{Y}{k m'q_1 L^2}
\prod_{\ell\mid m'}(1+C/\ell).
\tag{3}
\]
For clarity, (3) needs no prime distribution theorem on the switched progression. Apply the integer-interval square sieve with support \(H_j^{1/10}\), where \(H_j\) is the \(j\)-interval length. Both actual primes exceed this cutoff. The CRT remainder is \(O(H_j^{3/5})\) using \(|\lambda_d|\le d\) and at most \([d,e]\) bad residues modulo \([d,e]\). The denominator is \(\gg(\log H_j)^2/\prod_{\ell\mid Mkm'q_1h}(1+C/\ell)\), from the two-root Euler product restricted to a sufficiently small fixed power of the sieve support. The factors from \(k,h,M,q_1\) are uniformly bounded by the imposed budgets.

Now the short **exponent** band for \(q_1\) and the split-only cofactor give
\[
\sum_{z<q_1\le\sqrt X}\frac1{q_1}\ll\varepsilon,\qquad
\sum_{\substack{m'\le X^\varepsilon\\m'\ {\rm odd,\ split\text{-}only}}}
\frac1{m'}\prod_{\ell\mid m'}(1+C/\ell)\ll\sqrt{\varepsilon L}.
\]
The latter follows by bounding with the split-prime Euler product; the extra factors cost a convergent product. Subtract all points with the displayed tail, including repeated factors. This leaves no inert factors on the second axis and ensures the stated exact single-mark weight. Thus all actual bad-tail points in (2) number at most
\[
C_2\varepsilon^{3/2}\frac{Y}{kL^{3/2}},
\tag{4}
\]
with \(C_2\) independent of small \(\varepsilon\). Equations (2) and (4) are on the same actual interval and progression. Fix \(\varepsilon\) small enough that \(C_2\varepsilon<c_1/2\). The resulting positive lower bound is for the **true** \(\kappa(n-t)\) test.

**Sum the cofactors and deduct the original weight.** Uniformly over the budgeted \(h\), the admissible \(m\) have harmonic sum \(\gg_{C_0}\sqrt{\mu L}\). One direct proof uses squarefree products of allowed split primes up to \(X^{\mu/B_0}\) under harmonic weighting. For fixed sufficiently large \(B_0\), the expectation of \(\log m\) is at most \(\mu L/4\). The expectation of \(\sum_{\ell\mid m}1/\ell\) is bounded by \(\sum_\ell1/\ell^2\), so the two restrictions retain a fixed fraction of the harmonic product. Removing primes dividing \(h\) costs only a bounded factor. Also the harmonic sum of the allowed \(p\) is \(\tfrac12\log(\beta_+/\beta_-)+o(1)\); primes dividing \(hM\) cost \(o(1)\).

Summing the true lower bound over \(m,p\) now gives \(\gg T/L\). There is no multiplicity loss: the two inert primes in \(n-s\) uniquely identify the small \(p\) and the large \(P\), and their quotient uniquely identifies \(m\). On these points the original square is exactly \((1+\lambda_p)^2\). The optimal-weight formula gives \(1+\lambda_p=\log p/\log D+o(1)\) uniformly in the marked band, so the square is at least \(4\beta_-^2+o(1)\). True pairs have weight exactly one. This yields an unconditional deduction from the original majorant of at least \((4\beta_-^2+o(1))c_*T/L\) on the budgeted pairs.

In the full native rectangles, a fixed positive proportion of open pairs obey the budget for sufficiently large fixed \(C_0\), by the averaged reciprocal-prime bound of [#1823](https://github.com/Samsen879/a303656/pull/1823). Keep the previous upper bound on all other pairs. Averaging gives (1). The constants \(c_1,C_2,c_*,\Delta_C\) are unconditional existence constants; this proof does not assign a numerical value to \(\Delta_C\). The result is a strict improvement of the two-point upper multiplier, with no asserted improvement to the global exception rate.

## Exact replay

The same native pair, fixed \(k=443\), cell, and finite physical window give two sifted prime points. The good point survives exact factorization of the right remainder. The bad point is recovered by the switched two-prime progression with both original endpoints. The original finite rational square on the good single-marked false positive has \(\lfloor10^6W\rfloor=283637\). The finite cutoff values are controls for the identities, not a numerical determination of the asymptotic constants.

Run `python3 -I -B check.py` in this directory.

Primary sieve reference: [Iwaniec, The half dimensional sieve](https://doi.org/10.4064/aa-29-1-69-95).

