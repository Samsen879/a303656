# Gap-24 two exterior negative primes below the old singleton threshold

Frozen main is 21ca85cc4eb2058ea165ceedabeb60425532a54d. The draft inputs are read at immutable unmerged heads.

- [#3539 original words and same-projection spectral subtraction](https://github.com/Samsen879/a303656/blob/4013e990f32da8448badf6bc0c9c74fcaa89aec9/analysis/r10-04-negative-discrete-support-tail/README.md)
- [#3546 forced-factor short progression bound](https://github.com/Samsen879/a303656/blob/9b8df23f62a2b172e35c97fa64afad0a18fb6490/analysis/gap24-polylog-negative-discrete-tail/README.md)
- [#3555 exact prefix selector](https://github.com/Samsen879/a303656/blob/3aed8070832c5965667485c36eb87c009539628b/analysis/gap24-low-support-selected-projection/README.md)
- [#3567 seven-or-more top-dyad payment](https://github.com/Samsen879/a303656/blob/acf47bcd0b766f8e5f88ac2d4206cb37f1ff5c58/analysis/gap24-positive-dyad-low-pool/README.md)
- [Fixed-modulus prime number theorem and reciprocal-prime estimate](https://dlmf.nist.gov/27.11)

## Growth regime and exact new selection

Fix \(C>0\), \(0<\epsilon\le1/100\), \(H=CX^{2/3}\), \(T=X/H\), \(\delta=\epsilon/T\), \(v=\lfloor X^{1/128}\rfloor\), \(D=v^{29}\), and \(\ell=1+\operatorname{bitlength}(v)\). Retain the exact #3555 prefix \(L\) with \(P_L\le2(\ell-1)\). Let \(P,Q\) be real scales satisfying
\[
(1+\log\ell)^2\le P,\qquad 4P^2\le Q,\qquad 2Q\le\ell .
\]
Take \(r\in(P,2P]\), \(s\in(Q,2Q]\) split primes, with both full negative directions present. These are the only negative directions outside \(L\). Allow all directions in \(L\), and positive subsets in the original boxes \(\mathcal B_0=(\sqrt v,v]\), \(\mathcal B_1=(v^{1/4},\sqrt v]\) of split primes, with all other coordinates constant. Retain the identity at mod 216. For the new projection admit at most four positive primes in the top dyad \((v/2,v]\).

The prime number theorem in the fixed class \(1\bmod4\) gives \(\log P_L=\sum_{p\le p_0,p\equiv1(4)}\log p\asymp p_0\) for growing prefix endpoint \(p_0\). Thus \(p_0\ll1+\log\ell\), and \(r,s\) are genuinely exterior. The interval counts in \(1\bmod4\) make both support families growing. Since \(s\ge r^2\), the two primes are in distinct original boxes: two primes in the same box would have \(s<r^2\) by that box's endpoints. Both box indices tend uniformly to infinity since \(s\le\ell\). The exact top support degrees satisfy \((|E_0|\le13,|E_1|\le14)\) or \((|E_0|\le12,|E_1|\le15)\). Thus \(b\le P_Lrs\ll\ell^3<\ell^7\) and \(ab\le P_Lrs v^{20}\le D\) for all sufficiently large \(X\).

The two exterior primes are smaller than the old singleton threshold \(\ell(1+\operatorname{bitlength}\ell)\), and also below the earlier zero-top pair cutoff \(\ell^2\) on each prime. The at-most-four rule separates these words from the earlier five/six marked slice and the #3567 seven-or-more slice. The #3555 prefix-only selection, #3546 high tail, and the earlier fixed \(b=5\) and singleton results are disjoint. The absolute estimate below also holds after any further original-word deletions.

For all sufficiently large real \(X\), uniformly in these scales and every real \(Z\in[X/3,X]\), each original phase \(73,181\bmod216\) satisfies
\[
\boxed{
|\mathcal D_{P,Q}(X,Z)|
\ll_{C,\epsilon}Ha_v\,\frac{\ell(1+\log\log\ell)}
                                {PQ\log P\log Q}.
}
\]
Here \(\mathcal D_{P,Q}\) combines equal eigenspaces in the original open discrete band \(X^{1/6}<t<X^{3/8}\), with the literal
\(\widehat j_{\delta/4}(t)^4[b_{R(Z+H)}(t)-b_{R(Z)}(t)]\), \(R(y)=\operatorname{arcosh}(1+y/12)\). In particular
\[
P=(1+\log\ell)^2,\qquad Q=\ell/(1+\log\ell)^{5/2}
\]
give \(PQ=\ell/(1+\log\ell)^{1/2}\) and a bound \(O_{C,\epsilon}(Ha_v/(1+\log\ell)^{1/2})\). The actual original box separation tends to infinity for these scales, since \(\log Q/\log P\to\infty\).

The two-box tensor obstruction survives in this regime. At every sufficiently large real start and in both phases there are native matrices with all selected exterior negative primes in state zero and the two positive boxes at incidence counts \((13,15)\) and no \(S=2\). Both one-box grouped sources are positive and the true jointly grouped source is negative on these matrices, including after the top-dyad cut. The original radial kernel is exactly one there.

## 1. Original mixed derivative for the two negative primes

At \(x_p=2/p\), let \(j\) and \(k\) be the distinct original boxes of \(r,s\). Put \(L_r=-\partial_rU_j>0\), \(M_r=\partial_rV_j\), \(L_s=-\partial_sU_k>0\), \(M_s=\partial_sV_k\), and \(P_*=\prod_{i\notin\{0,1,j,k\}}U_i\), all evaluated at \(x\). The original single-overflow polynomial gives the literal double derivative
\[
F_{rs}=\partial_{rs}W_v
 =L_r L_sP_*(\lambda U_0U_1-V_0U_1-U_0V_1),\qquad
\lambda=1+\frac{M_r}{L_r}+\frac{M_s}{L_s}
               -\sum_{i\notin\{0,1,j,k\}}\frac{V_i}{U_i}.
\]
The two plus signs come from differentiating the overflow in one marked box and the even truncation in the other. The signs at \(r,s\) in the actual source are \(g_rg_s\), where \(g_p=-y_pk_p^-\), so this is \(y_rk_r^-y_sk_s^-\) with the original coefficient sign.

Write \(w_q=x_q+y_qk_q^+(M)\) on the two positive boxes. Evaluating \(F_{rs}\) at these variables sums every permitted top and next positive degree before the at-most-four restriction. Every coefficient here is the actual derivative coefficient in \(B_d=y(d)\partial_dW_v(x)\). Summing the exact prefix independently gives the factor \(\mathcal A_L\prod_{p\in L}(1-y_pD_p(M))>0\) where \(\mathcal A_L=\prod_{p\in L}(1-2/p)^{-1}\). The sharper prefix endpoint bound and the split Mertens estimate give
\[
\mathcal A_L\ll1+\log p_0\ll1+\log\log\ell .
\]

The pinned bounds give \(\sum V_i/U_i<1/20\) and \(U_i\ge e^{-5}\) at the background. For either marked box, \(L_r\ge e^{-5}-3^{K_j}/K_j!\) by odd Bonferroni and \(M_r\le3^{K_j}/K_j!\); both marked derivative ratios are \(o(1)\) uniformly. The untouched box 2 has background sum tending to \(\log2\), maximum variable tending to zero, and \(V_2\to(\log2)^{17}/17!\). Indeed in the ordered 17-fold product the repeated-index part is at most \(\binom{17}{2}(\sum x_p^2)(\sum x_p)^{15}\). With \(U_2\le e^3\) this gives, eventually,
\[
19/20\le\lambda\le1-c_*,\qquad c_*=(\log2)^{17}/(4e^3\,17!).
\]
Write \(u_i=U_i(x)\), \(\rho_i=V_i(x)/u_i\), \(B=\lambda-\rho_0-\rho_1\), \(C_i=U_i(w_i)/u_i\), and \(A_i=(V_i(w_i)-\rho_iU_i(w_i))/u_i\), for \(i=0,1\). Here \(B\ge19/20\) and \(F_{rs}(x,x)\asymp a_v\). With this common normalization the exact coupled identity is again
\[
\Gamma_{01}=\Gamma_0\Gamma_1-\frac{A_0A_1}{B^2},\qquad \Gamma_i=C_i-A_i/B.
\]
It is a polynomial identity and remains valid if an even truncation vanishes. Tensoring the marginals would add a term absent from the original overflow.

## 2. Native sign obstruction and survival of the old-word deletion

On either positive box the \(S=0\) state has \(w=O(q^{-2})\) and \(S=1\) has \(w=1/2+O(q^{-1})>1/2\), both in \([0,1)\). For \(h=K_i+1\) ordinary incidences and only state-zero entries elsewhere, the active vector differs in \(\ell^1\) by \(O(v^{-1/4})\) from \(h\) entries \(1/2\). At that reference vector \(U_i=2^{1-h}\), \(V_i/U_i=1/2\). Each ratio changes by \(O(v^{-1/4})\) using bounded derivatives of elementary polynomials and the positive lower bound on \(U_i\). Thus at \((13,15)\) the joint bracket has sign of \(\lambda-(1+O(v^{-1/4}))\) and is uniformly strictly negative. Both one-box brackets are positive since the unchanged background ratio is at most \(1/20\). The normalized signs have fixed positive gaps from zero (with constants allowed to be very small). At \((13,14)\) the second active ratio tends to zero and the joint bracket is positive.

Use the mod-216 seeds \(M_{73}=(-12,-12;-4,-6)\), \(M_{181}=(-12,-24;4,6)\) and the shear \(M_\alpha(t)=(1,216t;0,1)M_\alpha\). It preserves the two literal phases of \(m=((a-d)^2+(b+c)^2)/4\) for integral \(t\). The fixed bottom norm is 52. In the four incidence equations \(c+ef b+i(ed-fa)=0\bmod p\), \(e,f=\pm1,\ i^2=-1\bmod p\), the shear slopes \(216f(ed-ic)\) never vanish for sufficiently large split \(p\). Coincident roots would be state 2, preserving or exchanging the Gaussian line pair, forcing \(52=\pm24\bmod p\). Thus each prime under consideration has four distinct \(S=1\) roots and no \(S=2\).

Force 13 primes in \((v^{1/2},v^{1/2+1/80}]\) and 15 in \((v^{1/4},v^{1/4+1/80}]\); the fixed progression reciprocal asymptotic supplies arbitrarily many choices. The forced CRT modulus is at most \(v^{53/5}\). The real interval of positive \(t\) with \(m(t)\in[Z+H/3,Z+2H/3]\) has length \(\asymp_C H/\sqrt X\), from the fixed quadratic leading coefficient. The free interval on the CRT progression has length \(J\gg_C v^{161/15}\).

For the two remaining box prime groups exclude all four roots, by combining their odd/even Bonferroni polynomials of orders 5/6. For upper and lower polynomials \(U_i',L_i'\), the simultaneous no-hit indicator is at least \(U_0'U_1'-(U_0'-L_0')U_1'-U_0'(U_1'-L_1')\). The exact CRT main has lower density bounded below by a positive constant: the two allowed local products are each at least \(1/8\) eventually, since \(\sum 4/p\to2\log2\) for a whole box, and the upper/lower gaps are less than \((3/2)^6/6!<1/32\). The total CRT error is \(O(v^9)\), from at most six primes in each box. Independently, a union bound for all exterior \(S=1\) roots excludes at most
\[
O\bigl(J/\log P+J/\log Q+P+Q\bigr)=o(J)
\]
integers, by the dyadic prime upper bound. Consequently all \(g_r,g_s\) are positive at the surviving matrices, so summing over all pairs and prefix choices preserves the strict signs. Their distances to both physical radial ends exceed \(\delta\) using \(R'(y)=1/\sqrt{y(y+24)}\), so the original four-disk smoothed kernel is one.

The forced box-0 primes are below the top dyad. All primes of that dyad therefore have \(S=0\) on these matrices. In each coupled expression the deleted pieces have at least five factors \(z_p=y_pk_p^+\) there and \(\sum_{\rm dyad}|z_p|\ll1/\ell\). Off that dyad the total absolute \(z\)-mass of the two boxes is bounded, since there are only 28 ordinary incidences and the rest cost \(O(1/p)\). Each mixed box derivative divided by \(F_{rs}(x,x)\) is bounded uniformly: differentiate the exact three terms and use absolute elementary sums bounded by \(e^3\) per box at \(x\), with \(U_i(x)\ge e^{-5}\). Hence the deleted sum for either the top marginal or the joint factor is \(O(\ell^{-5})\) uniformly at the native witnesses. This proves the same sign obstruction on the actual at-most-four group after removing the earlier marked words.

## 3. Open-band bound and the growth condition

Apply the reduced progression argument of fixed #3546 on a containing real interval of length \(O_{C,\epsilon}(H)\) in \(m\asymp X\). The original kernel is nonnegative and at most one. Its native multiplicity is at most \(16 f_2(m)f_2(m+24)\), with \(f_2=r_2/4\). Relatively prime split-supported forced factors \(U\mid m,V\mid m+24\) yield
\[
\sum_{\substack{m\in I,\ m\equiv\alpha\ (216)\\U\mid m,\ V\mid m+24}}
f_2(m)f_2(m+24)
\ll_{C,\epsilon}
\frac{H(1+\log X)}{UV}\tau(U)\tau(V).
\]
For completeness, the two quotient variables lie in reduced progressions modulo \(216V\) and \(216U\). Extracting the forced split factors costs \(\tau(U)\tau(V)\). Apply Cauchy–Schwarz and the same Shiu range as #3546 to \(f_2^2\), whose prime values are \(4,0,1\) at split, inert and 2. Split Mertens gives log exponent 1; removing the forced Euler factors dominates their totient costs. Shiu counts whole short intervals with their real endpoints and its stated modulus/length margins for \(UV\le D^2\).

The full negative envelope is
\[
|g_p|\le 3/p^2+(2/p)1_{p\mid m(m+24)}+1_{p^2\mid m(m+24)}.
\]
Each negative prime costs \(17/p^2\) and each positive factor \(|y_qk_q^+|\le2/q+1_{q\mid m(m+24)}\) costs \(6/q\), after the two disjoint roots and divisor extraction. The largest forced modulus here is \(r^2s^2 v^{20}\ll D^2\). The actual derivative at every positive subset costs \(O(a_v)\) after the prefix factor, by the bound in section 2. Thus the geometric absolute sum is
\[
\ll_{C,\epsilon}
Ha_v\,\mathcal A_L (1+\log X)
\left(\sum_{P<r\le2P}\frac{17}{r^2}\right)
\left(\sum_{Q<s\le2Q}\frac{17}{s^2}\right)
\prod_{q\in\mathcal B_0\cup\mathcal B_1}(1+6/q).
\]
The final product is \(O(1)\) by fixed-progression Mertens. The two prime-square sums are \(O(1/(P\log P))\) and \(O(1/(Q\log Q))\). Combining these with the sharper \(\mathcal A_L\) proves the advertised growth-budget ratio.

All original words of the new projection have two active negative primes, so the constant spectrum is zero. Apply the wordwise absolute bounds of #3539 to this same selection. The fixed-power savings, including the far margin \(1/384\), dominate the reciprocal-polylogarithmic rate uniformly in the allowed \(P,Q\), since \(P,Q\le\ell\) and \(a_v\gg(1+\log v)^{-10}\). The two literal open-band boundary atoms belong to the middle and far pieces respectively. The subtraction proves the stated net estimate, including arbitrary further deletions of original words. The sufficient condition for little-oh is \(PQ\log P\log Q/[\ell(1+\log\log\ell)]\to\infty\). This is a sufficient growth condition from the two-prime majorant.

## Exact replay

Run python3 -I -B replay.py. It evaluates the two entire literal boxes for distinct original negative primes \(5,17\) in different lower boxes at \(v=5^8\), checks both real phases and endpoints, and verifies the exact full polynomial tensor correction and signs at \((13,14)\) and \((13,15)\). Prime 5 lies in the exact prefix at this finite control, so the finite support test is an original two-negative identity rather than a sample from the growing exterior family. The proof above gives that family, the every-real-window quantifier, and the analytic stability after deleting the paid marked words.

