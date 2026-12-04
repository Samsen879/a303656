# Gap-24 coupled top and next Brun boxes

Frozen main is 21ca85cc4eb2058ea165ceedabeb60425532a54d. The spectral and finite inputs below are pinned unmerged drafts.

- [#3539 original finite words and spectral subtraction](https://github.com/Samsen879/a303656/blob/4013e990f32da8448badf6bc0c9c74fcaa89aec9/analysis/r10-04-negative-discrete-support-tail/README.md)
- [#3546 forced-factor reduced progressions](https://github.com/Samsen879/a303656/blob/9b8df23f62a2b172e35c97fa64afad0a18fb6490/analysis/gap24-polylog-negative-discrete-tail/README.md)
- [#3555 exact prefix and geometric kernel](https://github.com/Samsen879/a303656/blob/3aed8070832c5965667485c36eb87c009539628b/analysis/gap24-low-support-selected-projection/README.md)
- [Fixed-modulus prime reciprocal asymptotic](https://dlmf.nist.gov/27.11.E9)

## Result and scope

Fix \(C>0\) and \(0<\epsilon\le1/100\). Put \(H=CX^{2/3}\), \(T=X/H\), \(\delta=\epsilon/T\), \(v=\lfloor X^{1/128}\rfloor\), \(D=v^{29}\), and \(\ell=1+\operatorname{bitlength}(v)\). Retain the exact #3555 prefix \(L\) with \(P_L\le2(\ell-1)\) and the same growing family
\[
Y=\ell(1+\operatorname{bitlength}(\ell)),\qquad
\mathcal R=\{r\equiv1\bmod4\text{ prime}:Y\le r\le\lfloor\ell^6/2\rfloor\}.
\]
For every \(r\in\mathcal R\) retain the full negative direction there, every prefix direction, and the original positive subsets \(E_0,E_1\) of boxes \(\mathcal B_0=(\sqrt v,v]\) and \(\mathcal B_1=(v^{1/4},\sqrt v]\) of split primes. All other directions are constant. The full mod-216 factor is retained. The original overflow allows the union of \((|E_0|\le13,|E_1|\le14)\) and \((|E_0|\le12,|E_1|\le15)\). Hence \(ab\le P_Lr\,v^{20}\le D\) and \(b\le P_Lr<\ell^7\) for sufficiently large \(X\).

For every sufficiently large real \(X\), every real \(Z\in[X/3,X]\), and each phase \(73,181\bmod216\), the finite geometric regrouping has the following obstruction. On genuine determinant-24 matrices with no \(S=2\) in either box and incidence counts \((13,15)\), each one-box source is positive while the jointly grouped source is negative. The native construction realizes these matrices in every such real window, with \(S_r=0\) simultaneously for every \(r\in\mathcal R\), and the original physical kernel is one on them. Thus the comparison holds for the sources summed over the entire named family. This sign statement concerns the geometric summands.

For the net discrete estimate, decompose the exact projection as \(\mathcal D_{01}=\mathcal D_0+\mathcal D_{\rm upper,1}+\mathcal D_{\rm other,1}\). The earlier whole-top-box payment is precisely \(E_1=\varnothing\), namely \(\mathcal D_0\). The new \(\mathcal D_{\rm upper,1}\) has nonempty \(E_1\) within \((\sqrt v/2,\sqrt v]\), and \(\mathcal D_{\rm other,1}\) has \(E_1\) meeting the rest of \(\mathcal B_1\). In both new pieces \(E_0\) is arbitrary subject to the original cutoff. After merging equal eigenspaces,
\[
|\mathcal D_{\rm upper,1}|\ll_{C,\epsilon}\frac{Ha_v}{\ell(1+\log\ell)},\qquad
|\mathcal D_{\rm other,1}|\ll_{C,\epsilon}\frac{Ha_v}{1+\log\ell}.
\]
In particular these are disjoint from each other and from every previously paid top-only word. They bound the new contributions to the actual open discrete band \(X^{1/6}<t<X^{3/8}\) with multiplier
\(\widehat j_{\delta/4}(t)^4[b_{R(Z+H)}(t)-b_{R(Z)}(t)]\), \(R(s)=\operatorname{arcosh}(1+s/12)\).

## 1. Exact polynomial and tensor correction

At \(x_p=2/p\), fix \(r\) in box \(j\). The index \(j\to\infty\) uniformly for \(r\in\mathcal R\). Let \(F_r=-\partial_rW_v\), sit at the background on every box other than 0 and 1, and define
\[
L_r=-\partial_rU_j,\quad M_r=\partial_rV_j,\quad
P=\prod_{i\notin\{0,1,j\}}U_i,\quad
\lambda=1+M_r/L_r-\sum_{i\notin\{0,1,j\}}V_i/U_i.
\]
All these factors are evaluated at \(x\). Direct differentiation of the original single-overflow \(W_v\) gives
\[
F_r(w_0,w_1)=L_rP\{\lambda U_0(w_0)U_1(w_1)-V_0(w_0)U_1(w_1)-U_0(w_0)V_1(w_1)\}.
\]
Here \(U_i\) is the even truncation to \(K_i=12+2i\) and \(V_i=e_{K_i+1}\). The inputs are the actual \(w_q=x_q+y_qk_q^+(M)\). By multilinearity this sums all allowed \(\partial_{E_0}\partial_{E_1}F_r(x)\prod_{q\in E_0\cup E_1}y_qk_q^+(M)\) exactly. The prefix factors exactly in \(W_v\) and yields the positive factor \(\mathcal A_L\prod_{p\in L}(1-y_pD_p(M))\), with \(\mathcal A_L=\prod_{p\in L}(1-2/p)^{-1}\ll1+\log\ell\). It multiplies \(\sum_r g_r(M)F_r(w_0,w_1)\), where \(g_r=-y_r k^-_r(M)\). This uses \(B_d=y(d)\partial_dW_v(x)\).

For \(i=0,1\) let \(u_i=U_i(x)>0\), \(\rho_i=V_i(x)/u_i\), and set \(B=\lambda-\rho_0-\rho_1>0\). Define
\[
C_i=\frac{U_i(w_i)}{u_i},\qquad A_i=\frac{V_i(w_i)-\rho_i U_i(w_i)}{u_i}.
\]
Normalize each of the joint and one-box expressions by \(F_r(x,x)\). The one-box marginals are \(\Gamma_i=C_i-A_i/B\). The exact identity on all states, including values with \(U_i(w_i)=0\), is
\[
\Gamma_{01}=\Gamma_0\Gamma_1-\frac{A_0A_1}{B^2}.
\]
Indeed \(\Gamma_{01}=C_0C_1-(A_0C_1+C_0A_1)/B\). Thus the product has an extra term from simultaneous changes of the two centered overflow factors. The correction vanishes when either box is at its background. The artificial tensor product is used only in this algebraic comparison; all spectral estimates below concern original word selections.

## 2. Sign of the exact coupled source

The frozen per-box inputs are \(\sum x_p<3\), \(U_i(x)\ge e^{-5}\), and
\(\sum V_i/U_i\le150\sum_{i\ge0}3^{13+2i}/(13+2i)!<1/20\). Also \(0\le M_r\le3^{K_j}/K_j!\), \(L_r\ge e^{-5}-3^{K_j}/K_j!\), so \(M_r/L_r=o(1)\) uniformly. The untouched box 2 gives a fixed deficit in \(\lambda\). Its background sum tends to \(\log2\) and its largest entry tends to zero. The repeated-coordinate portion in the ordered 17-fold sum is at most \(\binom{17}{2}(\sum x_p^2)(\sum x_p)^{15}\). Thus \(V_2(x)\to(\log2)^{17}/17!\) and \(U_2(x)\le e^3\), which yields
\[
\frac{19}{20}\le\lambda\le1-c_*,\qquad
c_*=\frac{(\log2)^{17}}{4 e^3\,17!}>0
\]
uniformly for sufficiently large \(v\). Moreover \(B=1+M_r/L_r-\sum_{i\ne j}V_i/U_i\ge19/20\).

When there is no \(S=2\), the physical variables have \(0<w<1\). At \(S=0\), \(w=2(q+1)/[(2q-1)q(q-1)]\). At \(S=1\),
\[
w=1-\frac{q-2}{2q-1}\left(1+\frac{q+1}{q(q-1)}\right)=\frac12+O(q^{-1})>\frac12.
\]
The sign of the joint factor is the sign of \(\lambda-V_0(w_0)/U_0(w_0)-V_1(w_1)/U_1(w_1)\), since even truncations dominate the positive full products. In a box with \(h\le K_i+1\) ordinary incidences, the vector differs in \(\ell^1\) by \(O(v^{-1/4})\) from \(h\) entries \(1/2\) and remaining zeros. This uses the summable \(O(q^{-2})\) state-zero tail and the \(O(q^{-1})\) errors of the bounded number of state-one terms. Derivatives of the fixed-degree \(e_k\) are uniformly bounded on this segment by powers of the bounded entry sum. The ratio \(V_i/U_i\) at the reference vector is 0 when \(h\le K_i\), and \(1/2\) when \(h=K_i+1\); the reference \(U_i\) is positive and bounded below. Thus the actual ratio is \(O(v^{-1/4})\) from its reference.

If \(h\ge K_i+2\), the odd truncation \(U_{K_i+1}\) is nonincreasing on \([0,1]^{|\mathcal B_i|}\), since its derivative is the negative lower-degree even truncation. It vanishes on \(K_i+2\) entries \(1/2\), and the real vector dominates this reference. Therefore \(V_i/U_i\ge1\).

For all sufficiently large \(v\), with no \(S=2\) in either box, the joint sign is strictly negative exactly when \(h_0\ge14\), \(h_1\ge16\), or \((h_0,h_1)=(13,15)\). At the corner \((13,15)\), the sum of the two active ratios is \(1+O(v^{-1/4})\) and the fixed deficit \(c_*\) applies. Each one-box marginal remains positive there because the other background ratio is at most \(1/20\). The tensor product thus has the opposite sign on this corner.

## 3. Native construction at every real start

Use the original seeds \(M_{73}=(-12,-12;-4,-6)\), \(M_{181}=(-12,-24;4,6)\) and \(M_\alpha(t)=\left(\begin{smallmatrix}1&216t\\0&1\end{smallmatrix}\right)M_\alpha\). For integer \(t\) this preserves determinant 24 and the two respective mod-216 classes of \(m=((a-d)^2+(b+c)^2)/4\). The bottom row has norm 52. At large split primes \(p\), the four line-incidence equations \(c+sf b+i(sd-fa)=0\bmod p\), \(s,f=\pm1\), \(i^2=-1\bmod p\), have nonzero shear slopes \(216 f(sd-ic)\). Two incidences can coincide only if the pair of isotropic lines is preserved or exchanged. In those two cases \(c^2+d^2\equiv24\) or \(-24\bmod p\), respectively, impossible since the norm is 52. Thus there are four distinct \(t\)-roots for \(S=1\), and no \(S=2\), for all primes of the three treated families once \(X\) is large.

Take 13 forced primes in \((v^{1/2},v^{1/2+1/80}]\) and 15 in \((v^{1/4},v^{1/4+1/80}]\). Either interval has a positive limiting sum of split prime reciprocals and its smallest prime tends to infinity, so there are enough. The same argument works with 14 instead of 15 in the second interval for a positive joint control. Impose a root at every forced prime by CRT. The modulus \(Q\le v^{53/5}\), since \(13/2+15/4+28/80=53/5\). The real interval of positive \(t\) with \(Z+H/3\le m(t)\le Z+2H/3\) has length \(\asymp_C H/\sqrt X\) by its quadratic with fixed positive leading coefficient. The free interval after the CRT substitution has length \(J\gg_C v^{161/15}\).

Avoid every root at the remaining primes of each box and at every \(r\in\mathcal R\). For the three no-root indicators \(I_i\), use lower/upper Bonferroni polynomials \(L_i^*,U_i^*\) of orders 5/6, 5/6, and 19/20, respectively. The pointwise lower
\[
\prod_i I_i\ge\prod_iU_i^*-\sum_i(U_i^*-L_i^*)\prod_{j\ne i}U_j^*
\]
follows by telescoping and using \(0\le I_i\le U_i^*\). Each selected collection of primes contributes the CRT main term \(J\prod(4/p)\), with error at most \(O(4^{32})\), since the forced modulus is coprime to their product. Total error is \(O(v^9\ell^{120})=o(J)\) because the two box sizes are at most \(v,\sqrt v\), respectively, and the third family has size \(O(\ell^6)\).

The box density means \(\sum4/p\) tend to \(2\log2\) before deleting forced primes, and the mean over \(\mathcal R\) tends to \(2\log6\). Thus the exact local allowed density products \(P_i\) are at least \(1/8,1/8,1/150\) eventually by \(\log(1-x)\ge-x/(1-x)\). The upper/lower main polynomial gaps \(\Delta_i\) are less than \(1/32,1/32,1/1000\), from \((3/2)^6/6!\) and \(4^{20}/20!\). Each upper main value is at least \(P_i\), so the coefficient of \(J\) in the displayed lower polynomial is at least \((1-\sum_i\Delta_i/P_i)\prod_iP_i>0\). This proves the native claim in every window without any start averaging.

The middle-third location gives distances to both radial endpoints exceeding \(\delta\) by \(R'(s)=1/\sqrt{s(s+24)}\) and \(\epsilon\le1/100\). The original four-disk smoothed kernel is one. Every \(r\) has \(g_r=2y_r/[r(r-1)]>0\) because \(S_r=0\). Thus no further geometric cancellation among the \(r\)'s changes the signs of these summands. The construction establishes a failure of pointwise tensoring, separate from the short-window discrete net estimate.

## 4. Spectral estimate for the disjoint added words

The mixed derivatives of \(F_r\) divided by \(a_v=W_v(x)\) are uniformly bounded. Differentiate the literal \(U_0U_1,V_0U_1,U_0V_1\) expression and majorize each elementary sum in a box by \(e^3\), using \(a_v=(\prod_iU_i)(1-\sum_iV_i/U_i)\). There are no additional derivatives of the background factor.

The support of the original nonnegative smoothed radial kernel is contained in a real interval of length \(O_{C,\epsilon}(H)\) in \(m\asymp X\); the two defining radii are retained in the kernel. The native multiplicity is at most \(16 f_2(m)f_2(m+24)\), \(f_2=r_2/4\). For split forced factors \(U\mid m\), \(V\mid m+24\) with \(UV\le D^2\), the #3546 argument gives
\[
\sum_{\substack{m\in I,\ m\equiv\alpha\ (216)\\ U\mid m,\ V\mid m+24}}
f_2(m)f_2(m+24)\ll_{C,\epsilon}
\frac{H(1+\log X)}{UV}\tau(U)\tau(V).
\]
The quotients lie in reduced progressions modulo \(216V\) and \(216U\), and Shiu applies to \(f_2^2\) with the same fixed length and modulus margins as #3546. Its split/inert/2 prime values are \(4,0,1\), giving log exponent 1. The removed split Euler factors dominate the totient costs. Both original real endpoints of \(I\) are allowed by this short progression bound. No averaging of \(Z\) or discarded endpoint term is used.

The exact local absolute envelopes \(|g_r|\le 3/r^2+(2/r)1_{r\mid m(m+24)}+1_{r^2\mid m(m+24)}\) and \(|y_q k_q^+|\le2/q+1_{q\mid m(m+24)}\) give the charge \(17/r^2\) and \(6/q\), respectively, including the two roots and the divisor extraction. Every forced modulus used is at most \(r^2v^{20}\ll D^2\). Thus the geometric bound for a new word collection is
\[
\ll_{C,\epsilon}Ha_v\mathcal A_L(1+\log X)
 \sum_{r\in\mathcal R}\frac{17}{r^2}
 \sum_{(E_0,E_1)\text{ selected}}\prod_{q\in E_0\cup E_1}\frac6q .
\]
Here \(\sum_{r\ge Y}r^{-2}\ll1/(Y\log Y)\). The product sum is \(O(1)\) for all box-1 subsets, and \(O(1/\ell)\) for nonempty upper-dyad box-1 subsets, since that dyad's reciprocal sum is \(O(1/\ell)\). This gives the two disjoint stated bounds.

The exact selected words all have a mandatory negative \(r\), so their constant spectrum vanishes. The absolute #3539 spectral estimates apply wordwise on those very projections. Their fixed-power savings, including the \(1/384\) far margin and \(a_v\gg(1+\log v)^{-10}\), make the subtracted pieces negligible for the displayed bounds. The lower frequency atom belongs to the middle segment and the upper atom to the far segment. This yields the net discrete estimates on the original open band. Other negative families and the remaining low pool are outside these estimates.

## Exact replay

Run python3 -I -B replay.py. The finite replay uses both entire boxes at \(v=2^{18}\), actual original low support \(r=17\), and the native seeds at a fractional real start. It verifies both marginal signs, the exact mixed correction against finite differences of the literal Brun polynomial, and the joint sign switch between \((13,14)\) and \((13,15)\). The finite \(r=17\) is outside the asymptotic growing selector at that value of \(v\), while remaining a valid original low-support word below both boxes. The proof in section 3 establishes the all-\(\mathcal R\), every-real-start claim.

