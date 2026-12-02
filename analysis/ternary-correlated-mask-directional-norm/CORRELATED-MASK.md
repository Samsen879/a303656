# Joint residue masks on the hard ternary slab

Keep the scales of the [second-moment incidence theorem](https://github.com/Samsen879/a303656/pull/2734):
\[
 P=5^k,\quad X=P^{80},\quad n=T=P^{64},\quad q=P^{32},\quad
 m=2(P^{30}+1),\quad B=P^{57},\quad H=T/m,\quad L=B/m,\quad u=\sqrt q.
\]
Use \(\sigma=(1,1,-1)\), integer intervals \(I_i\) of length at most \(T\), and \(J=(0,B]\cap\mathbb Z\), with either endpoint free to change inclusivity. Let \(F(x_1,x_2,x_3)\) be a signed complex array with \(|F|\le1\), including the earlier product case. The original signed quantity here is
\[
 S_F(J)=\sum_{x_i\in I_i,\ \sigma\cdot x\in J} F(x).
\]
The theorem concerns this synthetic ternary selector.

## Joint input and mixed norms

For a simultaneous shift difference \(mh\), write \(A\) for its nonzero coordinates and \(d=|A|\). Fix the inactive coordinates \(z\). On the literal midpoint intervals assume the actual correlation \(F(x+mh/2)\overline{F(x-mh/2)}\) has the joint expansion
\[
 n^{-d}\sum_{a\in(\mathbb Z/n)^A} c_{h,z}(a)\,
 e\left(\sum_{i\in A}(a_i/n+\gamma_i(h,z))x_i\right),
 \qquad |c_{h,z}(a)|\le n^{d/2}u^d .
 \tag{1}
\]
Write each motion as \(\gamma_i^0+\kappa_i(h,z)/n+\varepsilon_i(h,z)\), with \(\gamma_i^0\) fixed over the displacements at this \(A,z\), \(\kappa_i\) an integer, and \(|\varepsilon_i|\le1/(2n)\). The physical labels are \(b_i=a_i+\kappa_i\bmod n\). An arbitrary joint set \(R_{A,z}(h)\subset G^A\), \(G=\mathbb Z/q\), must contain the tuples \(b\bmod q\) of all nonzero coefficients. It can depend on all of \(h\) and on \(z\).

Use the actual thin displacement support \(\mathcal S_A\), with \(0<|h_i|\ll H\) and \(|\sum_{i\in A}\sigma_i h_i|\ll L\). Define
\[
 C_A(b)=\frac{\#\{h\in\mathcal S_A:b\in R_{A,z}(h)\}}{(H/q)^{d-1}},
 \qquad
 D_p(C_A)=\max_{v\in G^A}
   \left(\frac1q\sum_{r\in G}|C_A(v+r\sigma_A)|^p\right)^{1/p}.
 \tag{2}
\]
Bounds for these quantities are uniform in \(z\). The base outside the thin slab never enters the count. Put \(Q_0=qB/n\). For \(d=2,3\) set
\[
 \mathcal N_A=\min\{D_1(C_A),\,Q_0^{-1/2}D_2(C_A)\}.
\]
An explicit sufficient condition for
\[
 |S_F(J)|\ll_\epsilon X^\epsilon T^{7/4}\sqrt B
       \asymp X^{-1/160+\epsilon}(mn)^{3/2}
 \tag{3}
\]
is
\[
 \mathcal N_{\{1,2,3\}}\ll X^{9/40},\qquad
 \mathcal N_A\ll X^{1/20}\ \ (d=2),\qquad
 D_2(C_A)\ll X^{1/32}\ \ (d=1).
 \tag{4}
\]
Subpower slack is allowed. The next example satisfies (4) while failing the coordinatewise occupancy hypothesis.

## Folded Hölder estimate

For the hard kernels use \(E_D(t)=\min(CD,\|t\|^{-1})\), finite at zero. The inequality \(E_D(t+v)\le (1+CD\|v\|)E_D(t)\) permits replacing each rounding remainder by zero in the bound, since \(D\ll T\). This follows from the triangle inequality for circle distance applied to the reciprocal of \(E_D\). The hard selector is kept exact before this bound.

Sum first over the displacement at fixed full physical mode. Formula (2) gives the following normalized majorant in \(d=2,3\), with the factor \(n^{d/2}\) reserved for the signed application:
\[
 \mathfrak M_A\ll
 \frac{u^d}{q^{d-1}L}\int_{\mathbb R/\mathbb Z}E_B(\theta)\,A_C(\theta)\,d\theta,\qquad
 A_C(\theta)=\frac1{n^d}\sum_{b\in(\mathbb Z/n)^A}
 C_A(b\bmod q)\prod_{i\in A} E_T(\sigma_i\theta+b_i/n+\gamma_i^0).
 \tag{5}
\]
Here and below \(E_B\) can be padded by an absolute constant to include both closed endpoints.

The function \(A_C\) has period \(q/n\). Write \(\theta=(r+t)/n\) on one period, \(r\in G,\ 0\le t<1\), and let
\[
 w_{i,t}(v_i)=\frac1n\sum_{j=0}^{n/q-1}
 E_T((v_i+jq+\sigma_i t)/n+\gamma_i^0).
\]
Direct substitution of \(v=b+\sigma_A r\bmod q\) gives the exact expression
\[
 A_C((r+t)/n)=\sum_{v\in G^A} C_A(v-r\sigma_A)\prod_i w_{i,t}(v_i).
 \tag{6}
\]
At every \(t\), \(\sum_{v_i}w_{i,t}(v_i)\ll\Lambda=1+\log(2T)\) by the nearest point and the harmonic sum. Minkowski in \(r\) with normalized counting measure gives \(\|A_C((r+t)/n)\|_{\ell^p_r}\ll\Lambda^d D_p(C_A)\), for \(p=1,2\).

The folded weight, also with normalized counting measure in \(r\), is
\[
 W_t(r)=\frac qn\sum_{\ell=0}^{n/q-1}E_B((r+t)/n+\ell q/n).
\]
The nearest point and harmonic sum give
\[
 W_t(r)\ll q\min\{B/n,\,d(r+t,q\mathbb Z)^{-1}\}+\Lambda.
\]
The value at distance zero uses \(B/n\). Distances have \(O(1)\) multiplicity in each unit interval. Splitting the sum of squares at \(n/B\) gives \(\|W_t\|_{\ell^2_r}\ll \sqrt{Q_0}+\Lambda\), and \(\|W_t\|_{\ell^\infty_r}\ll Q_0+\Lambda\). The integral in (5) equals \(\int_0^1 q^{-1}\sum_r W_t(r)A_C((r+t)/n)\,dt\). Hölder with \((p,p')=(1,\infty),(2,2)\) now proves
\[
 \mathfrak M_A\ll \Lambda^d\frac{u^d}{q^{d-1}L}
       \min\{(Q_0+\Lambda)D_1(C_A),\,(\sqrt{Q_0}+\Lambda)D_2(C_A)\}.
 \tag{7}
\]
At these scales \(Q_0=P^{25}\), so (7) is \(O(\Lambda^d u^d\mathcal N_A/(q^{d-2}H))\). The use of diagonal lines accounts for the single selector frequency and does not assume a product mask.

On an axis, the active interval after fixing the inactive entries has length \(O(B)\). The majorant is
\[
 \frac uL\sum_{b\in G} C_A(b)\,\frac1n
        \sum_{\ell=0}^{n/q-1}E_B((b+\ell q)/n+\gamma_i^0).
\]
The same squared-sum calculation, now with arbitrary fixed offset \(\gamma_i^0\), bounds the sum of squares of the inner normalized weights by \(O(B/n+\Lambda^2/q)=O(B/n)\). Thus Cauchy bounds the axis by \(O(q D_2(C_A)/\sqrt{HL})\).

To complete the signed application, use identical simultaneous shifts \(0\le mh_i\le cT,\ |\sigma\cdot mh|\le cB\) for a small fixed \(c>0\). Their count is \(\asymp H^2L\) from the two thick coordinates and the thin interval. Their translated support union has \(O(T^2B)\) points, and a difference has multiplicity at most the number of shifts. For an integer midpoint \(x\), the correlation occurs precisely on
\[
 x_i\in (I_i+mh_i/2)\cap(I_i-mh_i/2),\qquad
 \sigma\cdot x\in(J+s/2)\cap(J-s/2),\qquad s=\sigma\cdot mh.
 \tag{8}
\]
Evenness of \(m\) makes both endpoint shifts integral. For each \(A,z,h\), insert the exact interval Fourier selector using \(e(\theta(\sigma\cdot x-j))\), with \(j\) in the literal intersection. Only then apply (5) or the axis bound. Averaging the shifts and applying Cauchy gives the same support multiplier \(T^2B\) and a normalized active factor \(m^{3-d}T^{d/2}\mathfrak M_A\). After division of the bracket by \(T^{3/2}\), the zero displacement, axes, pairs and triple cost respectively
\[
 O(X^{-3/40}),\quad
 O(X^{-1/32} D_2(C_A)),\quad
 O(\Lambda^2 X^{-1/20}\mathcal N_A),\quad
 O(\Lambda^3 X^{-9/40}\mathcal N_A).
\]
This proves (3)–(4). The bound includes all four choices of endpoint inclusivity. Changing either choice merely adds or subtracts its exact weighted lattice atom on that literal level.

## Strict signed example

For a product incidence \(C_A(b)\ll\prod_{i\in A}k_i(b_i)\), Hölder on each diagonal yields \(D_1(C_A)\ll\prod_i\|k_i\|_{\ell^d(G,\mathrm{avg})}\). Thus the earlier second-moment hypothesis implies (4), by \(\|k_i\|_3\le q^{1/6}\|k_i\|_2\). On a singleton the axis count is bounded by a constant times the earlier \(\|k_i\|_2\).

To see strict improvement with genuine correlations, use the symmetric matrix
\[
 M=\begin{pmatrix}2&1&0\\1&2&0\\0&0&1\end{pmatrix},\qquad
 F(x)=n^{-3/8}\,e\left(\frac{x^\top M x}{2mn}
                          +\frac{\sum_i x_i^2}{200T^2}\right).
\]
Its midpoint correlation is \(n^{-3/4}e(h^\top M x/n+mh\cdot x/(100T^2))\). Starting with \(a_A=h_A\bmod n\), relabel by \(((M-I)h)_A\) and retain the nonzero small remainder on each active coordinate. The inactive terms contribute a frequency-independent unit factor. For \(d\) active variables the sole complete coefficient has size \(n^{d-3/4}\le n^{d/2}u^d\), so (1) holds. Each principal submatrix \(M_{A,A}\) is invertible modulo \(q\), so \(b_A\) determines the entire \(h_A\bmod q\) jointly. Thick/thin counting gives \(C_A=O(1)\) on every active set. 

In the fully active physical slab every pair \(h_1,h_2\bmod q\) occurs, by taking positive thick representatives and \(h_3=h_1+h_2\). In the first projected relation \(b_1=2h_1+h_2\bmod q\), every \(h_1\bmod q\) is therefore compatible with every \(b_1\bmod q\). The same holds in the second projected relation. Coordinatewise inverse occupancies in those two projections are \(q\), whereas the genuine joint inverse residue multiplicity is one. This signed example satisfies the mixed bound by a power even though the product of projected second moments exceeds the previous budget.

## Countercontrol for a flat ambient second moment

The direction in (2) is necessary for a criterion that only tracks a global second moment. Let \(R=\lfloor n/(100B)\rfloor\) and \(U=\lfloor q^{3/2}/\sqrt R\rfloor\). Use \(R\) centers \(b^{(t)}=-t\sigma\bmod q\), \(0\le t<R\). Choose \(U\) distinct residue triples per center, with different centers receiving disjoint triples. All triples have \(r_1,r_2\in[0,q/4)\), \(r_3=r_1+r_2\). There is room since \(RU\ll q^2\). Lift by positive \(h_1=qj_1+r_1,\ h_2=qj_2+r_2\) in a short thick interval and put \(h_3=h_1+h_2\). Each residue triple has \(\asymp(H/q)^2\) such lifts on the exact slab, with \(s=0\). The thick representatives can be chosen well inside the shift set, so each difference has \(\gg H^2 L\) realizations as a difference of shifts by taking a base shift in the interior. Each lift gets only one physical mode tuple, with full integer representative \(-t\sigma\bmod n\). This can be implemented by recentering the reference harmonics \(a_i=h_i\bmod n\) and adding the same off-grid remainder \(mh_i/(100T^2)\).

Then \(C_{\{1,2,3\}}\asymp U\) on those \(R\) centers and is zero elsewhere. Its ambient normalized squared norm is \(\asymp RU^2/q^3\asymp1\). Around \(\theta=t/n\), however, a subinterval of length \(\asymp1/n\) has all three selected normalized kernels \(\gg1\), and \(E_B\gg B\). These cells are disjoint. The actual positive completion majorant is at least a constant times
\[
 \frac{u^3}{q^2L}\frac{RBU}{n}
 \asymp \frac{q}{L\sqrt R}\asymp X^{3/160}.
\]
The mixed estimate (7) has this same size for this profile, up to logarithms. The obstruction concerns the positive completion majorant. The signed transfer in (3) and the strict example above use actual correlations (1).

## Exact replay

Run python3 -IB check_correlated_mask.py in this directory. The standalone integer/rational replay checks the folded convolution and both Hölder inequalities, transversely displaced peaks versus a concentrated diagonal, the projected and joint residue counts of the signed example, and the literal endpoints and midpoint phase identities under every closure. No asymptotic conclusion relies on the finite samples.
