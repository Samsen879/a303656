# Gap-24 full positive top-box grouping

Frozen main is 21ca85cc4eb2058ea165ceedabeb60425532a54d. The input drafts below are unmerged and pinned. This note uses their original source kernels and same-projection spectral bounds.

- [#3539 finite words and spectral subtraction](https://github.com/Samsen879/a303656/blob/4013e990f32da8448badf6bc0c9c74fcaa89aec9/analysis/r10-04-negative-discrete-support-tail/README.md)
- [#3546 reduced progression method](https://github.com/Samsen879/a303656/blob/9b8df23f62a2b172e35c97fa64afad0a18fb6490/analysis/gap24-polylog-negative-discrete-tail/README.md)
- [#3555 exact prefix](https://github.com/Samsen879/a303656/blob/3aed8070832c5965667485c36eb87c009539628b/analysis/gap24-low-support-selected-projection/README.md)
- [Fixed-modulus prime reciprocal asymptotic, DLMF 27.11.9](https://dlmf.nist.gov/27.11.E9)

## Quantifiers and disjoint new contributions

Fix \(C>0\) and \(0<\epsilon\le1/100\). Put \(H=CX^{2/3}\), \(T=X/H\), \(\delta=\epsilon/T\), \(v=\lfloor X^{1/128}\rfloor\), \(D=v^{29}\), and \(\ell=1+\operatorname{bitlength}(v)\). Keep the exact #3555 prefix \(L\), with \(P_L\le2(\ell-1)\), and the earlier exterior negative family
\[
Y=\ell(1+\operatorname{bitlength}(\ell)),\qquad
\mathcal R=\{r\equiv1\bmod4\text{ prime}:Y\le r\le\lfloor\ell^6/2\rfloor\}.
\]
Let \(\mathcal T\) be the whole split top box \((\sqrt v,v]\) and let \(\mathcal V\) be its top dyad \((v/2,v]\). For every \(r\in\mathcal R\) keep its full negative direction, every direction on the exact prefix, every allowed positive subset \(E\subseteq\mathcal T\), and constants elsewhere. The allowed degree is at most 13, since \(U_0\) ends at 12 and the original \(V_0\) has degree 13. This restriction is already in the original \(W_v\). For sufficiently large \(v\), \(\mathcal R,L,\mathcal T\) are disjoint; \(ab\le P_Lrv^{13}<D\) and \(b\le P_Lr<\ell^7\) cover every word. Retain the full mod-216 factor.

For every sufficiently large real \(X\), every real \(Z\in[X/3,X]\), and each \(\alpha=73,181\bmod216\), write \(\mathcal D_{\rm full}=\mathcal D_{\mathcal V,\le2}+\mathcal D_{\rm high}+\mathcal D_{\rm outer}\), where
- \(\mathcal D_{\mathcal V,\le2}\) is the previous exact zero/one/two projection in the top dyad, counted once;
- \(\mathcal D_{\rm high}\) uses only \(E\subseteq\mathcal V\) with \(|E|\ge3\);
- \(\mathcal D_{\rm outer}\) uses \(E\) meeting \(\mathcal T\setminus\mathcal V\).

After combination at each eigenspace on the original open discrete band,
\[
|\mathcal D_{\rm high}|\ll_{C,\epsilon}\frac{Ha_v}{\ell^3(1+\log\ell)},
\qquad
|\mathcal D_{\rm outer}|\ll_{C,\epsilon}\frac{Ha_v}{1+\log\ell}.
\]
In particular \(\mathcal D_{\rm full}\ge\mathcal D_{\mathcal V,\le2}-O_{C,\epsilon}(Ha_v/(1+\log\ell))\). The multiplier throughout is the original \(\widehat j_{\delta/4}(t)^4[b_{R(Z+H)}(t)-b_{R(Z)}(t)]\) for \(R(s)=\operatorname{arcosh}(1+s/12)\), on \(X^{1/6}<t<X^{3/8}\).

There is a sharp geometric obstruction to a pointwise sign for the full grouped factor. With no top \(S=2\), it is positive through 13 ordinary \(S=1\) incidences and strictly negative at 14 or more. Exactly 13 and exactly 14 are both attained by original matrices in every sufficiently large real window and both phases, with all \(r\in\mathcal R\) in their \(S_r=0\) states. This is a sign statement for the actual grouped geometric summands.

## 1. Full-product and overflow identity

Use \(x_p=2/p\) and \(F_r=-\partial_r W_v\), retaining all box-zero variables and setting the non-top variables to \(x\). Let \(r\) be in box \(j\ne0\) and write
\[
L_r=-\partial_rU_j,\quad M_r=\partial_rV_j,\quad
P=\prod_{i\ne0,j}U_i,\quad
\lambda_r=1+M_r/L_r-\sum_{i\ne0,j}V_i/U_i .
\]
All factors on the right are evaluated at the background \(x\). Direct differentiation gives
\[
F_r(w)=L_rP(\lambda_r U_{12}(w)-e_{13}(w)).
\]
Here \(U_k(w)=\sum_{i=0}^k(-1)^ie_i(w)\) acts on the whole top box. For the original positive local kernel set \(w_q=x_q+y_qk_q^+(M)\). Multilinearity then sums all originally allowed positive degrees exactly:
\[
\sum_{E\subseteq\mathcal T}(\partial_E F_r)(x)\prod_{q\in E}y_q k_q^+(M)=F_r(w).
\]
The literal full-product formula is
\[
\lambda_r U_{12}(w)-e_{13}(w)
 =\lambda_r\prod_{q\in\mathcal T}(1-w_q)
  +(\lambda_r-1)e_{13}(w)
  -\lambda_r\sum_{k\ge14}(-1)^k e_k(w).
\]
Thus the high elementary terms in the product give an exact correction, although they are not new projected words.

The pinned estimates give \(U_i(x)\ge e^{-5}\), \(\sum_{p\ {\rm in\ box}\ i}x_p<3\), and \(\sum_i V_i/U_i<1/20\); the last follows by bounding the sum by \(150\sum_{i\ge0}3^{13+2i}/(13+2i)!\). The index \(j\to\infty\) uniformly in \(r\) because \(r\le\ell^6/2\). Since \(0\le M_r\le3^{K_j}/K_j!\) and \(L_r\ge e^{-5}-3^{K_j}/K_j!\), we have \(M_r/L_r=o(1)\) uniformly. In fact
\[
\tfrac{19}{20}\le\lambda_r\le1-c_0,\qquad
c_0=\frac{(\log2)^{15}}{4e^3\,15!}>0
\]
for all large \(v\). Box 1 is eventually distinct from \(j\). Its background sum tends to \(\log2\) by DLMF 27.11.9, while its largest coordinate tends to zero. The ordered 15-fold sum with repeated indices is at most \(\binom{15}{2}(\sum x_p^2)(\sum x_p)^{13}\), so \(V_1=e_{15}(x)\to(\log2)^{15}/15!\). The upper bound \(U_1\le e^3\) and \(M_r/L_r=o(1)\) yield the displayed margin.

The exact prefactor from summing all prefix directions is
\[
\mathcal A_L\prod_{p\in L}(1-y_pD_p(M)),\qquad
\mathcal A_L=\prod_{p\in L}(1-2/p)^{-1}\ll1+\log\ell .
\]
It is strictly positive. In the resulting geometric source it multiplies \(\sum_r g_r(M)F_r(w)\), with \(g_r=-y_r k_r^-(M)\). This identity is for the literal coefficients \(B_d=y(d)\partial_dW_v(x)\), since the prefix factors exactly in \(W_v\) and the \(r\) derivative has been taken just once.

## 2. The sharp sign threshold on the no-square region

Put \(c_q=(q-2)/(2q-1)\). The original states give
\[
w_0=\frac{2(q+1)}{(2q-1)q(q-1)},\qquad
w_1=1-c_q\left(1+\frac{q+1}{q(q-1)}\right),\qquad
w_2=1+\frac{c_q}{q}.
\]
In particular \(0<w_0\ll q^{-2}\), \(1/2<w_1<1\) with \(w_1-1/2\ll q^{-1}\), and \(w_2>1\).

If all \(S\le1\) and at most 13 states are 1, the vector differs in \(\ell^1\) by \(O(v^{-1/2})\) from the vector with \(h\le13\) entries \(1/2\) and all others zero. The bounded-degree polynomial \(\lambda_rU_{12}-e_{13}\) changes by \(O(v^{-1/2})\) uniformly, by telescoping with \(|\partial_q e_i|\le(\sum w)^{i-1}/(i-1)!\) along the connecting segment. At the reference vector its value is \(\lambda_r2^{-h}\) for \(h\le12\), and \((2\lambda_r-1)2^{-13}\) for \(h=13\). Both are uniformly positive.

For \(h\ge14\) and still no \(S=2\), all coordinates lie in \([0,1)\). On this cube the odd truncation \(U_{13}\) is coordinatewise nonincreasing since \(\partial_qU_{13}=-U_{12}^{(q)}\le0\) by the even Bonferroni inequality. Fourteen entries \(1/2\), with the rest zero, give \(U_{13}=0\). The actual vector dominates such a reference vector. Hence
\[
\lambda_r U_{12}(w)-e_{13}(w)=U_{13}(w)-(1-\lambda_r)U_{12}(w)
\le-c_0\prod_q(1-w_q)<0.
\]
This proves the threshold for every \(r\) in the original family on the entire no-\(S=2\) region.

## 3. Native matrices with exactly 13 or 14 incidences

Use the two determinant-24 seeds
\[
M_{73}=(-12,-12;-4,-6),\qquad M_{181}=(-12,-24;4,6)
\]
and the shear \(M(t)=\left(\begin{smallmatrix}1&216t\\0&1\end{smallmatrix}\right)M_\alpha\). It preserves the original phase for integral \(t\), and the bottom row has norm 52. For every large split prime \(p\), exactly four distinct residues of \(t\bmod p\) give \(S_p=1\), and none give \(S_p=2\). Indeed the four line incidence equations in the entries \(a,b,c,d\) have the form \(c+sf b+i(sd-fa)=0\bmod p\), \(s,f=\pm1\), \(i^2=-1\bmod p\). Their shear slopes are \(216f(sd-ic)\ne0\bmod p\) since \(c^2+d^2=52\). Simultaneous incidences would preserve or exchange the line pair, which forces \(c^2+d^2=24\) or \(-24\bmod p\), impossible for sufficiently large \(p\). These equations apply both to \(\mathcal T\) and to the whole \(\mathcal R\).

Choose 13 or 14 distinct prescribed primes in \(\mathcal T\). There are enough since \(\sum_{\mathcal T}p^{-1}\to(\log2)/2\) and the largest reciprocal is less than \(v^{-1/2}\). Impose one allowed root at each by CRT. The modulus \(Q\le v^{14}\). The positive-\(t\) interval for \(Z+H/3\le m(t)\le Z+2H/3\), where \(m=((a-d)^2+(b+c)^2)/4\), has length \(\asymp_C H/\sqrt X\) uniformly in real \(Z\); \(m(t)\) is a quadratic with fixed positive leading coefficient. On the CRT progression the free real interval has length \(J\gg_C v^{22/3}\).

Avoid all four roots at the remaining top primes and at every \(r\in\mathcal R\). Use top Bonferroni orders 5 and 6, and \(\mathcal R\) orders 19 and 20. If \(T_-,T_+\) and \(R_-,R_+\) are the respective lower and upper polynomials for the no-root indicators \(I_T,I_R\), then pointwise
\[
I_TI_R\ge T_-R_+ +T_+R_- -T_+R_+ .
\]
This follows from the nonnegative upper polynomials and
\(T_+R_+-I_TI_R\le(T_+-T_-)R_++T_+(R_+-R_-)\).

For each squarefree combination of distinct new primes the interval count has its CRT main term \(J\prod(4/p)\) and error at most \(O(4^{26})\). Total error is \(O(v^6\ell^{120})=o(J)\). On the main terms, \(\mu_T=\sum_{\mathcal T}4/p\to2\log2<3/2\) and \(\mu_R=\sum_{\mathcal R}4/r\to2\log6<4\). The products \(P_T,P_R\) of their allowed local densities are at least \(e^{-2}>1/8\), \(e^{-5}>1/150\) eventually. The respective gaps of the upper and lower main polynomials are at most
\(\Delta_T=(3/2)^6/6!<1/32\), \(\Delta_R=4^{20}/20!<1/1000\).
The lower product's main coefficient is at least
\[
P_TP_R-\Delta_T(P_R+\Delta_R)-\Delta_R(P_T+\Delta_T)
>\tfrac12 P_TP_R .
\]
There are therefore \(\gg_C J\) admissible matrices of each prescribed type at each real start. Their distances to both original radial endpoints exceed \(\delta\): the middle-third physical margin and \(R'(Y)=1/\sqrt{Y(Y+24)}\gg1/X\) give this for \(\epsilon\le1/100\). The original smoothed radial kernel equals one on these matrices. At every \(r\), \(S_r=0\) gives \(g_r=2y_r/[r(r-1)]>0\); the prefix factor is also positive. Thus both signs are realized for the full grouped geometric source, with no square incidence and with no averaging over starts.

## 4. Disjoint spectral net payment

For every subset \(E\subseteq\mathcal T\) with \(|E|\le13\), \(|\partial_E F_r(x)|\ll a_v\) uniformly. Use the exact formula in section 1, the bound by \(e^3\) on the absolute sum of truncated elementary terms after taking distinct derivatives, the bounds on \(\lambda_r,L_r\), and
\(a_v=(\prod U_i)(1-\sum V_i/U_i)\).
Write \(z_q=y_q k_q^+\). The absolute geometric mass for a selected collection \(\mathcal E\) of exterior positive sets is at most
\[
\ll_{C,\epsilon}Ha_v\,\mathcal A_L(1+\log X)
 \sum_{r\in\mathcal R}\frac{17}{r^2}
 \sum_{E\in\mathcal E}\prod_{q\in E}\frac6q .
\]
Here the kernel is supported in an \(O_{C,\epsilon}(H)\) real interval in \(m\asymp X\) and at most one, with both defining radii retained. The native multiplicity is at most \(16 f_2(m)f_2(m+24)\), \(f_2=r_2/4\). Use the #3546 forced-factor Cauchy–Schwarz and Shiu argument on that interval for \(f_2^2\), whose prime values are \(4,0,1\) at split, inert and 2, respectively. The split harmonic exponent gives a factor \(1+\log X\). The quotient progressions are reduced modulo \(216V\) and \(216U\) for the forced factors \(U\mid m\), \(V\mid m+24\); the Shiu range is valid on \(UV\le D^2\) with fixed margins. Extracting the factors costs \(\tau(U)\tau(V)\). The forced Euler deletions dominate their totient factors, since \((p/(p-1))^{1/2}e^{-2/p}\le1\). This procedure bounds short progression sums with the actual real ends and has no endpoint rounding assumption.

In detail, \(|g_r|\le 3/r^2+(2/r){\bf1}_{r\mid m(m+24)}+{\bf1}_{r^2\mid m(m+24)}\) and \(|z_q|\le2/q+{\bf1}_{q\mid m(m+24)}\). The two roots at every forced prime power give \(17/r^2\) and \(6/q\), including their \(\tau\)-costs. The largest forced product is \(r^2v^{13}\ll D^2\). Finally \(\sum_{r\ge Y}r^{-2}\ll1/(Y\log Y)\). For sets meeting \(\mathcal T\setminus\mathcal V\), use \(\prod_{q\in\mathcal T}(1+6/q)\ll1\). For subsets of \(\mathcal V\) of size at least 3, their total weight is \(O((\sum_{\mathcal V}q^{-1})^3)=O(\ell^{-3})\). These are independent disjoint bounds for the two new selections.

Every selected word contains a mandatory negative \(r\), so the constant spectrum is zero for each selection. The absolute wordwise #3539 estimates apply to each unchanged projection, with fixed-power savings relative to \(H\). In particular the \(1/384\) far-tail margin is sufficient when \(a_v\gg(1+\log v)^{-10}\). The lower band atom is assigned to the middle and the upper atom to the far segment. Subtracting these pieces gives the stated net bounds uniformly in real \(Z\) and in both original phases. The sign obstruction in section 3 does not imply a signed lower bound on the full spectral sum or any conclusion for the remaining low pool.

## Replay

Run python3 -I -B replay.py. It uses the entire 1,727-prime finite top box at \(v=32768\), an actual exterior \(r=109\), and the two native seed matrices. It verifies the exact finite difference of \(W_v\) against the regrouping identity, both signs with no \(S=2\), and the endpoint margins at a fractional real start. The finite replay treats one \(r\); section 3 proves the simultaneous all-\(\mathcal R\) control asymptotically.

