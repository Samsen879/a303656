**Balanced inert semiprimes carry a vanishing share of both the absolute and the signed CRT main terms.** The remaining blocks can be quantified by their largest prime factor. Even after removing every modulus with a prime factor greater than its square root, **11.8626% of the absolute main term and 46.7160% of the signed main term remain** in a fixed physical cell. With both moduli varying, **1.4072% of the absolute main term** lies in the block where neither modulus has a prime factor greater than its square root, for each fixed compatible shared gcd.

These are CRT main-term statements. The signed physical-minus-CRT error on those remaining blocks is still open.

### One varying modulus

Keep a fixed feasible physical cell \(n\equiv a_*\pmod W\) and actual distinct native shifts \(s,t\), with \(0<|t-s|<q\). Here \(q\asymp D\) is an outer inert prime coprime to \(W\). The inner moduli satisfy \(D<u\le2D\) and \((u,Wq)=1\). Their exact physical CRT mass is \(Y/(Wuq)\).

Write \(\mu_-(u)\) for the actual inert Möbius coefficient and set \(f_+=|\mu_-|\), \(f_-=\mu_-\). For fixed \(0<\lambda\le1/2\), define the block
\[
 \mathcal L_\lambda=\{u:P^+(u)>u^{1-\lambda}\}.
\]
The large prime is unique. As \(D\to\infty\), the ratios of the block’s CRT masses to the corresponding full dyadic CRT masses are
\[
\boxed{
 F_+(\lambda)=\operatorname{artanh}\sqrt\lambda,\qquad
 F_-(\lambda)=\frac1{\sqrt\lambda}-\operatorname{artanh}\sqrt\lambda .
}
\]
The second is a ratio of signed sums, so it can exceed one. At \(\lambda=0.02\), for example, the block has **14.2376%** of the absolute mass but **6.92869 times** the signed mass. The complement has the opposite sign in that case.

This gives a direct limit on the earlier certificates. A \(b\)-times-prime block with \(b\le X^{0.01}\) and \(D\asymp q\ge\sqrt X\) occupies at most \(14.2376\%+o(1)\) of the absolute CRT mass, even if one grants coverage of the entire sharp block. Fixed-shape balanced semiprime blocks add \(O((\log D)^{-2})\) to the harmonic ledger. The full absolute and signed ledgers have orders \((\log D)^{-1/2}\) and \((\log D)^{-3/2}\), respectively. Any fixed finite collection of the balanced blocks is therefore negligible on either scale.

**Derivation.** Put
\[
 c_{\pm,W}=\frac1{\sqrt\pi}\lim_{\sigma\downarrow1}
 (\sigma-1)^{\pm1/2}
 \prod_{\substack{p\equiv3\ (4)\\p\nmid W}}(1\pm p^{-\sigma}),
\]
where the upper and lower signs are used consistently. Both constants are positive. The prime averages are \(+1/2\) and \(-1/2\), with arbitrary fixed log-power error by the prime number theorem modulo \(4\). The coefficients have absolute value at most one. Selberg–Delange gives the summatory leading terms \(c_{+,W}x/\sqrt{\log x}\) and \(-c_{-,W}x/(2(\log x)^{3/2})\), with one more inverse log in the errors. Thus the full dyadic harmonic sums are asymptotic to
\[
 c_{+,W}\log 2\,(\log D)^{-1/2},\qquad
 -\tfrac12c_{-,W}\log 2\,(\log D)^{-3/2}.
\]
Omitting multiples of \(q\asymp D\) costs \(O(1/D)\). [Granville–Koukoulopoulos, *Beyond the LSD method for the partial sums of multiplicative functions*, Theorem 1](https://link.springer.com/article/10.1007/s11139-018-0119-3)

For the large-prime block write \(u=bp\). At the real product endpoint \(x\), the cutoff is exactly \(b<x^\lambda\). The prime number theorem in \(3\bmod4\), applied to the \(p\)-interval for each \(b\), gives the block harmonic sum as
\[
 \frac{\pm1}{2}\int_D^{2D}
 \sum_{\substack{b<x^\lambda\\(b,W)=1}}
 \frac{f_\pm(b)}{b\log(x/b)}\,\frac{dx}{x}
 +o((\log D)^{-3/2}).
\]
This uses the logarithmic integral on the actual truncated interval. Every \(p\)-endpoint is at least \(D^{1-\lambda}\), so the prime-number-theorem errors summed against \(1/b\) are smaller than any fixed inverse power of \(\log D\). Strict endpoint equalities contribute \(O(D^{\lambda-1})\).

For the absolute sum, partial summation uses
\(\sum_{b\le y,(b,W)=1}f_+(b)/b=2c_{+,W}\sqrt{\log y}+O(1)\).
For the signed sum the corresponding prefix is
\(c_{-,W}/\sqrt{\log y}+O((\log y)^{-3/2})\). To see the latter, the summatory asymptotic makes the harmonic series converge and its Abel limit is zero, from the Euler product. Subtract its tail by partial summation. Inserting the two prefixes in the integral gives the stated ratios. The signed expression uses
\[
 \frac1{(1-\lambda)\sqrt\lambda}
 -\int_0^\lambda\frac{dt}{\sqrt t(1-t)^2}
 =\frac1{\sqrt\lambda}-\operatorname{artanh}\sqrt\lambda .
\]

### Both physical moduli varying at a fixed shared gcd

Let \(D<u,v\le2D\), with inert squarefree support, \((uv,W)=1\), and \((u,v)=h\) for a **fixed** inert squarefree \(h\) coprime to \(W\). For any changing native label pair, the cell has zero mass if \(h\nmid t-s\). Otherwise the exact mass per pair of moduli is \(Yh/(Wuv)\). Set \(V=Wh\). The full compatible absolute mass is asymptotic to
\[
 \frac{Y}{Wh\log D}(c_{+,V}\log 2)^2
 \prod_{\substack{p\equiv3\ (4)\\p\nmid V}}
 \left(1-\frac1{(p+1)^2}\right).
\]
Restricting the first and second modulus to \(\mathcal L_{\lambda_1}\) and \(\mathcal L_{\lambda_2}\) multiplies this asymptotic by \(F_+(\lambda_1)F_+(\lambda_2)\). A complement replaces its factor by \(1-F_+\). In particular, the block with \(P^+(u)\le\sqrt u\) and \(P^+(v)\le\sqrt v\) has fraction
\[
 \left(1-\log(1+\sqrt2)\right)^2
 =0.0140722258566\ldots .
\]

The product comes from exact coprimality inversion. Write \(u=ha,\ v=hb\), then insert \(\sum_{k\mid(a,b)}\mu(k)\). The \(k\)-term is a product of two harmonic sums at scale \(D/(hk)\), restricted to units modulo \(Vk\), and weighted by \(\mu(k)/k^2\). For each fixed \(k\), multiplying a modulus by \(hk\) only changes the large-prime threshold by a constant factor. Squeezing between fixed cutoffs \(\lambda\pm\eta\) and taking \(\eta\downarrow0\) gives the same fractions.  For \(\lambda=1/2\), the squeeze from above can instead be handled directly. A fixed scale factor changes membership only when a prime is within fixed multiples of \(\sqrt D\). The corresponding cofactor is also within fixed multiples of \(\sqrt D\). Summing \(1/p\) over the primes in that interval costs \(O(1/\log D)\), and summing \(1/b\) over all such cofactors costs \(O(1)\); thus this transition is \(o((\log D)^{-1/2})\) in the absolute ledger. The one-variable constants change by \(\prod_{p\mid k}(1+1/p)^{-1}\), giving the displayed Euler factor after summing \(k\). To justify passing to the limit, for \(k\le\sqrt D\) the absolute harmonic sums are \(O((\log D)^{-1/2})\), by dropping the extra unit restrictions and using the full absolute estimate. For \(k>\sqrt D\), the harmonic sums are \(O(1)\) and the \(k^{-2}\) tail is \(O(D^{-1/2})\).

This last calculation applies to the CRT ledger with both moduli varying and exact gcd compatibility. No averaging across growing \(W\) or across all growing shared gcds is needed for the obstruction: the unresolved blocks already have main-order mass in the fixed compatible \(h=1\) chamber.

Run `python3 verify.py` for numerical evaluations of the closed formulas (not a test of the asymptotics).
