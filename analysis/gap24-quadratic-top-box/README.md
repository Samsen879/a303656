# Gap-24 quadratic top-box grouping

Frozen main is 21ca85cc4eb2058ea165ceedabeb60425532a54d. The inputs below are unmerged drafts at fixed heads. The two-variable comparison is independent of the pending two-form correlation argument.

- [#3539 original words and absolute spectral subtraction](https://github.com/Samsen879/a303656/blob/4013e990f32da8448badf6bc0c9c74fcaa89aec9/analysis/r10-04-negative-discrete-support-tail/README.md)
- [#3546 reduced-progression Shiu estimate](https://github.com/Samsen879/a303656/blob/9b8df23f62a2b172e35c97fa64afad0a18fb6490/analysis/gap24-polylog-negative-discrete-tail/README.md)
- [#3555 exact prefix and geometric kernel](https://github.com/Samsen879/a303656/blob/3aed8070832c5965667485c36eb87c009539628b/analysis/gap24-low-support-selected-projection/README.md)

## Scope and conclusion

Fix \(C>0\) and \(0<\epsilon\le1/100\). Let \(v=\lfloor X^{1/128}\rfloor\), \(D=v^{29}\), \(\ell=1+\operatorname{bitlength}(v)\), \(H=CX^{2/3}\), \(T=X/H\), and \(\delta=\epsilon/T\). Let \(L\) be the exact #3555 prefix, with \(P_L=\prod_{p\in L}p\le2(\ell-1)\). Keep the preceding singleton exterior-negative family
\[
Y=\ell(1+\operatorname{bitlength}(\ell)),\qquad
\mathcal R=\{r\ {\rm split}:Y\le r\le\lfloor\ell^6/2\rfloor\}.
\]
Keep every original direction on \(L\), the full negative direction at one \(r\in\mathcal R\), and zero, one, or two distinct exterior positive primes in any subset \(\mathcal V\) of split primes in \((v/2,v]\). All other coordinates are constant. This is an original word selection, since \(b\le P_Lr<\ell^7\) and \(ab\le P_Lrv^2\le D\) for large \(X\). The entire mod-\(216\) factor is retained. In the grouping, the constant choice is counted once per \(r\), and each unordered pair once.

For all sufficiently large real \(X\) and every real \(Z\in[X/3,X]\), separately for \(\alpha=73,181\bmod216\), the genuinely new, exact-two-positive family satisfies
\[
\bigl|\mathcal D_{\alpha,=2}(X,Z)\bigr|
\ll_{C,\epsilon}\frac{Ha_v}{\ell^2(1+\log\ell)}.
\]
Here \(\mathcal D\) is the net discrete contribution after combining all selected sources on each eigenspace. Its multiplier is the literal \(\widehat j_{\delta/4}(t)^4[b_{R(Z+H)}(t)-b_{R(Z)}(t)]\), with \(R(Y)=\operatorname{arcosh}(1+Y/12)\), on \(X^{1/6}<t<X^{3/8}\). Thus \(\mathcal D_{\alpha,\le2}=\mathcal D_{\alpha,\le1}+\mathcal D_{\alpha,=2}\) using the existing payment for \(\mathcal D_{\alpha,\le1}\).

The stronger pointwise comparison is geometric. After factoring out the fixed negative direction, the grouped quadratic factor is at least \(1/8\) on the entire subregion with all top incidences \(S\le1\). This holds for any number of \(S=1\) primes. Negativity of that factor requires a genuine top square incidence and its extra geometric cost is \(O_{C,\epsilon}(Ha_v/[v\ell(1+\log\ell)])\). This last rate is a geometric charge only.

## 1. Literal double specialization

Write \(x_p=2/p\), \(a_v=W_v(x)\), and \(F=-\partial_r W_v\) with all non-top variables evaluated at \(x\). Retain the original \(W_v=\prod U_i-\sum_i V_i\prod_{j\ne i}U_j\), with \(U_i\) the even truncation through \(K_i=12+2i\) and \(V_i=e_{K_i+1}\). For \(r\) in box \(j\ne0\), put
\[
L_r=-\partial_r U_j,\quad M_r=\partial_r V_j,\quad
P=\prod_{i\ne j,0}U_i,\quad
\lambda=1+M_r/L_r-\sum_{i\ne j,0}V_i/U_i .
\]
Then \(F=L_rP(\lambda U_0-V_0)\). The box index \(j\to\infty\) uniformly on \(\mathcal R\), since \(r\le\ell^6/2\). The pinned box bounds \(\sum_{p\ {\rm in\ box}\ i}x_p<3\), \(\prod_{p\ {\rm in\ box}\ i}(1-x_p)\ge e^{-5}\) give
\[
\sum_i V_i/U_i \le 150\sum_{i\ge0}\frac{3^{13+2i}}{(13+2i)!}<\frac1{20}.
\]
Also \(M_r\le3^{K_j}/K_j!\) and \(L_r\ge e^{-5}-3^{K_j}/K_j!\), so \(M_r/L_r\le1/100\) eventually. It follows that \(19/20\le\lambda\le101/100\), \(F/(L_rP)\ge(19/20)U_0(x)\), and \(c_r=F(x)/a_v\asymp1\) by dividing \(F\) and \(a_v\) by \(\prod_i U_i\). Since \(x_p\le2/\sqrt v\) in box zero, \(\log\prod_{p\ {\rm in\ box}\ 0}(1-x_p)\ge-3/(1-2/\sqrt v)\). Thus \(U_0(x)>1/21\) eventually.

Let \(F_i=F(x^{q_i=1})\) and \(F_{ij}=F(x^{q_i=q_j=1})\). In each formula below, \(e_k\) omits precisely the specialized variables. Telescoping the alternating truncation gives
\[
F_i/(L_rP)=(\lambda-1)e_{12}-e_{13},\qquad
F_{ij}/(L_rP)=(\lambda-2)e_{12}+(\lambda-1)e_{11}-e_{13}.
\]
The second identity uses \(U_0=e_{12}+e_{11}\) and \(V_0=e_{13}+2e_{12}+e_{11}\) under the double specialization. Set \(f=F(x)\), \(A_i=1-F_i/f\), and \(B_{ij}=1+(F_{ij}-F_i-F_j)/f\). With \(E_k=3^k/k!\), the exact defect bounds are
\[
|F_i/f|\le\frac{420}{19}\left(\frac{E_{12}}{20}+E_{13}\right)<\frac7{1000},
\quad
|F_{ij}/f|\le\frac{420}{19}\left(\frac{21E_{12}}{20}+\frac{E_{11}}{20}+E_{13}\right)<\frac{37}{1000}.
\]
In particular \(99/100<A_i<101/100\) and \(9/10<B_{ij}<11/10\).

## 2. Exact regrouping and positive factor outside squares

Set \(z_i=y_{q_i}k^+_{q_i}(M)\) and \(u_i=z_i/(1-x_{q_i})\). Multilinearity makes \(f A_i=-(1-x_{q_i})\partial_i F(x)\) and \(f B_{ij}=(1-x_{q_i})(1-x_{q_j})\partial_{ij}F(x)\). The polynomial
\[
\Gamma_r=1-\sum_i A_i u_i+\sum_{i<j}B_{ij}u_i u_j
\]
therefore uses the literal normalized derivatives, including the overflow, up through degree two. Let \(g_r=-y_rk_r^-(M)\). Factoring the exact prefix in \(W_v\) gives the actual normalized source
\[
\frac{\text{source}(M)}{a_v}
=\mathcal A_L\prod_{p\in L}(1-y_pD_p(M))
       \sum_{r\in\mathcal R}c_rg_r(M)\Gamma_r(M),
\qquad
\mathcal A_L=\prod_{p\in L}(1-2/p)^{-1}\ll1+\log\ell .
\]

The original positive kernel gives the exact normalized incidence variable
\[
u_i=\frac{q_i((q_i+1)S_{q_i}-4)}{(2q_i-1)(q_i-1)}.
\]
At \(S=0\), \(-3/q_i\le u_i<0\). At \(S=1\), \(0<u_i<1/2\). At \(S=2\), \(u_i=2q_i/(2q_i-1)\), and \(q_i^2\mid m(m+24)\). Let \(s=\sum_i(u_i)_+\) and \(\eta=\sum_i(-u_i)_+\ll1/\ell\). When all \(S\le1\), the quadratic sum on two positive variables is at least \(9(s^2-s/2)/20\), since \(\sum_i (u_i)_+^2\le s/2\). The mixed terms cost at most \(11s\eta/10\). The linear and quadratic terms involving only negative variables are nonnegative. For sufficiently large \(X\), \(11\eta/10\le1/500\), so
\[
\Gamma_r\ge1-\frac{1237}{1000}s+\frac9{20}s^2
\ge\frac{1349155}{9000000}>\frac18.
\]
There is no upper bound on the generic incidence count in this inequality. For a coarse absolute bound on all native supported matrices, \(|\Gamma_r|\ll1\) follows from \(m\asymp X\) and the \(O(1)\) primes above \(v/2\) that can divide \(m(m+24)\).

## 3. Geometry and same-projection accounting

The literal smoothed kernel is nonnegative and at most one. Its supporting \(m\)-interval lies in \(m\asymp X\) and has length \(O_{C,\epsilon}(H)\). This use of a support interval leaves both defining radii in the kernel. With \(f_2(n)=r_2(n)/4\), multiplicity per \(m\) is at most \(16f_2(m)f_2(m+24)\).

For relatively prime split forced factors \(U\mid m\), \(V\mid m+24\) with \(UV\le D^2\), the #3546 forced-factor Cauchy–Schwarz argument yields
\[
\sum_{\substack{m\in I,\ m\equiv\alpha\ (216)\\ U\mid m,\ V\mid m+24}}
 f_2(m)f_2(m+24)
 \ll_{C,\epsilon}
 \frac{H(1+\log X)}{UV}\tau(U)\tau(V).
\]
Indeed the two quotients lie in reduced progressions modulo \(216V\) and \(216U\), because both physical phase values and their translates by 24 are coprime to 216 and split primes do not divide 24. The #3546 Shiu parameters \(1/3,3/4\) have margins \(1/32,3/64\) on \(UV\le X^{29/64}\). Apply Shiu to the nonnegative multiplicative \(f_2^2\), with prime values \(4\) at split primes, \(0\) at inert primes, and \(1\) at 2. The split reciprocal-prime asymptotic gives logarithmic exponent \(4/2-1=1\); the prime-power and small-power conditions follow from the divisor bound. Forced-prime Euler deletions dominate the totient factors because \((p/(p-1))^{1/2}e^{-2/p}\le1\). The factors \(\tau(U)\tau(V)\) come from extracting the forced split factors. This uses a whole short progression estimate with no discarded endpoint term, and no averaging of start positions.

The full negative direction satisfies
\[
|g_r|\le 3/r^2+(2/r){\bf1}_{r\mid m(m+24)}+{\bf1}_{r^2\mid m(m+24)}.
\]
There are two disjoint roots at each prime power. The preceding progression bound assigns \(17/r^2\) to this full expansion, \(6/q^2\) to a required square at \(q\), and \(6/q\) to \(|z_q|\le2/q+{\bf1}_{q\mid m(m+24)}\). The largest forced product used is \(r^2v^2\). Using \(\sum_{r\in\mathcal R}1/r^2\ll1/(Y\log Y)\), \(\sum_{\mathcal V}q^{-1}\ll1/\ell\), and \(\sum_{\mathcal V}q^{-2}\ll1/(v\ell)\) gives the stated square-incidence charge, and an absolute geometric bound for the degree-two-only addition of
\[
\ll_{C,\epsilon}
 Ha_v\mathcal A_L(1+\log X)\frac1{Y\log Y}
 \sum_{q<q'\in\mathcal V}\frac1{qq'}
 \ll_{C,\epsilon}\frac{Ha_v}{\ell^2(1+\log\ell)}.
\]
For the lower bound on the pooled source, the only other negative source comes from \(g_r<0\). It is the inherited singleton type \(S_r=1\), with the bounded multiplier \(\Gamma_r\). The new two-positive payment above is independent of the previous one-positive budget.

Every word in the exact-two or pooled projections has the same mandatory negative \(r\), so the spectral constant term vanishes exactly. Apply the #3539 original-word absolute bounds for all other spectral pieces to those same word selections. The far margin relative to \(H\) is \(1/384\), and \(a_v\gg(1+\log v)^{-10}\) suffices. The lower frequency endpoint atom belongs to the middle segment and the upper one to the far segment. Subtracting those terms gives the open-band estimate stated above. The argument leaves other exterior patterns and the general low-pool bound open.

## Exact replay

Run python3 -I -B replay.py. The replay independently expands the original Brun polynomial, checks the two-variable specialization as a mixed finite difference, and evaluates the degree-one and degree-two selections on four actual determinant-24 matrices. It moves the matrices into a fractional-start real window without changing their residues. The squared incidence test shows that the \(1/8\) comparison needs its no-square hypothesis. The three-prime subalphabet tests finite identities; the proof above supplies the whole-dyad and every-real-start quantifiers.

