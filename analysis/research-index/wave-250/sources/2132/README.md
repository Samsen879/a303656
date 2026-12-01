A balanced-factor decomposition misses a main-order part of the smooth chamber. I found an explicit family of inert squarefree moduli \(u\) with \(P^+(u)<\sqrt u\) and **no divisor in \([u^{2/5},u^{3/5}]\)**. Requiring both physical moduli to lie in this family still leaves a nonzero leading term in the signed CRT ledger. This gives a support obstruction to balanced convolutions, even with arbitrary coefficients and exact additive congruences.

### A smooth family with no balanced split

Fix the physical cell \(n\equiv a_*\pmod W\), with \(W\) fixed. Keep the two actual native shifts \(s,t\), and take the exact shared-gcd chamber \((u,v)=1\), with \((uv,W)=1\). Write \(f_+=|\mu_-|\) and \(f_-=\mu_-\) for the absolute and signed inert Möbius coefficients.

For \(D<u\le2D\), define \(\mathcal T_D\) by the unique representation
\[
 u=bp_1p_2p_3,\qquad b\le D^{1/100},\qquad
 D^{31/100}<p_1\le D^{32/100},\qquad
 D^{32/100}<p_2\le D^{33/100}.
\]
The \(p_i\) are primes \(3\bmod4\) and \(b\) is inert squarefree. Impose \((u,W)=1\). The product interval forces \(D^{34/100}\le p_3<2D^{37/100}\), so the three prime ranges are disjoint for large \(D\) and \(p_3<\sqrt u\). A divisor using at most one of the \(p_i\) is at most \(2D^{37/100}\). A divisor using at least two exceeds \(D^{63/100}\). For sufficiently large \(D\), these bounds exclude the entire stated balanced interval.

Consequently, any coefficient assembled from convolutions supported on \(u=ab\) with \(u^{2/5}\le a\le u^{3/5}\) vanishes on \(\mathcal T_D\). This remains true after restricting either factor or the product to prescribed residue classes. Such a convolution can contribute to an eventual full proof only if the complementary coefficient is handled separately.

### The omitted block has a signed main term

Set \(L=\log D\), \(\lambda=1/100\), and define
\[
 K(y)=\int_{.31}^{.32}\int_{.32}^{.33}
        \frac{dz\,dx}{xz(1-y-x-z)},\qquad
 J_+=\int_0^\lambda\frac{K(y)}{\sqrt y}\,dy,\qquad
 J_-=\frac{K(\lambda)}{\sqrt\lambda}
       -\int_0^\lambda\frac{K'(y)}{\sqrt y}\,dy .
\]
Both constants are strictly positive. In particular \(K'(y)\le K(\lambda)/.34\), so \(J_-\ge (K(\lambda)/\sqrt\lambda)(1-2\lambda/.34)>0\).

Let \(c_{\pm,W}\) be the previous Selberg–Delange constants, normalized so the unrestricted dyadic harmonic sums have leading terms \(c_{+,W}\log 2\,L^{-1/2}\) and \(-c_{-,W}\log 2\,L^{-3/2}/2\). Then
\[
 \sum_{u\in\mathcal T_D}\frac{f_+(u)}u
 \sim \frac{c_{+,W}\log 2}{8\sqrt L}J_+,\qquad
 \sum_{u\in\mathcal T_D}\frac{f_-(u)}u
 \sim -\frac{c_{-,W}\log 2}{8L^{3/2}}J_- .
\]
Thus the omitted family carries limiting fractions \(J_+/8>0\) and \(J_-/4>0\) of the respective full one-modulus main terms.

For the derivation, first fix \(b\). The prime number theorem modulo \(4\), in harmonic form, integrates the first two primes over their logarithmic bands with measures \(dx/(2x)\) and \(dz/(2z)\). Integrating \(p_3\) over the interval forced by \(D<u\le2D\) supplies the remaining factor \((\log 2)/(2L)\). In this step one can keep the exact kernel with denominator \(\log T/L-y-x-z\) at product endpoint \(T\in[D,2D]\), where \(y=\log b/L\). Its difference from \(K\) is \(O(L^{-1})\) in \(C^1[0,\lambda]\), uniformly in \(T\). The prime-number-theorem errors are smaller than any fixed inverse log because all three prime scales are fixed positive powers of \(D\).

Partial summation in \(b\) then uses the harmonic prefixes \(2c_{+,W}\sqrt{\log b}+O(1)\) and \(c_{-,W}/\sqrt{\log b}+O((\log b)^{-3/2})\). The signed kernel must be treated by this partial summation. Bounding its replacement error against absolute coefficients would spend the signed main-term scale. Finally \(f_-(bp_1p_2p_3)=-f_-(b)\), which gives the minus sign. [Granville–Koukoulopoulos, *Beyond the LSD method for the partial sums of multiplicative functions*, Theorem 1](https://link.springer.com/article/10.1007/s11139-018-0119-3)

### The actual two-modulus chamber

For \(u,v\in\mathcal T_D\) with \((u,v)=1\), the three physical congruences \(n\equiv a_*\pmod W\), \(n\equiv s\pmod u\), and \(n\equiv t\pmod v\) have period \(Wuv\). This holds for every changing label pair on the fixed cell. The signed CRT mass of this block is
\[
 \boxed{\displaystyle
 \sum_{\substack{u,v\in\mathcal T_D\\(u,v)=1}}
 \mu_-(u)\mu_-(v)\frac{Y}{Wuv}
 \sim
 \frac{Y}{W L^3}
 \left(\frac{c_{-,W}\log 2}{8}J_-\right)^2
 \prod_{\substack{p\equiv3\ (4)\\p\nmid W}}
 \left(1-\frac1{(p-1)^2}\right).}
\]
The absolute version has \(L^{-1}\), \(c_{+,W}J_+\) in place of \(c_{-,W}J_-\), and \(p+1\) in place of \(p-1\).

Here the Euler factors come from exact gcd inversion. Insert \(\sum_{k\mid(u,v)}\mu(k)\). For each fixed \(k\), its primes must lie in both small cofactors once \(D\) is large. Extracting \(k\) changes each signed one-variable constant by \(\prod_{p\mid k}(1-1/p)^{-1}\). The two signs from extracting \(k\) cancel, and the two harmonic denominators give \(k^{-2}\).

The signed limit also requires a tail bound. Removing the primes of \(k\) from the signed harmonic prefix is convolution with the indicator of integers supported on those primes. For every fixed \(\eta>0\), the resulting prefix at \(y\) is \(O_\eta(k^\eta/\sqrt{\log(2y)})\). Split the convolution multiplier at \(\sqrt y\). On the first part use the original prefix bound, and on the tail use \(y^{-1/4}\prod_{p\mid k}(1-p^{-1/2})^{-1}\ll_\eta y^{-1/4}k^\eta\). For \(k\le D^{\lambda/2}\), partial summation in the remaining cofactor now bounds each extracted harmonic block by \(O_\eta(k^\eta L^{-3/2})\). This gives summable domination by \(k^{-2+2\eta}\) after normalization. For \(k>D^{\lambda/2}\), the trivial dyadic harmonic bound makes the tail power-small.

For a finite physical control, take \(D=10^{12}\). The triples \((5279,6947,27271)\) and \((5303,6959,27103)\) give coprime moduli \(1000115191723\) and \(1000197647431\) in the family, each with \(b=1\). At \(W=695533608\), \(a_*=644012603\), and \((s,t)=(3^{10}+5^8,3^{12}+5^8)\), the least nonnegative simultaneous CRT representative is \(79437732488646653921067867092651\), with period \(695751213980961072501899526205704\).

The obstruction is specific to the support of balanced convolutions. An unbalanced decomposition can reach this family, for instance by separating one of its macroscopic primes from the other factors. The unresolved analytic step is a signed estimate for the **physical count minus its CRT term** on such a block with both moduli varying. The nonzero CRT term above does not bound that error.

Run `python3 verify.py` for the finite CRT and factor support assertions.
