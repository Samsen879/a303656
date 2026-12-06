# Gap-24 joint progression bound at the smaller two-negative boundary

Frozen main is 21ca85cc4eb2058ea165ceedabeb60425532a54d. The word and subtraction inputs are the immutable unmerged drafts [#3539](https://github.com/Samsen879/a303656/blob/4013e990f32da8448badf6bc0c9c74fcaa89aec9/analysis/r10-04-negative-discrete-support-tail/README.md), [#3546](https://github.com/Samsen879/a303656/blob/9b8df23f62a2b172e35c97fa64afad0a18fb6490/analysis/gap24-polylog-negative-discrete-tail/README.md), [#3555](https://github.com/Samsen879/a303656/blob/3aed8070832c5965667485c36eb87c009539628b/analysis/gap24-low-support-selected-projection/README.md), and [#3567](https://github.com/Samsen879/a303656/blob/acf47bcd0b766f8e5f88ac2d4206cb37f1ff5c58/analysis/gap24-positive-dyad-low-pool/README.md). The joint arithmetic input is [Nair and Tenenbaum, Acta Math. 180 (1998), Corollary 3](https://www.researchgate.net/publication/226736759_Short_sums_of_certain_arithmetic_functions) at the original author's copy. This note checks its polynomial discriminant, coefficient norm, local factors and range directly.

## Result and original selection

Fix \(C>0\) and \(0<\epsilon\le1/100\), \(H=CX^{2/3}\), \(T=X/H\), \(\delta=\epsilon/T\), \(v=\lfloor X^{1/128}\rfloor\), \(D=v^{29}\), \(\ell=1+\operatorname{bitlength}(v)\), and \(L_\ell=1+\log\ell\). Let \(L\) be the exact #3555 prefix with product \(P_L\le2(\ell-1)\). Take real scales
\[
4L_\ell\le P,\qquad 4P^2\le Q,\qquad 2Q\le\ell .
\]
Use full negative directions at distinct split primes \(r\in(P,2P]\), \(s\in(Q,2Q]\), all directions on \(L\), and the permitted positive subsets in both original top boxes. All other split directions are constant. Retain the full mod-216 factor and at most four positive primes in \((v/2,v]\).

The fixed-progression prime number theorem gives \(p_0\le(2+o(1))\log(2\ell)\) for the prefix endpoint, since \(\sum_{p\le p_0,p\equiv1(4)}\log p=\log P_L\sim p_0/2\). It also supplies growing prime counts in each exterior range. Both exterior primes exceed \(p_0\), \(s>r^2\) puts them in distinct original boxes, and both box indices tend to infinity uniformly. The original single-overflow rule permits \((|E_0|\le13,|E_1|\le14)\) or \((|E_0|\le12,|E_1|\le15)\), so \(ab\le P_Lrs\,v^{20}\le D\) and \(b\le P_Lrs<\ell^7\) eventually. The four-prime dyad cutoff excludes the earlier five-or-more slices. Restricting further to \(2P<L_\ell^2\) separates the new range from the preceding two-exterior-negative theorem's range \(P\ge L_\ell^2\). The former singleton and former large exterior pair payments do not contain these supports.

Uniformly in the stated scales, for all sufficiently large real \(X\), every real \(Z\in[X/3,X]\), and each phase \(\alpha=73,181\bmod216\), the original open-band net satisfies
\[
\boxed{
|\mathcal D_{P,Q,\alpha}(X,Z)|\ll_{C,\epsilon}
Ha_v\frac{1+\log\log\ell}{PQ\log P\log Q}.
}
\]
The two literal endpoints are those of \(\widehat j_{\delta/4}(t)^4[b_{R(Z+H)}(t)-b_{R(Z)}(t)]\) with \(R(y)=\operatorname{arcosh}(1+y/12)\). The band is \(X^{1/6}<t<X^{3/8}\), with source terms merged on each full eigenspace. The bound also holds when selecting a subcollection of exterior primes and two-box positive supports while retaining every exact prefix direction for each selected exterior choice.

For example \(P=4L_\ell,\ Q=8P^2\) gives \(PQ=512L_\ell^3\), and a bound \(O_{C,\epsilon}(Ha_v/[L_\ell^3(1+\log L_\ell)])\). Here the old separate Shiu upper bound has normalized factor \(\ell/[L_\ell^3(1+\log L_\ell)]\), which tends to infinity. This smaller product is in the disjoint regime \(2P<L_\ell^2\).

## 1. A log-free joint bound on each forced progression

Define \(f_2(n)=r_2(n)/4\) for \(n\ge1\). It is nonnegative and multiplicative, with \(f_2(p^k)=k+1\) at split primes, \(1_{2\mid k}\) at inert primes, and 1 at powers of 2. Let \(U,V\) be coprime split-supported integers with \(UV\le X^{29/64}\). For any real interval \(I\) of length \(O(H)\) in \(m\asymp X\),
\[
\sum_{\substack{m\in I,\ m\equiv\alpha\ (216)\\U\mid m,\ V\mid m+24}}
f_2(m)f_2(m+24)\ll_C \frac{H}{UV}\tau(U)\tau(V).
\tag{1}
\]
The implied constant also permits a fixed upper constant in the length of \(I\) and fixed comparison constants in \(m\asymp X\).

Set \(M=216UV\) and let \(m_0\in[0,M)\cap\mathbb Z\) be the CRT representative. Write \(m=m_0+M n\); the two quotient forms are
\[
L_1(n)=216V n+m_0/U,\qquad
L_2(n)=216U n+(m_0+24)/V.
\]
The phase values \(\alpha,\alpha+24\) are units mod 216. At a prime dividing the first slope but outside 216, one has \(p\mid V\) and \(m_0=-24\bmod p\), so the first intercept is nonzero mod \(p\); the analogous argument uses \(m_0+24=24\bmod p\) for the second slope. Thus both forms are primitive. If their coefficients are \((a_i,b_i)\), the resultant is \(a_1b_2-a_2b_1=216\cdot24\). The forms are distinct and the polynomial \(L_1L_2\) has discriminant \((216\cdot24)^2\). Both forms are root-free at 2 and 3. At a prime \(p\mid UV\) exactly one form has a simple root and at every other \(p\ge5\) both have distinct simple roots. There is no fixed prime divisor. The discriminant parameter of Corollary 3 is made from only the discriminant primes at which the product has a root, and is 1 here.

The least CRT representative matters because \(\|L_1L_2\|_\infty\ll UV\). A containing real interval of length comparable to \(H\) in the physical coordinate gives the affine quotient interval with \(x\asymp X/(UV)\) and \(y\asymp X^{2/3}/(UV)\); arbitrary endpoint ownership can be implemented by taking exactly the first and last allowable integers in the quotient coordinate. A shorter interval is bounded by the containing nonnegative sum, leaving the physical kernel and its two endpoints intact. There is no dropped error term per residue class.

Use Corollary 3 with degree \(g=2\), its height parameter \(\delta_{\rm NT}=1\), and \(\varepsilon_{\rm NT}=1/64<1/32\). Since \(UV\le X^{29/64}\), the two margins are
\[
x/\|L_1L_2\|_\infty\gg X^{3/32},\qquad
y/x^{1/4}\gg X^{59/768}.
\]
Also \(y<x\) eventually. The function \(f_2\) satisfies the theorem's growth hypotheses \(f_2(p^k)\le2^k\) and \(f_2(n)\ll_\eta n^\eta\) for every \(\eta>0\), by the divisor function bound. The required tiny power can therefore be fixed with the theorem parameters, independently of \(U,V\). All arguments of \(f_2\) are positive in the interval. This supplies a uniform bound for the actual quotient sum.

## 2. Euler cancellation removes the logarithm

Write \(\rho_p\) for the number of product roots and \(\rho_{i}(n)\) for the number of roots of \(L_i\bmod n\). By Corollary 3, the quotient sum is at most a constant times
\[
y\prod_{p\le x}(1-\rho_p/p)
  \prod_{i=1}^2\ \sum_{n\le x}\frac{f_2(n)\rho_i(n)}n .
\]
Bound each nonnegative sum by its Euler product over \(p\le x\). The local root number is 1 at every power of a prime coprime to its slope, and zero otherwise. Consequently the full Euler factors at \(p\ge5\) are
\[
\begin{array}{c|c}
p & \text{factor}\\ \hline
p\nmid UV,\ p\equiv1\ (4) &(1-2/p)(1-1/p)^{-4}\\
p\nmid UV,\ p\equiv3\ (4) &(1-2/p)(1-1/p^2)^{-2}\\
p\mid UV &(1-1/p)^{-1}.
\end{array}
\]
At 2 and 3 the factor is one. The forced split factor is at most the unforced split factor because \((1-1/p)^3\le1-2/p\) for \(p\ge5\). In the all-unforced product, the local logarithms are \(2/p+O(p^{-2})\) at split primes and \(-2/p+O(p^{-2})\) at inert primes. Their sums are bounded by the fixed-modulus reciprocal-prime asymptotic. Thus the whole product is \(O(1)\) with a constant independent of the forced primes. The split prime powers in \(U,V\) may occur to a higher exponent in the norms than forced; the inequality \(a+b+1\le(a+1)(b+1)\) at split \(p\) shows \(f_2(m)\le\tau(U)f_2(m/U)\) with the corresponding inequality for \(V\). This proves (1).

## 3. Same original Brun words and same-projection subtraction

The literal coupled double derivative for the two exterior negatives is the one already audited for the two-box slice. Writing \(j,k\) for their distinct lower boxes and \(L_r=-\partial_rU_j\), \(L_s=-\partial_sU_k\), it is
\[
\partial_{rs}W_v=
 L_r L_s\!\!\prod_{i\notin\{0,1,j,k\}}\!\!U_i
       (\lambda U_0U_1-V_0U_1-U_0V_1),
\quad
\lambda=1+\frac{\partial_rV_j}{L_r}
         +\frac{\partial_sV_k}{L_s}
         -\!\!\sum_{i\notin\{0,1,j,k\}}\!\!\frac{V_i}{U_i}.
\]
All lower-box factors sit at \(x_p=2/p\). This preserves the mixed correction and the original signed coefficients \(B_d=y(d)\partial_dW_v(x)\). Each additional distinct derivative in the two positive boxes divided by \(a_v\) is \(O(1)\): differentiate the three products, bound each absolute elementary sum by \(e^3\), and use \(a_v=(\prod U_i)(1-\sum V_i/U_i)\), \(U_i\ge e^{-5}\), and \(\sum V_i/U_i<1/20\). Summing the exact prefix directions first gives the factor \(\mathcal A_L\prod_{p\in L}(1-y_pD_p(M))\); its absolute upper bound is \(\mathcal A_L\ll1+\log p_0\ll1+\log\log\ell\) by split Mertens.

On the support of the original smoothed kernel the native fixed-\(m\) multiplicity is at most \(16 f_2(m)f_2(m+24)\). The kernel is nonnegative, at most one, and supported in a real interval \(I\) of length \(O_{C,\epsilon}(H)\) with \(m\asymp X\). For each negative prime the full normalizer envelope is \(3/p^2+(2/p)1_{p\mid m(m+24)}+1_{p^2\mid m(m+24)}\); for a positive prime the envelope is \(2/p+1_{p\mid m(m+24)}\). Applying (1) to all forced factors charges \(17/p^2\) and \(6/p\), respectively, including the two distinct roots and divisor extraction. The exact square terms remain. Every forced \(UV\le r^2s^2v^{20}\ll D^2\le X^{29/64}\).

Consequently the geometry costs
\[
\ll Ha_v \mathcal A_L
\left(\sum_{P<r\le2P}17/r^2\right)
\left(\sum_{Q<s\le2Q}17/s^2\right)
\prod_{q\in\mathcal B_0\cup\mathcal B_1}(1+6/q).
\]
This positive majorant permits deleting entire exterior choices after the exact prefix grouping. The final product is \(O(1)\) by split Mertens; the prime square sums are \(O(1/(P\log P))\) and \(O(1/(Q\log Q))\). This proves the claimed rate for the geometric contribution without changing the original kernel or its endpoints.

Each selected original word has both mandatory full negative directions, so its constant spectrum vanishes. The absolute spectral estimates from #3539 apply wordwise to the same selection. The other pieces have fixed power savings relative to \(H\), with the far margin \(1/384\), and \(a_v\gg(1+\log v)^{-10}\). These savings absorb the displayed reciprocal-polylogarithmic rate uniformly since \(P,Q\le\ell\). The lower frequency endpoint belongs to the middle and the upper one to the far segment. This yields the net discrete bound for all original real windows and both phases. The earlier tensor obstruction is geometric, while (1) bounds the integral of the signed-source envelope over any individual start. The remainder of the low pool is outside this selection.

## Exact control

Run python3 -I -B replay.py. The replay constructs actual determinant-24 matrices with exterior primes 13 and 17, both in the full negative normalizer state \(S=2\), with each of the two assignments of the squared norm factors, in both physical phases. It places them in a fractional-start real window and checks both literal endpoints. It compares the exact quotient lattice with the original phase lattice at fractional ends and at genuine endpoint atoms, checks prime-power root numbers, the fixed discriminant, the forced Euler factors, and the exact exponent margins. The finite scales validate these local identities, and section 3 gives the growing-support theorem.

