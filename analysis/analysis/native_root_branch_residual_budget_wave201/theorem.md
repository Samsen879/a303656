The \(43\) root branches now have an explicit residual budget. On either original \(71\) or \(179\bmod216\) slice, the average normalized mixed residual over the 43 square-divided branches satisfies, in the fixed-panel iterated limit,
\[
 \boxed{\qquad -12\ \le\ \overline R_{\rm root}\
                   \le\ 12(\pi/2-1).\qquad}
\]
With the \(43^{-3}\) weight in the physical decomposition, this gives an absolute allowance below **\(0.000151\)** in the original normalization. The upper-side allowance is below **\(0.000087\)**. The bound uses the actual Boolean pair count. It does not determine the sign on the retained nonroot targets.

## Square-divided pair bound

Keep the original divided cell \(C\), with \(n\equiv r\bmod216\), \(n\equiv341\bmod343\), and the real window \((x,x+Y]\), \(Y\ge X/(\log X)^A\). This result is for \(C\) before any additional \(19^a\)-conditioning. Put \(p=43\). In branch \(B_j\), with \(n\equiv14+pj\bmod p^2\), retain only labels congruent to \(n\bmod p^2\). Their true tests become
\[
 b_2\!\left(\frac{n-s}{49p^2}\right),\qquad
 b_2\!\left(\frac{n-t}{49p^2}\right).
\]
For a cross pair, let \(\Delta=(t-s)/(49p^2)\). In the first quotient variable the actual endpoints are \((x-s)/(49p^2),(x+Y-s)/(49p^2)\), and the progression has fixed modulus \(1512\). The shift to the second quotient is exactly \(\Delta\).

Write \(\mathcal I=\{\ell\ge11:\ell\equiv3\bmod4,\ \ell\text{ prime}\}\). The pair upper sieve in this progression has leading upper coefficient
\[
 \frac{\pi}{2}\,\beta^2\,\mathcal K(\Delta),\qquad
 \beta=\frac{64}{21}K_{\rm LR},\qquad
 \mathcal K(\Delta)=\prod_{\ell\in\mathcal I}
       (1-\ell^{-2})\sum_{a=0}^{v_\ell(\Delta)}\ell^{-a}.
 \tag{1}
\]
Here the coefficient multiplies the number of physical targets in the branch divided by \(\log X\). It is an upper bound, with no pair asymptotic assumed.

To obtain (1), cut the two inert square roots off at \(X^\eta\), with \(\eta>0\) fixed. At each prime in their lcm, impose the **exact** two valuations, including valuation zero on an axis if its square root is a unit there. This produces at most \(\operatorname{rad}([d_1,d_2])\) progression classes for the square-root assignment \((d_1,d_2)\). On the other inert primes, sieve the distinct roots of the two quotient forms.

For the Selberg denominator, use reference weight \(2/(\ell-2)\) on \(\mathcal I\). Decreasing any local weight from \(u\) to \(u'\) changes the denominator by a ratio at most \((1+u)/(1+u')\): write the old and new sums as \(A+uB,A+u'B\), with \(0\le B\le A\). Thus the reference asymptotic applies uniformly with the exact local correction factors, even when \(\Delta\) moves. The reference denominator is \(C_s\log R(1+o(1))\) by its Euler product and the scalar Karamata theorem. With \(\chi=\chi_4\),
\[
 C_s=\frac{2}{\pi}
 \prod_{\ell=3,7}\frac{\ell-1}{\ell+1}
 \prod_{\ell\in\mathcal I}
 \frac{1-\ell^{-1}}{(1+\ell^{-1})(1-2/\ell)}.
\]
Summing the exact local valuation gates over all assignments gives the true density of two even valuations at each prime. That density is \((\ell/(\ell+1))^2K_\ell(\Delta)\), with \(K_\ell\) the local factor of \(\mathcal K\). The ratio of the resulting reference product to \(C_s\beta^2\) is \(\pi/4\). [Selberg upper sieve, Theorem 30](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/) · [Scalar Karamata theorem](https://pmc.ncbi.nlm.nih.gov/articles/PMC3955396/)

For the actual endpoints, take \(R=X^{1/2-3\eta}\). The floor-error sum per progression is \(O(R^2(1+\log R)^5)\): on squarefree sieve moduli the weight and root factors together are at most \(6^{\omega(d)}\). The square assignments and progression classes cost at most \(X^{4\eta}\) in total. Larger square roots contribute \(O(YX^{-\eta}+\sqrt X)\) by direct counting on either axis. These errors are negligible after division by the physical branch size and multiplication by \(\log X\), uniformly in the stated windows. Let \(X\to\infty\) first and then \(\eta\downarrow0\). The factor from \(1/\log R\) tends to two, giving (1).

## An explicit bound uniform in the 43 root addresses

Let \(A=3^{1176}\), and let \(H_j\) be the limiting cross-label average of \(\mathcal K(\Delta)\) on \(B_j\). I obtain
\[
 H_j<12\qquad\text{for every }j.
 \tag{2}
\]

Fix the other three exponent indices. Compatibility with \(B_j\) fixes the remaining \(3\)-axis index modulo \(43\), because \(A\equiv560\bmod43^2\) has order \(43\) there. For an eligible divisor \(d\), the test \(d\mid\Delta\) then gives
\[
 \Pr_j(d\mid\Delta)
  \le \frac{43}{\operatorname{ord}_{43^2d}(A)}
  \le \frac{43}{\operatorname{ord}_d(A)}.
 \tag{3}
\]
The first inequality reads the *same* exponent in both congruences. It also applies when \(d\) itself contains \(43\).

For the numerical bound, discard the prefactors \(1-\ell^{-2}\), split the positive divisor product at \(Z=2^{40}\), and bound the part at \(\ell\le Z\) pointwise. Its upper bound is \(288/25=11.52\). Here are the constants for that estimate. For \(s=1+1/\log Z\), replacing \(\ell^{-1}\) by \(\ell^{-s}\) costs at most \(\exp(1+7/27)<18/5\), using
\(\sum_{\ell\le Z}\log\ell/(\ell-1)\le\log Z+7\).
The full eligible Euler product at \(s\), squared, is
\[
 \frac{\zeta(s)(1-2^{-s})}{L(s,\chi_4)}
 \prod_{\ell=3,7}\frac{1-\ell^{-s}}{1+\ell^{-s}}
 \prod_{\ell\in\mathcal I}(1-\ell^{-2s})^{-1}.
\]
It is at most \(29(41/80)(3/2)(69/131)(87/113)(10/9)<(16/5)^2\), by the elementary zeta bound, the alternating series for \(L(s,\chi_4)\), and summing \(1/(n^2-1)\) for \(n\ge11\).

For the product over \(\ell>Z\), group divisors by \(\operatorname{ord}_d(A)\in[M,2M)\) with dyadic \(M\). The possible primes divide \(\prod_{m\le2M}(A^m-1)\), whose logarithm is below \(3900M^2\). For \(M\le2^{16}\), the logarithm of the high-prime shell product is at most \(3900M^2/(Z\log Z)<0.6\). Use \(e^u-1\le2u\) and (3). For \(M>2^{16}\), split its Euler product at \(Q_M=2^{16}M^2\). The part through \(Q_M\) is bounded by the ratio of the all-prime products at \(Q_M\) and \(Z\). The elementary zeta comparison bounds the whole high-prime shell by \(6(1+\log Q_M)/\log Z\), including the primes above \(Q_M\). Summing the two shell estimates bounds the nonconstant high-prime contribution by
\[
 \frac{4\cdot43\cdot3900\cdot2^{16}}{27Z}
 +\frac{6\cdot43}{27\cdot2^{16}}
          \left(1+\frac7{10}(16+36)\right)
 <\frac1{100}.
\]
Thus \(H_j\le(288/25)(101/100)<12\).

The finite exponent-window averages used in the sieve converge to these kernel averages. For clarity, the fixed-divisor phase count in (3) has a finite-window endpoint term \(O(1/\log X)\). Uniform integrability follows by squaring the divisor-product majorant and truncating its positive squarefree expansion at divisors \(\le(\log X)^\epsilon\): the log-divisor Markov argument retains a fixed fraction after restricting its primes to a sufficiently small power of \(\log X\). The order-shell sum converges with those fixed weights, and the finite exponent endpoint term is \(o(1)\). Moreover, the averaged sum of \(1/\ell\) over prime divisors of \(\Delta\) above a fixed \(Z_0\) tends to zero as \(Z_0\to\infty\), by (3), \(\operatorname{ord}_\ell(A)\gg\log\ell\), and the pointwise size bound for primes above \((\log X)^2\). Cauchy–Schwarz with the squared majorant gives the requisite tail for the kernel average. This step keeps the actual moving label differences in (1).

## Residual budget

On \(B_j\), the normalized projected product of the two means tends to \(H_j\) as the fixed panels exhaust the inert primes. The true normalized product moment has lower bound zero and limsup at most \((\pi/2)H_j\) by (1). Therefore the normalized residual, after subtracting the projected product, has iterated lower and upper bounds \(-H_j\) and \((\pi/2-1)H_j\). This proves the stated interval for every root address, and hence for their average.

The window limit is taken first for each fixed panel. The bound controls the root term in the earlier decomposition, with total weight \(43^{-3}\); it does not control the orthogonal residual on the \(42/43\) nonroot targets.

## Exact replay

The rational checks below certify the numerical shell budget. The two norm witnesses use a native cross pair with a *common* \(43^2\) lift and realize both hits after the literal division by \(49\cdot43^2\).

Run `python3 -I -B check.py`. Root exact numerical inequalities and literal divided norm pairs passed. The analytic leading sieve constant and moving-label average are pending independent proof audit. Builds on #1941 and #1938.
