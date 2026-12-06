# Original-Brun continuous payment by exact local support

## Status and precise conclusion

This is the R8-04 proof of a new, explicitly specified part of the original
bounded real spectrum. The root and an independent analytic agent have audited
the vector-frame, norm-progression and centered-source arguments. Independent
finite replays use separate implementations. This is not a proof of the full
remaining one-sided band inequality.

Retain the original bins \(P_j\), cutoffs \(K_j=12+2j\), coefficients
\(\rho_v(r)\), local values

\[
y_p=\frac{p+1}{2p-1},\qquad c_p=1-y_p=\frac{p-2}{2p-1},
\qquad v=\lfloor X^{1/128}\rfloor.
\]

Write \(\mathcal P=\{p\le v:p\equiv1\pmod4\}\),
\(D_p=\mathbf1_{p\mid m(m+24)}\), and

\[
w_v=\sum_r\rho_v(r)y(r)\prod_{p\mid r}D_p,
\quad G_p=\frac{2(2p-1)}{p(p+1)},
\quad a_v=\sum_r\rho_v(r)y(r)G(r).
\tag{1}
\]

Here \(G_p\) is the exact determinant-24 finite-group density, so
\(y_pG_p=2/p\). Every sum over \(r\) is the original finite Brun sum.

On the common principal cover
\(Q=864\prod_{p\in\mathcal P}p\), let \(\mathcal E_d\) be the
orthogonal projector onto exact nontrivial local support \(d\), where
\(d\) is squarefree with prime factors in \(\mathcal P\). Its definition
is given below. Let \(\mathcal C_d\) be its continuous contribution in
the ORIGINAL band

\[
\mathcal B_X=\{t\in\mathbb R:X^{1/6}<|t|<X^{3/8}\}.
\]

For every \(R\ge1\), every fixed \(C>0\), each literal phase
\(\alpha=73,181\pmod{216}\), every sufficiently large real \(X\),
and every real \(X/3\le Z\le X\), put \(H=CX^{2/3}\). Then

\[
\boxed{
\left|\sum_{d\le R}\mathcal C_d(Z,H)\right|
\ll a_v\sqrt H\,R^2(1+\log R)^{27}
       [1+\log(2+RX/H)]^{17}.
}
\tag{2}
\]

The implied constant is absolute for the fixed determinant24; the final
large-\(X\) threshold may depend on \(C\). Both actual radii
\(\operatorname{arcosh}(1+Z/12)\) and
\(\operatorname{arcosh}(1+(Z+H)/12)\) are retained, with the same normalized
four-disk smoothing as the original R7 comparison.

Taking \(R=v^{21}\) gives

\[
\boxed{
\left|\sum_{d\le v^{21}}\mathcal C_d(Z,CX^{2/3})\right|
\ll_C a_v X^{127/192}(1+\log X)^{44}
=o(Ha_v).
}
\tag{3}
\]

This pays every continuous local-support sector involving at most twenty-one
split primes, and additional sectors whose prime product is at most
\(v^{21}\). The exact original polynomial has support \(r\le v^{29}\),
so sectors with \(d>v^{29}\) have zero original source. The only continuous
sectors left in this band have

\[
v^{21}<d\le v^{29}.
\tag{4}
\]

All cuspidal contributions in the original band remain unproved. No weighted
main term, physical-start average, or quotient \(K/X\) lattice estimate is
substituted for the original task.

## 1. Exact finite-group model and the native base216

For a split prime \(p\ge5\), the determinant-24 matrix quadric has
\(p(p^2-1)\) points. The original norm halves satisfy
\(m=u^2+v_0^2\), \(m+24=x^2+y^2\). The norm0 fiber has \(2p-1\)
points and each nonzero norm fiber has \(p-1\). The two disjoint cases
\(m=0,-24\) therefore give exactly
\(2(2p-1)(p-1)\) matrices, proving the value of \(G_p\) in (1).
Right multiplication by any determinant-24 HNF is a bijection at this prime.
Consequently the variables \(D_p\) are independent Bernoulli variables of
means \(G_p\) in the FINITE CRT average, independently of a prescribed
native base residue. This is not independence for physical integers or windows.

The parity and the two phases are already periodic modulo216. If an integral
source matrix changes by216 times an integral matrix, its norm halves change
by \(108r,108s\). Their squared sum changes by
\(216(ur+v_0s)+11664(r^2+s^2)\), a multiple of216. Thus the extra
2-primary fiber from216 to864 is an exact source-zero artifact after subtracting
its invariant part.

Let \(A_0\) average that extra2-primary deck factor. Let \(A_p\) average
the \(\mathrm{SL}_2(\mathbb F_p)\) deck factor, for each
\(p\in\mathcal P\). These are commuting self-adjoint orthogonal projections,
and commute with the Laplacian. Define

\[
P_d=A_0\prod_{p\nmid d}A_p,
\qquad
\mathcal E_d=A_0\prod_{p\mid d}(I-A_p)\prod_{p\nmid d}A_p.
\tag{5}
\]

The range of \(P_d\) is the isometric pullback from level \(N=216d\).
The \(\mathcal E_d\) are mutually orthogonal, sum to \(A_0\), and

\[
\mathcal E_d=\sum_{e\mid d}\mu(d/e)P_e.
\]

Each preserves the continuous and discrete spectral subspaces. One can see
this from spectral measures of the Laplacian, or from preservation of cusp
constant terms under deck isometries. Thus the exact continuous restriction
in (2) is legitimate. "Local support" is defined by (5); it is not an
unproved identification with an automorphic conductor convention.

### 1.1 Indexed original source and the physical factor2

Let \(\mathscr H_{24}\) be the sixty upper HNFs
\(H_0=\left(\begin{smallmatrix}a&b\\0&e\end{smallmatrix}\right)\),
\(ae=24\), \(0\le b<e\). Write \(\chi_\alpha(M)\) for the exact
native gate: both norm halves are integral, and their squared sum is
\(\alpha\pmod{216}\). It is0 when the parity test fails.
On \(\Lambda_Q\backslash\mathbb H\), the original indexed source measure is

\[
\mu_{Q,\alpha}=
\sum_{H_0\in\mathscr H_{24}}
\sum_{\rho\in\Lambda_Q\backslash G}
\chi_\alpha(\rho H_0)\,
 w_v\bigl(D_p(\rho H_0):p\in\mathcal P\bigr)
 \,\delta_{\rho H_0i}.
\tag{5a}
\]

All coefficients are well-defined on these cosets, because their residue
tests are periodic moduloQ. The sum is indexed by \((H_0,\rho)\); it is
NOT deduplicated when distinct indices give the same geometric point.
These multiplicities are the original matrix multiplicities.

The physical count has factor2 times its projective-kernel pairing with this
measure. Indeed every determinant24 matrix has its unique integral HNF and
an \(\mathrm{SL}_2(\mathbb Z)\) left factor, whereas passing toG identifies
the two distinct physical matrices \(M,-M\). The factor2 restores both.
Thus its original continuous spectral formula uses \(2\,dt/(4\pi)\).

Each deck average acts by permuting the indexed source summands. For a fixed
HNF, the induced operation on its coefficient function is exactly the finite
CRT conditional average. Hence applying \(\mathcal E_d\) to (5a) replaces
\(w_v\) by the expression in (6) at each index, without changing any
multiplicity. The continuous-band quantity \(\mathcal C_d\) is defined by
this actual projected source, the original band projector, and the SAME
radial multiplier \(h_{Z,H,\delta}\).

## 2. Exact centered source and its finite absolute norm

Applying (5) directly to the original multilinear polynomial gives

\[
\mathcal E_d w_v
=B_d\prod_{p\mid d}(D_p-G_p),
\qquad
B_d=\sum_{r:d\mid r}\rho_v(r)y(r)G(r/d).
\tag{6}
\]

This formula retains every original coefficient. It is a signed-zero identity:
if a monomial omits any prime of \(d\), that local centered projection kills
it. Bernoulli orthogonality also gives

\[
B_d\prod_{p\mid d}G_p(1-G_p)
=\mathbb E\left[w_v\prod_{p\mid d}(D_p-G_p)\right].
\]

Therefore, with the expectation taken only in the exact CRT model,

\[
\|\mathcal E_dw_v\|_1
=|B_d|\prod_{p\mid d}2G_p(1-G_p)
\le\mathbb E\left[|w_v|\prod_{p\mid d}2|D_p-G_p|\right].
\tag{7}
\]

We next bound this without replacing the original Brun sum by
\(\sum_r|\rho_v(r)y(r)|\).

### 2.1 Independent short proof of the positive box majorant

In box \(j\), put \(x_p=y_pD_p\),
\(Q_j=\prod_{p\in P_j}(1-x_p)\),
\(U_j=\sum_{r=0}^{K_j}(-1)^re_r(x)\), and
\(V_j=e_{K_j+1}(x)\). Bonferroni gives
\(U_j-V_j\le Q_j\le U_j\), with \(U_j,V_j\ge0\).
For the original full Brun expression
\(L=\prod U_j-\sum_jV_j\prod_{k\ne j}U_k\), one has

\[
|L|\le\prod_j(U_j+V_j)\le\prod_j(Q_j+2V_j).
\]

Let \(m_j=13+2j\). The coefficient of degree \(m_j\) in
\(\prod_p(1+3x_p)\) is \(3^{m_j}V_j\), so
\(2V_j\le2^{-m_j}\prod_p(1+3x_p)\). Define
\(b_p=1+3y_p\le3\), \(\eta_j=2^{-13-2j}\). Thus

\[
|w_v|\le
\prod_j\left[\prod_{p\in P_j}c_p^{D_p}
       +\eta_j\prod_{p\in P_j}b_p^{D_p}\right].
\tag{8}
\]

This is a direct independent derivation of the positive majorant needed here.

### 2.2 Uniform prime mass and the original positive mean

Rosser--Schoenfeld (1962), Corollary1, (3.6), gives
\(\pi(t)<1.25506t/\log t\), \(t>1\). Partial summation on
\((\sqrt B,B]\), together with \(2/3\le\log2\le25/36\), gives
\(\sum_{p\in P_j}2/p<3\) when \(B\ge8\). For \(5\le B<8\), the
only split prime is5; for \(B<5\), the box is empty. Thus

\[
\sum_{p\in P_j}\frac1p<\frac32
\tag{9}
\]

for every original box and every \(v\).

Let \(P(v)=\prod_{p\in\mathcal P}(1-2/p)\). At the formal values
\(x_p=2/p\), each box has \(Q_j\ge e^{-5}\),
\(U_j\ge Q_j\), and \(V_j\le3^{m_j}/m_j!\). Hence

\[
\sum_jV_j/U_j
<3^5\frac{3^{13}/13!}{1-9/(14\cdot15)}
=\frac{1594323}{24527360}<\frac12,
\]

and the ORIGINAL mean obeys

\[
a_v=\prod_jU_j(1-\sum_jV_j/U_j)\ge\tfrac12P(v)>0.
\tag{10}
\]

### 2.3 The two local centered ratios

For a retained prime \(p\mid d\), elementary rational simplification gives

\[
\frac{2\mathbb E[c_p^{D_p}|D_p-G_p|]}{1-2/p}
=\frac{12(p-1)^2}{p(p+1)^2}<\frac{12}p,
\]

\[
\frac{2\mathbb E[b_p^{D_p}|D_p-G_p|]}{1-2/p}
=\frac{4(p-1)(7p+1)}{p(p+1)^2}<\frac{28}p.
\tag{11}
\]

At an unretained prime the ordinary expectations are
\(\mathbb E[c_p^{D_p}]=1-2/p\) and
\(\mathbb E[b_p^{D_p}]=1+6/p\). For one activated box the outside-prime
ratio is at most

\[
\prod_{p\in P_j}\frac{1+6/p}{1-2/p}
\le\exp\left(\frac{40}3\sum_{p\in P_j}\frac1p\right)<e^{20}.
\]

Insert (8) in (7), divide by \(P(v)\), and use (11) at every retained
prime. Since \(\sum_j\eta_j=1/6144\), equations (9)--(10) yield

\[
\boxed{
\|\mathcal E_dw_v\|_1
\le C_0a_v\frac{28^{\omega(d)}}d,
\qquad C_0=2\exp(e^{20}/6144).
}
\tag{12}
\]

The constant is intentionally very large but absolute. It gives no practical
numerical onset. The original signed coefficients were centered before the
absolute bound; no coefficient-absolute-value sieve was introduced.

## 3. Uniform all-cusp CM continuous mass at principal levelN

The key analytic statement is uniform in \(N\ge3\): for \(z=i\) or any
of the sixty determinant24 HNF points \(H_0i\),

\[
\boxed{
\sum_{\mathfrak a}\int_T^{2T}
 |E_{\mathfrak a}(z,1/2+it)|^2dt
\ll \frac{T}{N}[1+\log(2+NT)]^{17},\qquad T\ge2.
}
\tag{13}
\]

The constant depends only on determinant24. The factor1/N is essential. Here all standard unit-width cusp
Eisenstein series of the principal group are included. The proof is specific
to these rational Gaussian CM points and does not assume a general congruence
extension of any level-one Eisenstein theorem.

### 3.1 Exact cusp formula and finite frame

Write \(z=(A+iB)/D\), with positive integers \(B,D\), and put
\(b=BD\). At \(i\), \(b=1\); at \(H_0i\), one may use
\((A,B,D)=(H_{12},H_{11},H_{22})\), so \(b=24\).
Every cusp of \(\Gamma(N)\) corresponds to a primitive vector
\(\mathbf v\pmod N\) up to sign. Its width isN. The oriented primitive-row
formula, Möbius inversion, and character orthogonality give exactly

\[
E_{\mathbf v}(z,s)
=\frac{(b/N)^s}{\varphi(N)}
 \sum_{\chi\bmod N}\frac{Z_{F_{\chi,\mathbf v}}(s)}{L(2s,\chi)}.
\tag{14}
\]

For clarity about the normalization in (14), the starting cusp sum is
\(N^{-s}(\Im z)^s\sum_{(c,d)=1,\ (c,d)\equiv\mathbf v(N)}|cz+d|^{-2s}\).
There is no factor1/2 when one fixes the oriented residue \(\mathbf v\):
its opposite is distinct for \(N\ge3\), and the two oriented sums are equal.
A common divisor of such a row is coprime toN. Möbius inversion therefore
inserts \(\sum_{(r,N)=1}\mu(r)r^{-2s}S_{r^{-1}\mathbf v}\), and unit
character orthogonality gives \(\varphi(N)^{-1}\sum_\chi
Z_{\chi,\mathbf v}/L(2s,\chi)\). The numerator uses \(\chi(u)\), not
its conjugate, after substituting \(u=r^{-1}\). Finally the Gaussian map
below changes \((\Im z)^s|cz+d|^{-2s}\) to
\(b^s|\alpha|^{-2s}\). These steps prove (14) first in absolute
convergence, then by meromorphic continuation.

The codec is \(\alpha=(Ac+Dd)+iBc\), with period \(M=bN\). Its image
lattice has indexb. Each fixed residue \((c,d)\pmod N\) contributes
exactlyb Gaussian residues moduloM. The mask \(F_{\chi,\mathbf v}\) is
\(\chi(u)\) on the residues corresponding to \((c,d)\equiv u\mathbf v\)
for a unit \(u\), and0 elsewhere.

Partition primitive vectors moduloN into unit lines \(\ell\), and choose
one \(\mathbf v_\ell\) per line. The functions
\(F_{\chi,\ell}\), for all lines and all characters, are orthogonal in
\(\ell^2((\mathbb Z/M\mathbb Z)^2)\), each of squared norm
\(b\varphi(N)\). Distinct lines have disjoint supports; within one line,
this is precisely finite character orthogonality, withb copies of each unit.
The normalized Gaussian Fourier transform \(F\mapsto F^\#=\widehat F/M\)
is unitary, so its transformed family has the same orthogonality and norms.

Let \(r_n\) count Gaussian norm-n vectors in each residue moduloM. Bessel's
inequality yields, for both the original and transformed family,

\[
\sum_{\ell,\chi}|a_{F_{\chi,\ell}}(n)|^2
\le b\varphi(N)\|r_n\|_2^2
\le b\varphi(N)r_2(n)^2
\le16b\varphi(N)\tau(n)^2.
\tag{15}
\]

Odd characters have zero radial series. Rescaling the cusp vector by a unit
multiplies the \(\chi\)-numerator by \(\chi(u)^{-1}\). Exact character
Parseval over the \(\varphi(N)/2\) cusps in a unit line therefore gives

\[
\sum_{\mathfrak a}|E_{\mathfrak a}(z,s)|^2
=\frac{b}{2N\varphi(N)}
 \sum_{\ell,\ \chi\text{ even}}
 \left|\frac{Z_{F_{\chi,\ell}}(s)}{L(2s,\chi)}\right|^2,
\qquad\Re s=\tfrac12.
\tag{16}
\]

It is essential to take this exact Parseval identity before any characterwise
Cauchy--Schwarz inequality. Otherwise an unnecessary level factor would remain.

### 3.2 Vector Gaussian AFE with the actual integer-norm spacing

For any periodic mask, Poisson gives

\[
(M/\pi)^s\Gamma(s)Z_F(s)
=(M/\pi)^{1-s}\Gamma(1-s)Z_{F^\#}(1-s).
\]

Insert \(G(u)=e^{u^2}\). The resulting exact smooth approximate functional
equation has the two numerator families and weights

\[
V_s(n)=\frac1{2\pi i}\int_{(2)}
\frac{e^{u^2}}u\frac{\Gamma(s+u)}{\Gamma(s)}
\left(\frac{M}{\pi n}\right)^u du.
\]

More explicitly the two sums are
\(\sum_n a_F(n)n^{-s}V_s(n)\) and
\(X_M(s)\sum_n a_{F^\#}(n)n^{s-1}V_{1-s}(n)\), with
\(X_M(s)=(M/\pi)^{1-2s}\Gamma(1-s)/\Gamma(s)\). The subtracted pole
term is

\[
[(M/\pi)^s\Gamma(s)]^{-1}
\left[\frac{F^\#(0)e^{(1-s)^2}}{1-s}
     +\frac{F(0)e^{s^2}}s\right].
\]

The dual multiplier has modulus1 on the critical line. Completed poles at0,1
contribute Gaussian-small residues. Their squared family norm is
\(O(b\varphi(N)M^{-1}e^{-T^2/2})\), by the frame bound applied to the
coordinate vector at0.

The crucial additional arithmetic fact is

\[
r_n(\beta)\ne0\quad\Longrightarrow\quad n\equiv|\beta|^2\pmod M.
\tag{17a}
\]

Thus each coordinate of the FULL residue vector has integer-norm frequencies
spaced byM. Before integrating, apply finite-frame Bessel to each weighted
Dirichlet polynomial. If \(A_0=b\varphi(N)\), it gives

\[
\sum_{\ell,\chi}\left|\sum_n a_{F_{\chi,\ell}}(n)c_n\right|^2
\le A_0\sum_{\beta\bmod M}
       \left|\sum_n r_n(\beta)c_n\right|^2.
\tag{17b}
\]

The SAME inequality holds for the Fourier-transformed family, with the SAME
full residue vectors \(r_n\), because the finite Fourier transform is unitary.
We do not claim that Fourier-mixed residue coordinates themselves retain a
single arithmetic progression. The transformed FRAME acts on the unchanged
raw residue vector, whose coordinates do retain (17a).
One must apply this pointwise frame bound before the spectral mean value.
Bounding only the norms of individual coefficient vectors would lose the
spacing information and an unnecessary factorM.

For a polynomial whose nonzero coefficients lie in one residue moduloM,
the elementary mean-value inequality is

\[
\int_A^{A+T}\left|\sum_{n\le L}c_nn^{-it}\right|^2dt
\le[T+4(L/M)(1+\log L)]\sum_{n\le L}|c_n|^2.
\tag{17c}
\]

Indeed, integrate each off-diagonal exponential, use
\(1/\log(n/m)\le L/(n-m)\), and note that the positive differences are
multiples ofM. The resulting harmonic sum is at most
\((L/M)(1+\log L)\). The inequality is uniform in the starting pointA.
Summing (17c) over the residue coordinates is legitimate and retains this
improvement.

Set \(L_0=\lceil2MT\rceil\). For the integers \(n\le L_0\), move the
weight line to \(\sigma=1/\log(2MT)\). Uniform Stirling gives the integrable
majorant

\[
C(MT)^\sigma
\frac{(1+|u_2|)^2e^{-u_2^2+\pi|u_2|/2}}
     {\sqrt{\sigma^2+u_2^2}}.
\]

This includes \(u_2\approx-t\). Its integral is
\(O(1+\log\log(2MT))\), while \((MT)^\sigma\le e\).
Use (17b)--(17c),
\(\sum_\beta r_n(\beta)^2\le r_2(n)^2\le16\tau(n)^2\), and
\(\sum_{n\le L}\tau(n)^2/n\le(1+\log L)^4\).
Since \(L_0/M\asymp T\), the low part has squared family norm

\[
O\!\left(A_0T\log^5(2MT)[1+\log\log(2MT)]^2\right).
\]

For every block \(L<n\le2L\), \(L\ge L_0\), use the line \(\Re u=2\).
The coefficient square sum is \(O(L^{-4}(1+\log L)^3)\), and (17c) has
mean factor \(O((L/M)(1+\log L))\). Thus the block's family norm is

\[
O\!\left(A_0^{1/2}M^{-1/2}(MT)^2L^{-3/2}(1+\log L)^2\right).
\]

Summing its dyadic decay starting at \(L_0\asymp MT\) gives
\(O((A_0T)^{1/2}\log^2(2MT))\). Apply the same argument to the dual
family; its finite-frame norm is unchanged. Consequently

\[
\boxed{
\sum_{\ell,\chi}\int_T^{2T}|Z_{F_{\chi,\ell}}(1/2+it)|^2dt
\ll b\varphi(N)T[1+\log(2MT)]^7.
}
\tag{17}
\]

Every constant is uniform inN andM. The removed factorM is justified by the
exact integer-norm congruence (17a), including for the full residue vector used
in the dual family. No average of the physical starting point has entered.

### 3.3 A uniform fifth logarithmic reciprocal bound

For all characters moduloN and \(|u|\ge2\),

\[
|L(1+iu,\chi)|^{-1}\ll[1+\log(N(|u|+3))]^5.
\tag{18}
\]

Use McCurley's all-modulus zero-free theorem for the product of all characters
moduloN, J. Number Theory19 (1984), DOI10.1016/0022-314X(84)90089-1,
also stated as Theorem2.2 in Kadiri's paper. It permits at most one simple REAL
zero in \(\sigma\ge1-[9.645908801\log\max(N,N|t|,10)]^{-1}\).
Put \(U=N(|u|+3)\), \(r=1/(100\log U)\), and center a disk at
\(1+r+iu\), with outer radius2r. This disk lies in the zero-free region
and is disjoint from the real axis. The Euler branch of \(\log L\) at the
center has magnitude at most \(\log\log U+O(1)\).

For all characters, including principal and imprimitive ones,
\(\sum_{n\le x}\chi(n)=\delta_\chi x+O(N)\), with
\(\delta_\chi=0\) except for the principal character. Partial summation
at \(Y=\lceil U\rceil\) gives, throughout the disk,

\[
L(s,\chi)=\sum_{n\le Y}\chi(n)n^{-s}
+\frac{\delta_\chi Y^{1-s}}{s-1}
+O(N(1+|s|)Y^{-\Re s})=O(\log U).
\]

The middle term is harmless at this nonzero height. Thus
\(\max\Re\log L\le\log\log U+O(1)\). Borel--Carathéodory with the
inner radiusr and outer radius2r gives
\(|\log L(1+iu,\chi)|\le5\log\log U+O(1)\), proving (18), with an
absolute constant. No exceptional-real-zero assumption is required.

Combine (16)--(18), noting \(M=bN\). The factor
\((b/(2N\varphi(N)))\,b\varphi(N)=b^2/(2N)\) retains the gain1/N.
This proves the uniform all-cusp estimate (13).

## 4. Covariance moves every large source matrix into the cusp label

The principal group \(\Gamma(N)\) is normal in \(G\), and all cusp
widths areN. For \(\rho\in G\), the standard scaling matrices for
\(\mathfrak a\) and \(\rho^{-1}\mathfrak a\) differ, after the group
conjugation, only by a translation at the unit-width cusp. Such a translation
does not change the imaginary part in the Eisenstein definition. Thus

\[
E_{\mathfrak a}(\rho z,s)
=E_{\rho^{-1}\mathfrak a}(z,s).
\tag{19}
\]

In particular (13) applies to \(\rho H_0i\) with the SAME level-independent
constant, because the sum over cusps is merely permuted. This is why no large
coordinate or representative-height loss is present in the final theorem.
Cauchy--Schwarz in both the cusp index and spectral variable gives

\[
\int_{T\le|t|<2T}
\left|\sum_{\mathfrak a} E_{\mathfrak a}(i,1/2+it)
 \overline{E_{\mathfrak a}(\rho H_0i,1/2+it)}\right|dt
\ll \frac{T}{N}[1+\log(2+NT)]^{17}.
\tag{20}
\]

## 5. The actual projected source and original endpoints

### 5.1 Exact source-operator interface and pullback normalization

Let \(N=216d\), \(I_N=[G:\Lambda_N]\le N^3\), and
\(J=[\Lambda_N:\Lambda_Q]\). Put
\(w_{v,d}=B_d\prod_{p\mid d}(D_p-G_p)\), as in (6). This coefficient,
together with the native gate, is periodic moduloN. Define the lower-level
indexed source, retaining all its multiplicities, by

\[
\mu_{N,\alpha,d}=
\sum_{H_0\in\mathscr H_{24}}
\sum_{\rho\in\Lambda_N\backslash G}
\chi_\alpha(\rho H_0)w_{v,d}(\rho H_0)\,
\delta_{\rho H_0i}.
\tag{21a}
\]

Let \(U:L^2(\Lambda_N\backslash\mathbb H)\to
L^2(\Lambda_Q\backslash\mathbb H)\) be the normalized pullback,
\(Uf=f\circ\pi/\sqrt J\). The exact distribution identities are

\[
U^*(\mathcal E_d\mu_{Q,\alpha})=\sqrt J\,\mu_{N,\alpha,d},
\qquad U^*\delta_i=\delta_i/\sqrt J.
\tag{21b}
\]

To verify the first identity, test it against a smooth functionf on levelN.
Each \((H_0,\rho)\) base index has exactlyJ common-cover coset indices,
all with the same coefficient; each contributes \(f(\rho H_0i)/\sqrt J\).
Their sum is \(\sqrt J\) times the lower-level indexed source. This remains
true even when distinct indices give coinciding geometric points. The second
identity is immediate by evaluatingUf at i.

The Laplacian, its continuous part, and the band multiplier commute with this
isometry. The two factors in (21b) cancel. The centered source is already in
the exact-support range, so its continuous trace on levelN is exactly

\[
\mathcal C_d(Z,H)=\frac1{2\pi}\sum_{\mathfrak a}
\int_{\mathcal B_X}h_{Z,H,\delta}(t)E^N_{\mathfrak a}(i,s)
\overline{\sum_{H_0,\rho}
 \chi_\alpha(\rho H_0)w_{v,d}(\rho H_0)
 E^N_{\mathfrak a}(\rho H_0i,s)}\,dt,
\quad s=\tfrac12+it.
\tag{21c}
\]

The factor \(1/(2\pi)\) is exactly the unchanged physical factor2 times
the standard continuous measure \(1/(4\pi)\). There is no extra division
byI_N orJ in (21c), and no additional Möbius triangle inequality.

CRT and (12) bound the total absolute coefficient mass in (21a) by

\[
60I_N\|\mathcal E_dw_v\|_1
\ll a_v28^{\omega(d)}d^2.
\tag{21}
\]

The native gate can only reduce this absolute sum. Its phase and parity depend
only on the216 component, independently of the split-prime Bernoulli factors;
each HNF acts invertibly at every split prime. This explains the use of the
same normalized finite norm in (21), including all multiplicities.

### 5.2 The unchanged real endpoints

Use the SAME two real endpoints and the SAME normalized smoothing. Its real
multiplier satisfies

\[
|h_{Z,H,\delta}(t)|\ll
\min\{HX^{-1/2}|t|^{-1/2},\ X^{1/2}|t|^{-3/2}\},
\qquad |t|\ge1,
\tag{22}
\]

because \(|\widehat f_\delta(t)|\le1\). This bound follows from the exact
derivative of the disk transform for the first entry and the disk transform
at both endpoints for the second. It is uniform over all allowed real starts.
Combining (20)--(22), and summing dyads below and above \(T_*=X/H\), gives

\[
|\mathcal C_d(Z,H)|
\ll a_v28^{\omega(d)}d\sqrt H
       [1+\log(2+dX/H)]^{17}.
\tag{23}
\]

The upper-tail geometric decay absorbs every power of the dyadic logarithm.
Restriction to the original bounded band can only reduce this absolute bound.

## 6. Sum the exact supports and identify the new residual gate

For squarefree \(d\), \(28^{\omega(d)}=\tau_{28}(d)\). For arbitrary
integers it is at most \(\tau_{28}(d)\). Counting the last variable in the
28-fold divisor sum gives the elementary estimate

\[
\sum_{n\le R}\tau_{28}(n)\le R(1+\log R)^{27}.
\]

Multiply by \(d\le R\) and sum (23). This proves (2).
At \(R=v^{21}\), the exponent calculation is exact:

\[
\sqrt H\,v^{42}\le C^{1/2}X^{1/3+42/128}
=C^{1/2}X^{127/192},
\qquad \frac23-\frac{127}{192}=\frac1{192}>0.
\]

The parameterR statement also makes the analytic threshold explicit. For any
fixed \(\kappa<64/3\), taking \(R=v^\kappa\) gives relative error
\(O_C(X^{\kappa/64-1/3}(1+\log X)^{44})=o(1)\). At the boundary, the
larger choice

\[
R=\left\lfloor\frac{X^{1/6}}{(1+\log X)^{23}}\right\rfloor
\]

gives \(O_C(Ha_v/(1+\log X)^2)\). It eventually exceeds \(v^{21}\).
The integral power21 is used in the main statement because it directly pays
all sectors with at most twenty-one split-prime factors. Substituting the full
support cutoff \(v^{29}\) into this SAME absolute estimate would instead
cost a relative \(X^{23/192}\) times logarithms. That observation is a
limitation of the proven estimate, not a lower bound or an actual negative
spectral-window counterexample.

Finally, an original Brun monomial chooses at most \(12+2j\) primes in each
box, with at most one box contributing one additional prime. Hence its prime
product is at most

\[
v^{\sum_{j\ge0}(12+2j)2^{-j}+1}=v^{29}.
\]

Equation (6) is therefore zero whenever \(d>v^{29}\), proving (4).
The remaining continuous band and the entire cuspidal band are not estimated
by this argument.

The actual constant spectral mode is still exactly \((8/27)Ha_v\) for
each phase. Its factor follows from the native HNF density sum32/108, the
physical factor2, the level-one area \(\pi/3\), and the exact annular area
\(\pi H/6\). Thus the constant mode plus the paid component (3) is

\[
\left(\frac8{27}+O_C(X^{-1/192}(1+\log X)^{44})\right)Ha_v>0
\]

in EVERY original real window onceX is sufficiently large. This is a net
positive partial trace with the unchanged coefficients and endpoints. A proof
of the original full lower bound still requires the same-quantifier one-sided
control on the explicitly smaller residual space in (4), together with the
unpaid cuspidal band. No such residual inequality is claimed here.

## Sources and replay boundary

- Rosser--Schoenfeld, *Approximate formulas for some functions of prime
  numbers*, Illinois J. Math.6 (1962), Corollary1 (3.6), printedp69:
  <https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-6/issue-1/Approximate-formulas-for-some-functions-of-prime-numbers/10.1215/ijm/1255631807.pdf>
  The original-paper scan is also indexed at
  <https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf>.
- McCurley, *Explicit zero-free regions for Dirichlet L-functions*,
  J. Number Theory19 (1984), 7--32, all-modulus product theorem:
  <https://doi.org/10.1016/0022-314X(84)90089-1>. Its primary abstract was
  retrieved and its all-modulus statement was checked against Kadiri's
  explicitly inspected Theorem2.2. This use is not restricted to400000.
- Kadiri, *Explicit zero-free regions for Dirichlet L-functions*, Theorem2.2
  reproduces the all-modulus product zero-free theorem used in (18):
  <https://www.cs.uleth.ca/~kadiri/articles/explicit_zerofree_regions_for_dirichlet_l_functions.pdf>.
- The exact periodic Poisson equation, oriented cusp formula, character
  normalization, Gaussian approximate functional equation and elementary
  mean-value argument were derived and independently audited in this task.
  Companion records are `FIXED_LEVEL_CONTINUOUS_EXTENSION.md` and the
  independent agent's `epstein/LOG17_FIXED_CM_CONTINUOUS.md`.
- Exact scripts check the original arithmetic coefficients, local centered
  ratios, finite projector algebra and finite frame. They are not substitutes
  for the analytic proofs above. Original physical positive/negative controls
  are recorded separately in the root delivery, not inferred from a spectral
  mean-square calculation.

## Independent final audit records

The separate analytic proof is recorded by the independent agent in
`work/independent_gate/epstein/RESIDUE_PROGRESSION_AUDIT.md`, preceded by
`VECTOR_FRAME_CENTERED_AUDIT.md`. Its independent exact replay is
`replay_vector_frame_and_centering.py`, with full primal and dual Gram matrices
over the cyclotomic field of twentieth roots, actual level216 cusp counts,
all sixty HNF codecs, and centered original-Brun checks atv216. The present
agent's independent arithmetic implementation is `replay_local_support.py`,
with its saved `local_support_receipt.json`. These are separate code paths.
