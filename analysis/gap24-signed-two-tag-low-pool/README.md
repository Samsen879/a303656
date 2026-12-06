# Gap-24 signed two-tag selection in the low pool

Frozen main is 21ca85cc4eb2058ea165ceedabeb60425532a54d. The original word and spectral input is [#3539 at 4013e990f32da8448badf6bc0c9c74fcaa89aec9](https://github.com/Samsen879/a303656/blob/4013e990f32da8448badf6bc0c9c74fcaa89aec9/analysis/r10-04-negative-discrete-support-tail/README.md). The exact prefix is [#3555 at 3aed8070832c5965667485c36eb87c009539628b](https://github.com/Samsen879/a303656/blob/3aed8070832c5965667485c36eb87c009539628b/analysis/gap24-low-support-selected-projection/README.md). The earlier high-negative and top-dyad slices are [#3546 at 9b8df23f62a2b172e35c97fa64afad0a18fb6490](https://github.com/Samsen879/a303656/blob/9b8df23f62a2b172e35c97fa64afad0a18fb6490/analysis/gap24-polylog-negative-discrete-tail/README.md) and [#3567 at acf47bcd0b766f8e5f88ac2d4206cb37f1ff5c58](https://github.com/Samsen879/a303656/blob/acf47bcd0b766f8e5f88ac2d4206cb37f1ff5c58/analysis/gap24-positive-dyad-low-pool/README.md). Arithmetic input is [Nair and Tenenbaum, Acta Math. 180 (1998), Corollary 3](https://www.researchgate.net/publication/226736759_Short_sums_of_certain_arithmetic_functions), applied to a family of tilted multiplicative weights below. [Fixed-modulus prime distribution](https://dlmf.nist.gov/27.11) supplies the count and the Euler estimates.

## Selection and result

Use \(H=CX^{2/3}\), \(T=X/H\), \(\delta=\epsilon/T\), \(v=\lfloor X^{1/128}\rfloor\), \(D=v^{29}\), \(\ell=1+\operatorname{bitlength}(v)\), and the original split boxes \(\mathcal B_j=(v^{2^{-j-1}},v^{2^{-j}}]\). Let \(\mathcal V=(v/2,v]\) and \(\mathcal J=(v/4,v/2]\) on split primes. The new selection \(\mathscr S_X\) has:
- any original full negative support \(1<b\le\ell^7\) with \(b\ne5\);
- no positive prime of \(\mathcal V\);
- at least one positive prime in \(\mathcal J\) and at least one in \(\mathcal B_2\);
- all other original positive choices, with \(I_{216}\) retained.

The words with \(B_{ab}=0\) contribute zero and are excluded from the cardinal count. Let \(\mathscr L_X\) count all original words with \(B_{ab}\ne0\), \(b\le\ell^7\), before deductions, including \(b=1\). For all sufficiently large \(X\),
\[
\#\mathscr S_X\ \ge\
\frac{\#\mathscr L_X}{42\sum_{j=0}^{13}39^j}.
\tag{1}
\]
The selection is disjoint from the named earlier paid slices: the high-negative tail, prefix-only and zero-top exterior groups, fixed \(b=5\), top-dyad positive slices, and the two-box and two-negative projections with positives restricted to the prefix and first two boxes. Thus (1) also gives a positive fraction of the remaining words after those deductions. The fraction is cardinal, not weighted by \(B_{ab}\) or spectral mass.

Fix \(C>0,\ 0<\epsilon\le1/100\). The original open-band net on this selection satisfies
\[
\boxed{\quad |\mathcal D_{\alpha,\mathscr S_X}(X,Z)|
 \ll_{C,\epsilon} \frac{H}{(1+\log v)^2}
 \ll_{C,\epsilon}\frac{Ha_v}{1+\log v}.\quad}
\tag{2}
\]
This holds for every sufficiently large real \(X\), every real \(Z\in[X/3,X]\), and separately for both phases \(\alpha=73,181\bmod216\). Equal eigenspaces are merged. The open band is \(X^{1/6}<t<X^{3/8}\) with the literal multiplier \(\widehat j_{\delta/4}(t)^4[b_{R(Z+H)}(t)-b_{R(Z)}(t)]\), \(R(y)=\operatorname{arcosh}(1+y/12)\).

For a fixed genuine direction one may take the subfamily \(b=13\); both (2) and the tag-selection count conditional on this \(b\) hold. Every fixed split prime eventually lies in the exact #3555 prefix: its finite primorial constraint eventually holds, and the capacity of its box tends to infinity. Thus a genuinely fixed prime cannot remain exterior. The present selection keeps the full negative direction at \(13\) by differentiating in it and removes it from the variables eligible for a positive direction. In general the same rule applies to each \(p\mid b\).

## 1. Exact signed grouping

Use \(x_p=2/p\), \(z_p=y_pk_p^+(M)\), and \(w_p=x_p+z_p\) for a native determinant-24 matrix. The original coefficients are \(B_d=y(d)\partial_d W_v(x)\) with \(W_v=\prod_j U_j-\sum_j V_j\prod_{i\ne j}U_i\), \(U_j=\sum_{h=0}^{K_j}(-1)^he_h\), \(V_j=e_{K_j+1}\), \(K_j=12+2j\). The largest possible support product of any monomial is at most \(v^{29}\) since \(\sum_{j\ge0}K_j2^{-j}=28\) and at most one overflow adds at most one. A nonzero derivative therefore already obeys the original \(ab\) cutoff.

For a fixed negative support \(b\), apply \(\partial_b\) and keep the full kernel product \(\prod_{p\mid b} y_pk_p^-(M)\). Outside \(b,\mathcal V,\mathcal J,\mathcal B_2\), evaluate at the actual \(w\); at \(\mathcal V\) keep \(x\). A tag in each of \(\mathcal J,\mathcal B_2\) is the exact two-fold evaluation difference between using \(w\) and \(x\) on the tagged sets. Telescoping each difference in a fixed order gives a sum over one distinguished \(p\in\mathcal J\) and one \(q\in\mathcal B_2\), with the literal factor \(z_pz_q\), evaluated on \(\partial_{bpq}W_v\). In each tagged set variables before the distinguished prime use \(w\) and those after use \(x\). The tagged expansion is exact by multilinearity and makes no multiplicity estimate about the original words.

Put \(\mathcal M=\{0,2\}\cup\{j:\mathcal B_j\text{ meets }b\}\) in this expansion. At any box in \(\mathcal M\) let \(\nu_j\) be the derivative order, including any of \(p,q\). The absolute derivative factors from \(U_j\) and \(V_j\), added together, are at most \(\sum_{h\le K_j+1-\nu_j}e_h(\bar w)\) over its remaining variables with \(\bar w_p=\max(x_p,w_p)\). This follows by deleting the differentiated variables and shifting the alternating truncation by \(\nu_j\); if \(\nu_j>K_j+1\) both factors are zero. At every unmarked box all positive variables use the physical \(w\).

There is a signed gain in these unmarked boxes. For any ordered vector with \(0\le w_i\le2\),
\[
\prod_i(1-w_i)-\sum_{h=0}^K(-1)^h e_h(w)
=(-1)^{K+1}\sum_{i_1<\cdots<i_{K+1}}
   w_{i_1}\cdots w_{i_{K+1}}\!\!\prod_{j>i_{K+1}}\!\!(1-w_j).
\]
Indeed every term of degree greater than \(K\) is assigned by its first \(K+1\) occupied indices. In particular
\[
 |U_j(w)|+V_j(w)\le G_j+2e_{K_j+1}(w),\qquad
 G_j=\prod_{p\in\mathcal B_j}|1-w_p|.
\tag{3}
\]
This identity applies to the genuine \(S=2\) state, where \(w_p>1\). Bounding all the signed terms of \(U_j\) separately would lose \(G_j\).

For split \(p\), the four linear incidence forms \(c+sf b+i(sd-fa)=0\) distinguish the two isotropic lines for each of the two Gaussian vectors with norms \(m,m+24\). Therefore \(S_p>0\) exactly when \(p\mid m(m+24)\). For the three states the original \(1-w_p\) is, respectively,
\[
1-\frac{2(p+1)}{(2p-1)p(p-1)},\qquad
\frac{p-2}{2p-1}\left(1+\frac{p+1}{p(p-1)}\right),\qquad
-\frac{p-2}{p(2p-1)}.
\]
The latter two have absolute value at most \(1/2\), and the first at most one. Thus \(G_j\le\prod_{p\in\mathcal B_j}2^{-1_{p\mid m(m+24)}}\). Also \(\bar w_p\le 2/p+2\,1_{p\mid m(m+24)}\).

## 2. The tilted joint progression bound

Let \(U,V\) be relatively prime split-supported forced factors, \(UV\le X^{29/64}\), and let \(\mathcal P\) be any set of split primes at most \(v\), disjoint from \(UV\). Write \(f_2=r_2/4\), and
\[
F_{\mathcal P}(n)=f_2(n)\prod_{\substack{p\mid n\\p\in\mathcal P}}\tfrac12 .
\]
For each original phase on any real interval of length \(O_{C,\epsilon}(H)\) in \(m\asymp X\), the preceding joint progression argument gives the strengthened, uniform bound
\[
\sum_{\substack{m\in I,\ m\equiv\alpha\ (216)\\U\mid m,\ V\mid m+24}}
F_{\mathcal P}(m)F_{\mathcal P}(m+24)
\ll_{C,\epsilon}
\frac{H\,\tau(U)\tau(V)}{UV}
\exp\left(-2\sum_{p\in\mathcal P}\frac1p\right).
\tag{4}
\]
Here are the exact dependencies for this use of Corollary 3. With the least nonnegative CRT representative \(m_0\bmod216UV\), the two quotient forms are \(216V n+m_0/U\) and \(216U n+(m_0+24)/V\). They are primitive, have resultant \(216\cdot24\) and coefficient product height \(O(UV)\), and have no roots at 2 and 3. Away from 216 there are two distinct simple roots, except at \(p\mid UV\) where exactly one form has roots. There is no fixed prime divisor and the reduced discriminant parameter is one. With \(g=2,\ \delta_{\rm NT}=1,\ \varepsilon_{\rm NT}=1/64\), the quotient interval at \(x\asymp X/(UV)\) with length comparable to \(H/(UV)\) has height and length margins \(X^{3/32}\) and \(X^{59/768}\). A shorter interval can be contained in such an interval for the nonnegative upper bound, without changing the physical kernel. The endpoint lattice is the exact affine image of the original interval. All functions \(F_{\mathcal P}\) have the same prime-power and small-power upper bounds, because \(0\le F_{\mathcal P}\le f_2\le\tau\) and they are multiplicative. Extraction of \(U,V\) costs \(\tau(U)\tau(V)\), including higher-than-forced prime powers; the tilt only uses unforced primes.

The un-tilted Euler product in Corollary 3 is bounded uniformly: split factors \((1-2/p)(1-1/p)^{-4}\) have logarithm \(2/p+O(p^{-2})\), inert factors \((1-2/p)(1-1/p^2)^{-2}\) have the opposite first-order term, and every forced split factor \((1-1/p)^{-1}\) is no larger than its unforced counterpart. The new ratio at a tilted split prime is exactly \((1-1/p+1/(2p^2))^2\): each root sum at that prime changes from \((1-1/p)^{-2}\) to its average with one. Thus the ratio is \(\exp(-2/p+O(p^{-2}))\). All \(\mathcal P\) primes are below the quotient's \(x\), proving (4) with no cost depending on their number.

## 3. Summing the original geometric selection

After the exact tag differences, the absolute differentiated Brun expression is bounded by the product of the per-box sums of the absolute \(U,V\) derivative factors. Expand (3) by taking either \(G_j\) or the elementary tail at each unmarked box. For any such term, put in the omitted set exactly the marked boxes and those where the elementary tail was picked. The remaining split primes up to \(v\) form \(\mathcal P\) for (4). Forced factors occur only in omitted boxes. By the fixed-progression reciprocal asymptotic,
\[
 \exp\left(-2\sum_{p\in\mathcal P}1/p\right)
 \ll \frac{e^{3\,\#\text{omitted boxes}}}{1+\log v},
\]
since each original box has \(\sum 2/p<3\). This is the saved sieve factor.

The native multiplicity per \(m\) is at most \(16 f_2(m)f_2(m+24)\). In the original physical kernel, the two real endpoints are kept, and the kernel is nonnegative, bounded by one, and supported in \(m\asymp X\) on an \(O_{C,\epsilon}(H)\) real interval. Apply (4) to the positive envelopes for forced factors:
- The original complete negative normalizer direction has envelope \(3/p^2+(2/p)1_{p\mid m(m+24)}+1_{p^2\mid m(m+24)}\), costing \(17/p^2\) with the two roots and divisor extraction.
- Each distinguished tag variable \(|z_p|\le2/p+1_{p\mid m(m+24)}\) costs \(6/p\).
- Each elementary variable \(\bar w_p\le2/p+2\,1_{p\mid m(m+24)}\) costs \(10/p\).

These primes are distinct within a term; at each forced prime power the two root choices are disjoint since split primes do not divide 24. All forced products satisfy \(UV\le b^2 v^{30}\): each box uses at most \(K_j+1\) variables after including the prescribed derivatives, and \(\sum_j(K_j+1)2^{-j}=30\). This is within \(D^2\), including the multiple tails in the positive majorant.

In a marked box the sum of the elementary charges is at most \(e^{15}\), since \(\sum 10/p<15\) in any box. In a box where the elementary tail replaces \(G_j\), the charge is at most \(2\cdot15^{K_j+1}/(K_j+1)!\). Including the lost sieve factor \(e^3\) per omitted box, the sum over choices of unmarked tail boxes converges uniformly by
\[
\prod_{j\ge0}\left(1+2e^3\,15^{K_j+1}/(K_j+1)!\right)<\infty .
\]
The marked boxes cost at most a fixed constant to the power \(2+\omega(b)\). This is absorbed in \(\sum_b\prod_{p\mid b}C_1/p^2<\infty\). The two tag prime sums are \(O((1+\log v)^{-1})\) on \(\mathcal J\) and \(O(1)\) on \(\mathcal B_2\). Together with (4) this is \(O_{C,\epsilon}(H/(1+\log v)^2)\).

The Brun mean satisfies \(a_v=(\prod U_j(x))(1-\sum V_j(x)/U_j(x))\gg\prod_{p\le v,\ {\rm split}}(1-2/p)\gg(1+\log v)^{-1}\), using the pinned overflow bound and fixed-modulus Mertens. This proves the claimed relative rate. Every selected word has a nonconstant negative direction, so the constant spectrum is zero. The pinned #3539 absolute spectral bounds apply wordwise to this same selection, and their fixed-power savings, including the \(1/384\) far margin, absorb the displayed rate. The lower frequency endpoint belongs to the middle piece and the upper endpoint to the far piece. Subtraction yields (2) on the open discrete band.

## 4. Cardinal count of nonzero original words

First exclude \(b=1\) and \(b=5\) without losing more than a factor three. The fixed prime \(13\) is eventually in an exact prefix box, so \(W_v\) factors as \((1-x_{13})\) times a polynomial independent of \(x_{13}\). For either exceptional \(b\), change the 13 direction to negative, whether its old direction was constant or positive. Nonzero \(B_{ab}\) remains nonzero by this exact factorization; the new negative supports 13 and 65 are distinct, and each resulting word has at most two preimages. All resulting words obey the literal cutoffs.

The following nonvanishing rule handles changes within a box. Holding the outside support fixed gives a derivative polynomial of the form \(A U_j+B V_j\) in that box. Holding further prescribed derivatives there lowers the truncation index, keeping the same even/odd polynomial terms with their derivative signs. For the remaining choice of one differentiated prime \(p\), the coefficient is a polynomial in the omitted value \(x_p\) of degree at most \(K_j\). This follows from
\(e_h(x_{\ne p})=\sum_{k=0}^h(-x_p)^k e_{h-k}(x)\), over the full residual background. If one is replacing a prime in a nonzero word, this polynomial is nonzero at that old value. If one is adding the first box prime to a nonzero word, \(A,B\) are not both zero, and the two possible derivative terms have degrees \(K_j-1\) and \(K_j\) with nonzero leading coefficients in the omitted value. Thus in either case at most \(K_j\) candidates give zero. The distinct \(x_p\)'s make the bound apply to actual primes.

All negative primes are below \(\mathcal B_2\) once \(X\) is large. For words with no positive prime in box 2, add any such prime except at most 16. The image has exactly one box-2 positive, hence a unique predecessor from this operation. The increasing box size implies that at least half of the surviving words have a box-2 positive. Adding a first prime in a box fits the original truncation whenever the derivative is nonzero, and hence the \(D\) cutoff.

Next partition these words by \(j\), their positive support count in \(\mathcal V\), where \(0\le j\le13\). For \(j>0\) replace one such prime (choose it deterministically) by any unused prime of \(\mathcal B_0\setminus\mathcal V\) that has nonzero coefficient. If \(N=\#\mathcal B_0\), this gives at least \(N/3\) choices for sufficiently large \(v\), by the prime number theorem and the finite bound on excluded candidates. The resulting word has \(j-1\) top-dyad positives. To reconstruct a predecessor, one of at most 13 top-box positives and one of at most \(N\) possible removed primes must be specified. Thus the count at \(j\) is at most 39 times the count at \(j-1\). The \(j=0\) fraction is at least \(1/\sum_{j=0}^{13}39^j\).

Finally, for a \(j=0\) word without the \(\mathcal J\) tag, add a prime of \(\mathcal J\) if box 0 is empty; otherwise replace one predesignated box-0 positive by a prime of \(\mathcal J\). There are at least \(N/5\) successful choices eventually since \(\#\mathcal J\sim N/4\). The resulting word has exactly one prime of \(\mathcal J\), which identifies the inserted prime; the predecessor is determined by deleting it or choosing an old prime from at most \(N\) possibilities. The fraction with the \(\mathcal J\) tag is at least \(1/7\). Multiplying the four fractions yields (1). With \(b=13\) held fixed one simply omits the first map. The count is uniform in large real \(X\).

## Exact replay

Run python3 -I -B replay.py. The finite replay places actual determinant-24 matrices inside fractional-start windows in both phases. It uses the full original \(S=2\) states at 13 and 17 to verify the signed box remainder even at a variable \(w>1\), checks the exact two-tag finite differences against the telescoped original derivatives, and verifies the local half-tilt Euler factor identity. The cardinal fraction and asymptotic spectral payment are proved above.

