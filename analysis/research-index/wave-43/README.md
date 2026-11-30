# A303656 theorem index · Wave 43

This is an independent proof from the frozen source statements and exact arithmetic. The scoped theorem is also available as [draft #1151](https://github.com/Samsen879/a303656/pull/1151).

## Native mixed linear denominator

Keep the three literal labels, with \(K=C-UR\), \(W=V\) in the notation of #765, and \(C-VR=U\). Write
\[
(Y,X_0,X_1,X_2,z,w)
 =(5^{C/2},3^{C/2},3^{(K+U)/2},3^{K/2},5^{U/2},5^{(U+W)/2}).
\]
Here \(Y=Y_0,\ z=Y_1,\ w=Y_2\), \(H=X_0^2+Y^2,\ h_1=X_1^2+z^2,\ h_2=X_2^2+w^2\), \(T=Y+\ell_1 z+\ell_2 w\), and \(\Delta_i=H-h_i\) as polynomials. Fix integers \(|\ell_i|\le64\), \(c\ne0\), \(6|c|<Y_2\), and Gaussian-integer numerator polynomials \(F_j\) of total degree at most 3, with each real and imaginary coefficient bounded by \(2^{18981}\). Then there is no common integer target
\[
n=H+\frac{N(F_0)}{c^2T^2}
 =h_i+\frac{N(F_i)}{c^2T^2},
 \qquad H<n\le 2H.
\]
The proof allows the six additional marker conditions. It concerns this bounded formula class and height window.

### Literal size and the split lattice

Use the fixed arithmetic inputs of #1105/#1110: the native monomial separation and size comparisons give, in this window, no pure cubic term in \(Y,X_0,X_1,X_2\) in any \(F_j\), and the exact formal identities
\[
N(F_i)-N(F_0)=T^2 S(z)\Delta_i,\quad
S(z)=s z^2+t z+\lambda,\quad c^2=S(Y_1).
\]
The last equality is a literal evaluation. The upstream coefficient t is even because it is twice a real Gaussian inner-product difference. The new argument uses the exact odd powers of T and requires no parity assumption on a particular leading cross coefficient. In particular \(S\) is positive at some real point. The independent proofs below use the signed full coefficient identities, including \(-z^2\) in \(\Delta_1\). [#1105](https://github.com/Samsen879/a303656/pull/1105) · [#1110](https://github.com/Samsen879/a303656/pull/1110)

The fixed twenty-dimensional split kernel of #1116 certifies the following arithmetic statement for both embeddings \(i=\pm\rho\), \(\rho^2=-1\) over \(\mathbb Z_5\). A nonzero Gaussian polynomial of degree at most 2 in the three \(X\)'s with the original coefficient bound has literal valuation \(<d=170000\) in either embedding. In \(F_j\big|_{Y=0}\), blocks weighted by \(z^a w^b\) each satisfy the polynomial hypothesis. The weights in \(v_5\) are \(a\cdot348075+b\cdot78013467420525\), separated by more than \(d\) for \(a+b\le3\). Terms containing \(Y\) have much higher valuation. Therefore a first nonzero block of weight \(v\) has split valuation \(<v+d\), with no cancellation from later blocks. The choice of split embedding can differ by row. Because \(N(F_j)\) is divisible by \(5^{2v_5(cT)}\) at any integer target, some embedding in each row has valuation at least \(v_5(cT)\). In particular \(F_j\big|_{Y=z=w=0}=0\) in every row. [#1116](https://github.com/Samsen879/a303656/pull/1116)

If \(\ell_1=0\) and \(\ell_2\ne0\), the selected valuation is at least \(78013467420525\), so all \(w\)-free blocks at \(Y=0\) vanish: their weights are at most \(3\cdot348075\). If also \(\ell_2=0\), the required depth is at least \(C/2\), so again the same \(w\)-free blocks vanish. Specialize \(w=0\) and choose real \(z\) with \(S(z)>0\). Then \(T=Y\), all the numerators are divisible by \(Y\), and their quotients are affine in the four high variables after \(z\) is fixed. In the quadratic homogeneous Gram matrices of the quotients, the two early rows have the same positive-definite \((Y,X_0)\) block and the same cross block. Their distinct right blocks differ by \(S(z)(e_2e_2^\mathsf T-e_1e_1^\mathsf T)\). Each rank is at most 2, so both Schur complements must vanish. This is impossible. We therefore have \(\ell=\ell_1\ne0\).

At \(z=w=0\), division by \(Y\) likewise gives three affine forms. If \(\lambda>0\), the same positive Schur contradiction applies. If \(\lambda=0\), the literal square identity gives \(v_5(c)\ge\lceil348075/2\rceil\). Since \(\ell\ne0\), the selected split depth exceeds \(348075+d\). Both the weight-0 and weight-\(348075\) blocks vanish, hence \(F_j|_{Y=w=0}=z^2 J_j\) with \(J_j\) affine in \(X_0,X_1,X_2,z\). Comparing the specialized norm differences first forces \(t=0\) by divisibility by \(z^4\), and then gives \(s\ell^2>0\) multiplying \(Q_i=X_0^2-X_i^2-\mathbf1_{i=1}z^2\) in the affine norm differences. The two early Gram matrices share their positive one-dimensional \(X_0\) block and their cross block, so both Schur complements have rank at most 1. Their difference on \((X_1,X_2,z)\) has rank 3. This contradicts the rank bound on a difference of two rank-one matrices.

### Negative sign and the finite list of factor assignments

Put \(k=-\lambda>0\). At \(z=w=0\), the homogeneous quadratic Gram matrices of \(F_j/Y\) obey \(M_i-M_0=-k\,\mathrm{diag}(I_2,-E_i)\), in the split \((Y,X_0)\) versus \((X_1,X_2)\). Write \(M_0=(S_0,E;E^\mathsf{T},V)\). Then \(S_0\succeq kI_2\), \(V=E^\mathsf T S_0^{-1}E\), and \(S_0-kI_2\) cannot be positive definite by the two-Schur argument. If it has rank 0, PSD forces \(E=0\). If it has rank 1 with positive eigenvalue \(\sigma\), the only possibly nonzero cross row is a row \(v\) along that direction. The early Schur complements are
\[
kE_i-\left(\frac1{\sigma}-\frac1{\sigma+k}\right)v^\mathsf{T}v\succeq0
\quad(i=1,2).
\]
Since the coefficient is positive, \(v\) would have to lie on both distinct coordinate axes, so it is zero. Thus \(E=V=0\). The anchor's \(X\)-slope has only \(X_0\), with nonzero coefficient. The \(i\)-th early \(X\)-slope is supported on \(X_0,X_i\), with \(X_i\) coefficient of squared length \(k\). The \(X_0,X_i\) coefficient vectors in that row are orthogonal.

Now set \(w=0\) and use \(T=Y+\ell z\) as a variable. Write
\[
F_j=A_j+TB_j+T^2D_j
\]
over \(\mathbb Q(i)(z)\), with respective \(X\)-degrees at most \(2,1,0\). Also \(A_j(0,X)=0\). The \(T^0\) identities give a common \(N(A_j)\). Their \(X\)-quadratic parts cannot all vanish: otherwise at any real \(z\) with \(S(z)>0\), the leading homogeneous quadratics of \(F_j\) in \(Y,X\) are all divisible by \(Y\). Their norm differences are \(Y^2 S(z)(Y^2+X_0^2-X_i^2)\), giving the positive Schur contradiction.

For completeness the pole allocation argument is as follows. After choosing row conjugations and norm-one scalar phases, any pair having the same leading \(A\) obeys \(B_i-B_j=i(A/\gcd(A,\bar A))L\), with \(L\) real over the coefficient field and a real normalization of the gcd. This is the exact \(T^1\) norm identity. A quotient of \(X\)-degree 2 forces \(B_i=B_j\), incompatible with the distinct slope supports at \(z=0\). A quotient of degree 1 when all three can align forces the two differences of slopes against the anchor to be dependent, also incompatible with the separate nonzero \(X_1\) and \(X_2\) coefficients. Norm-one rational phases have finite, nonzero limits along real \(z\to0\), so these comparisons preserve the respective supports.

Unique factorization for the common norms then leaves only all self-conjugate \(A_j\), or one \(L^2\) row and two \(L\bar L\) rows for one nonreal linear factor \(L\). Indeed a conjugation-fixed factor must occur with equal prescribed multiplicity in each \(A_j\); one nonreal pair with one real factor gives the degree-one quotient case. Two distinct nonreal pairs leave at most two assignments after row conjugation, so a pair aligns with degree-two quotient. A nonreal irreducible quadratic gives that same contradiction. For the doubled conjugate pair, two \(L^2\) rows would again align. This establishes the finite list.

For the one \(L^2\) row \(p\), reducing the \(T^1\) comparison modulo \(L\) gives \(L\mid B_p\). Its direction in \(X\) is independent of \(z\): the quadratic part of \(A_p\) is \(z\) times a fixed homogeneous quadratic, and is also a scalar times the square of the linear part of \(L\). Its nonzero direction must therefore equal the direction of the slope of \(B_p(0,X)\). If \(p=0\), all \(A_j\) quadratic terms and \(B_0\) omit \(X_i^2\) and \(X_i\), respectively. Reading \(T^2 X_i^2\) in the early difference requires a Gaussian coefficient norm \(-S(z)\). At a real point with \(S(z)>0\) this is impossible. If \(p\) is early, choose the other early index \(r\). All quadratic \(A_j\) terms and \(B_p\) omit \(X_r^2\) and \(X_r\). In the \(p\)-th difference the \(T^2 X_r^2\) coefficient forces \(B_0\) to omit \(X_r\), and the \(r\)-th difference again requires a norm \(-S(z)\). These steps also independently recover the relevant structural comparison in #1119/#1124. [#1119](https://github.com/Samsen879/a303656/pull/1119) · [#1124](https://github.com/Samsen879/a303656/pull/1124)

### Closure of the all-self-conjugate case

The quadratic parts of the \(A_j\) are \(z\) times fixed quadratics. All self-conjugate \(A_j\) are proportional over the coefficient field, by their equal norms and self-conjugate factor multiplicities. Comparing a common nonzero quadratic coefficient \(zc_j\) makes the proportionality constant. It also makes each conjugate proportionality constant. We can therefore rotate the rows by constant unit phases to a single real \(A\), with all norms unchanged.

The \(T^1\) identity now gives \(B_j=B+iU_j\) with common real part \(B\). Write \(D_j=d_j+i V_j\), put \(\eta_i=d_i-d_0\), and let \(u_j\) denote the \(X\)-linear part of \(U_j\). At \(z=0\), the early \(X_i\) coefficient is purely imaginary, because the anchor does not have that column and the real parts agree. Its squared length is \(k\). Orthogonality to this column forces each early \(X_0\) coefficient to be real. The anchor's \(X_0\) coefficient has the same real part and has squared length larger by \(k\), so its imaginary component is nonzero. Consequently \(u_0,u_1,u_2\) are linearly independent over \(\mathbb R(z)\), as their specializations at zero are nonzero multiples of \(X_0,X_1,X_2\) respectively.

The following three identities are from the full norm differences at \(w=0\):
\[
\begin{aligned}
[T^2]:\quad&U_i^2-U_0^2+2A\eta_i
   =S(z)\bigl(X_0^2-X_i^2+(\ell^2-\mathbf1_{i=1})z^2\bigr),\\
[T^3]/2:\quad&B\eta_i+U_iV_i-U_0V_0=-\ell zS(z),\\
[T^4]:\quad&d_i^2+V_i^2-d_0^2-V_0^2=S(z).
\end{aligned}
\]
Taking \(X\)-linear parts in the **odd \(T^3\) coefficient**, then eliminating the common \(B\)-slope, gives
\[
\eta_2 V_1=0,\qquad \eta_1 V_2=0,\qquad
(\eta_1-\eta_2)V_0=0.
\]
There are four exhaustive cases.

1. If \(\eta_2=0\), the \(T^2\) equation for row 2 says the difference of the squares of two affine forms is a nonzero multiple of \(X_0^2-X_2^2+\ell^2 z^2\). The homogenized latter form has rank 3 over \(\mathbb R(z)\), whereas any difference of two affine squares has homogenized rank at most 2.
2. With \(\eta_2\ne0\), if \(\eta_1=0\), then \(V_1=V_0=0\). Row 1's \(T^4\) equation gives \(S=0\).
3. If both \(\eta_i\ne0\) but \(\eta_1=\eta_2\), subtract the two \(T^2\) equations. Now \(U_1^2-U_2^2=S(z)(X_2^2-X_1^2-z^2)\), again the rank-3 contradiction. The literal low square \(-z^2\) is essential here.
4. With distinct nonzero \(\eta_i\), all \(V_j=0\). The two full \(T^3\) equations give \(B\eta_1=B\eta_2=-\ell z S(z)\ne0\), forcing equal \(\eta_i\).

Each case is impossible. This closes the full window using exact odd-power coefficient comparisons; the different mod-4 odd-cross-coefficient test in #1129 stays within its stated endpoint hypothesis and is unnecessary here. [#1129](https://github.com/Samsen879/a303656/pull/1129)

### Earlier construction and scope

The literal three labels and six physical marks come from #765. In its notation the normalized difference is \(T_{\rm gap}=(h_1-h_2)/G\); it is distinct from the linear form \(T\) here. #765 constructs an integer triple with \(H<n_0<10^{84}9^C<H^2\) in a fixed shared-diagonal chart. #768 proves the fixed \(q=1591\) chart's height floor, gives a different two-early-norm chart below \(2H\), and leaves the third sum of two squares as a literal additional test, with an odd-23 veto control. Neither construction supplies the bounded mixed denominators used in this theorem. Ordinary-height triples using other coordinates or larger numerator degrees, coefficients, denominators or height windows remain open. [#765](https://github.com/Samsen879/a303656/pull/765) · [#768](https://github.com/Samsen879/a303656/pull/768)

## #1137 quantifiers and #367

The theorem counts tuples with exponent multiplicity in two fixed original label classes on each of the two stated mod-24 slices. The window may be any **fixed** \(1\le u<v\le2\), with \(uX<n\le vX\). Keep \(X^{.280}\le9A\le X^{.284}\), \(X^{.351}\le p\le X^{.355}\), \(b(A)=1\), \(3\nmid A\), actual inert primes \(p<q\), \(n=h+9Apq\) and exact \(\gcd(Apq,|\delta|)=8\). For an absolute \(s_0\) and **fixed** \(0<\alpha<\beta\) with \(s_0\alpha+\beta\le .17\), \(e=\sum(S_\alpha-S_\beta)\asymp_{\alpha,\beta,u,v}X(\log X)^3\). The endpoints give \(Z\gg X^{.361}\), and \(.17<.48\cdot.361\). The marked modulus \(4\ell d\) uniquely encodes the one \(\ell>X^\alpha\), since all splitter primes of \(d\) are \(\le X^\alpha\). This is the step allowing the summed prime-distribution error without a second multiplicity factor. Any tuple in the gap has \(b(m)=0\), and the lower bound is already detected by one mark with \(v_\ell(m)=1\). Fixed window lengths and fixed distinct depths enter the lower constants.

With \(s=\sum S_\alpha\) and \(T_{\mathrm{true}}=\sum b(m)\), the coefficient \(\eta>0\) in the signed aggregate is chosen using the same-window upper bound, independent of \(X\) once parameters are fixed. The two-block minimax over all real scalars, including \(X\)-dependent ones, is exactly \((e/s)T_{\mathrm{true}}\). Signed errors are \(\lambda e\) and \(\lambda(s-e)-T_{\mathrm{true}}\); taking a weighted difference yields the lower bound and \(\lambda=T_{\mathrm{true}}/s\) attains it. Main-order minimax is conditional on main-order **true** mass. A fixed positive scalar already has main-order absolute error on the gap block. This gives neither a centered signed lower bound on true Boolean correlation nor an improved inverse-moment or exception-density certificate. #367 still gives \(224885250841757/10^{18}\) globally and \(227577731963248/10^{18}\) for each fixed mod-216 slice, as normalized asymptotic upper limits. [#1137](https://github.com/Samsen879/a303656/pull/1137) · [#367](https://github.com/Samsen879/a303656/pull/367)

The #1105 and #1110 exact outputs match their published outputs. The complete #1116 generator and exact checker ran in 171.924 s and matched the published rounded matrix SHA-256. The #765, #768 and #1137 finite checks also passed. Run the portable checker with:

    python3 -I -S -B check.py

The [source map](source-map.json), [scope](scope.json), [receipts](receipts/runs.json) and [offline checker](check.py) distinguish full pinned upstream arithmetic from the new algebraic proof, which is written above. The previous scopes of #356, #367, #693 and #765–774 are preserved.
