# Cross-ray Legendre cancellation with a fixed minor and bottom coordinate

Use either of the original phases 73 and 181 modulo 216, with \(m=3\bmod5\). The native chart has
\[
 a=(Q,u)\equiv(659,656)\pmod {1080},\quad
 0<u<Q,\quad A=|a|^2\in[X/10^6,X/1000],\quad
 B=(-w,z),\quad Qw-uz=6 .
\]
The two legs \(v_0=a+B,\ v_{24}=a-B\) have norms \(m,m+24\). Work with the inherited \(H=CX^{2/3}\), \(L=1+\log X\), real \(J=[U,V]\subset[X/3,X]\), and \((\log\log X)X^{17/20}\le V-U\le X^{7/8}\). Keep the real hit support
\[
 I_i=J\cap[m_i-H,m_i)\cap[A_i+36/A_i-12+H,\infty).
\]
The anchor dyad is \([X^b,2X^b)\) of split primes, with \(\beta/2<b<\beta<1/87\). Retain the actual hit branch and its nonzero marked leg. Keep the original Brun weight \(w_i=-y(q_i)P_{q_i}(A_i)(1-R_{q_i}(A_i)/q_i)\). The pinned inputs give \(w_i\gg 1/L,\ w_i\ll(1+\log L)/L\), and \(\mu=\mathbb E_J F_3\asymp H/L^2\), for each phase. Degenerate own marks have pointwise mass \(O(\mu(1+\log L)X^{-b})\). The preceding short-window two-bottom pruning allows the source to use one-bottom rows of mean \((1-o(1))\mu\).

## Result and scale

Fix
\[
 b<\alpha<1/6-3b/2,\quad D=X^\alpha,\quad
 \gamma=\min\{b/2,\ 1/6-3b/2-\alpha\}>0,\quad
 \tau=X^{-1/2}D/\log D .
\]
The source ranges over all eligible original rows. The partner uses the fibres below, with one specified genuine branch and isotropic orientation, distinct private anchors, and optional middle spacing \(|m'-m|\in[H/5,H/3]\). Here we impose that spacing. There is no bounded-conductor condition. Write \(s_{ij}=\chi_q(\det(v_i,v_j))\chi_p(\det(v_i,v_j))\), for the actual source and partner marked legs. The following bounds hold:

- For each actual source and every real partner start \(Z'\in J\), its signed conditional partner sum is \(O_\epsilon(\mu\tau X^{-\gamma+\epsilon})\).
- At every real same start for which the source is active, its unsigned conditional partner sum lies between constants times \(\mu\tau\) and \((1+\log L)\mu\tau\).
- Averaging over the actual two-cut products, the positive same-start mass lies between constants times \(\mu^2\tau\) and \((1+\log L)\mu^2\tau\). The fixed Legendre–Legendre sum and its independent-start subtraction are both \(O_\epsilon(\mu^2\tau X^{-\gamma+\epsilon})\).

For \(\alpha=1/8\) this pays a sector of positive mass \(\mu^2 X^{-3/8+o(1)}\) with relative saving \(X^{-b/2+\epsilon}\). This sector lies on the singleton side of the previous obstruction. The grouping here crosses the old rays before taking an absolute value. The mass comparison and the signed estimate concern this sector; they leave the unrestricted signed covariance open.

## 1. Exact fibres and the native endpoints

Let \(E=1080\) and \(j=370\) for phase 73, \(j=540\) for phase 181. Use every prime \(r\in[D,2D)\) with \(r\equiv41\bmod1080\). Set \(u=16r\), \(U_0=u/2=8r\). For each \(r\), use the integers \(h\equiv1\bmod E\) such that \(|h/U_0+1/4|<1/100\) and \((h,r)=1\). Define
\[
 w=ju+2h,\qquad \kappa=w/u,\qquad
 Qh\equiv3+u\pmod{E U_0},\qquad z=(Qw-6)/u .
 \tag{1}
\]
We have \(u\equiv656\bmod E\), and \(h\) is a unit modulo \(EU_0\) since it is a unit modulo \(E\), 8 and \(r\). Thus (1) prescribes one \(Q\) progression of step \(EU_0\). It gives \(Q\equiv659\bmod E\) and \(z=jQ+(Qh-3)/U_0\equiv jQ+2\bmod E\), with \(w\equiv ju+2\bmod E\). Substituting these gives \((m\bmod216,m\bmod5)=(73,3)\) or \((181,3)\) respectively. The chart is primitive because a common divisor of \(Q,u\) divides 6, and \(Q\equiv659\bmod1080\). Distinct fibres give distinct \((u,w)\) and hence separate actual rows. The labels for the anchors still count separately.

On the relevant positive branch of the exact norm polynomial,
\[
 m(Q)=(1+\kappa^2)(Q^2+u^2)-12\kappa Q/u+36/u^2-12 ,
 \qquad m'(Q)=2(1+\kappa^2)Q-12\kappa/u . \tag{2}
\]
At \(m\in[X/3,X+H]\) we have \(Q\asymp\sqrt X\), \(m'(Q)\asymp\sqrt X\), and \(A/m=(1+\kappa^2)^{-1}+o(1)\) uniformly. Both extreme \(j\)'s are strictly inside the top band. The extra bulk atom in \(I_i\) is automatic for the partner. As \((Qz+uw)/A=\kappa+O(1/(u\sqrt X))\) stays away from half-integers, any other determinant bottom is \(B+k a\), \(k\in\mathbb Z\setminus\{0\}\), whose norm differs by \(\gg X\). Thus there is one possible partner bottom in \(J+[0,H]\). For any fixed old slope \(c\), \(Q-cu\asymp\sqrt X\). Distinct \(Q\)'s at fixed \((u,w)\) have distinct old ray indices \(Q-cu\). This is especially true after any of the anchor and real interval cuts. 

For fixed source \(i\) and partner start \(Z'\), intersect \(Z'<m'\le Z'+H\) with \(|m'-m_i|\in[H/5,H/3]\) and the bulk and top cuts. By (2) this is at most two real intervals of \(Q\), with each endpoint retaining its actual inclusion. For \(Z'=Z\) and \(Z<m_i\le Z+H\), either \(m_i+[H/5,H/3]\) or \(m_i-[H/5,H/3]\) lies entirely in the sharp partner window. That interval has \(Q\)-length \(\asymp H/\sqrt X\).

## 2. Private coordinates and the completion before summing fibres

Fix the actual source, with anchor \(q\), and its nonzero marked vector \(v_i=x_i(1,\varepsilon_i\omega_q)\bmod q\), \(\omega_q^2=-1\). The partner at anchor \(p\) takes one of its actual legs and the specified orientation \(v_j=x_j(1,\varepsilon_j\omega_p)\bmod p\). The two legs of (1) are
\[
 (Q-w,\,\kappa Q+u-6/u),\qquad (Q+w,\,-\kappa Q+u+6/u).
\]
Require \(q\nmid u(u^2+w^2)\). At \(p\) impose the same exclusion and avoid primes dividing the partner leg's affine coefficient determinant or the numerator of its norm at \(Q=0\). The coefficient determinants are \((u^2+w^2\mp6)/u\); the norm at \(Q=0\) is \(w^2+(u\mp6/u)^2>0\). This costs \(O_b(1)\) primes per actual fibre. Also require \(p\ne q\) and that it miss \(m_i(m_i+24)Q_i\). There are only \(O_b(1)\) further exclusions per source, since all the excluded nonzero integers have polynomial size. These exclusions, and \(p\nmid E\) for large \(X\), ensure the actual hit and orientation are one nondegenerate affine root modulo \(p\), with nonzero pivot. The exact partner progression now has step \(E U_0p\).

On this progression the factor \(\chi_p(\det(v_i,v_j))\) is constant and nonzero. At \(q\) use the exact coordinate
\[
 Y(Q)=v_{j,1}+\varepsilon_i\omega_q v_{j,2}\pmod q,\qquad
 \det(v_i,v_j)=-\varepsilon_i\omega_q x_iY(Q)\pmod q .
 \tag{3}
\]
Its slope \(1\pm\varepsilon_i\omega_q\kappa\) is nonzero since \(q\nmid u^2+w^2\). The step \(E U_0p\) is a unit modulo \(q\). The privacy test \(q\nmid m'(m'+24)\) and partner pivot test \(q\nmid Q\) together omit at most five \(Q\) classes, since both norm polynomials are quadratic with nonzero leading coefficient. The surviving \(Y\)'s are nonzero. No averaging over characters has been used.

For the weights retain the optional variable at \(q\) by the exact split \(P_p=P^{(0)}+t_q P^{(1)}\), \(t_q=O(1/q)\). The two normalized additive Fourier maxima of \(\chi_q(Y)\) with the omitted classes and factors \(1,t_q\) are \(O(q^{-1/2})\). Indeed the complete Gauss sum has size at most \(\sqrt q\), the omitted classes cost \(O(1)\), and the total magnitude of the \(t_q\)-weighted complete sum is \(O(1)\). Every other optional variable restricted to the progression has Fourier norm \(O(1/\pi)\) on its field, by expressing \(R_\pi(A')=4-2\,1_{A'=0}-1_{A'=6}-1_{A'=-6}\) as quadratic root-class indicators or constants. This gives \(L^{O(1)}\) for the full signed optional polynomial using its original squarefree coefficients, as in the pinned fixed-ray Fourier input. The anchor factor at \(p\) is constant. For \(N\) consecutive exact indices, the geometric sum with an arbitrary real Fourier twist costs \(O(N+q\log(2q))\) after isolating the nearest frequency on the \(q\)-grid. Hence at fixed \((u,w,p)\) the signed conditional sum satisfies
\[
 \ll_\epsilon \frac{X^\epsilon}{L}
       \left(\frac{H}{p u\sqrt X\sqrt q}+\sqrt q\log(2q)\right)
 \ll_\epsilon \frac{H}{p u\sqrt X L}\,X^{-\gamma+\epsilon}.
 \tag{4}
\]
In the first bound \(N=O(H/(p u\sqrt X)+1)\), counted with the exact endpoints. The second bound uses \(u\asymp D,\ p,q\asymp X^b\). All \(N\) terms under (4) vary \(Q\) and hence traverse distinct old singleton rays. It is a completion of the residue coordinate \(Y\) across those rays.

## 3. Uniform positive mass and the same-start comparison

For any fixed \(q\), at most one prime \(r\) is ruled out by \(q\mid u\). For the other \(r\)'s the admissible \(h\)'s run through an interval of length \(\asymp r\) with step \(E\). Avoiding \(q\mid u^2+w^2\) excludes at most two residues modulo \(q\). Avoiding multiples of \(r\) excludes \(O(1)\) points. Since \(r/q\to\infty\), the number of remaining \(h\)'s is \(\asymp r\), uniformly in the source anchor. The prime number theorem for the fixed split or fixed reduced progressions gives
\[
 \sum_{\text{allowed fibres at }q}\frac1u\asymp\frac{D}{\log D},
 \qquad \sum_{\text{allowed }p}\frac1p\asymp L^{-1}
\]
with the second sum for each fibre and actual source, after the \(O_b(1)\) exclusions. On the same-start subinterval in Section 1 the genuine partner progression has \(\asymp H/(p u\sqrt X)\) terms. The \(q\)-gates omit at most \(5(N/q+1)\). This leaves \(\gg H/(p u\sqrt X)\), since \(1/6-b-\alpha>0\). The weight bounds give the stated conditional upper and lower estimates. Summing (4) over the same admissible partner fibres and anchors gives the conditional signed estimate, without a sign assumption on any one fibre. The first mean, after the stated source deletion, gives the averaged same-start mass. The signed bound holds on the product of the two real starts. Multiplying by the source weight and indicator and integrating on the real diagonal or independently proves both claims. These integrations preserve the half-open sharp atoms.

## 4. The fixed-\((u,w)\) method has its own full-pool obstruction

On any actual partner in the full private sharp pool, hold \(u,w\) fixed, now allowing all admissible residues and signs. The exact relation \(wQ\equiv6\bmod u\) implies \(\gcd(u,w)\mid6\), and the spacing of admissible \(Q\)'s is at least \(u/6\) before any anchor condition. Formula (2) holds for the true signed \(\kappa=w/u\) in this larger chart. Since \(2|\kappa|\le1+\kappa^2\), it gives \(m'(Q)\ge2(1+\kappa^2)(Q-3/u)\gg\sqrt X\) on the chart and between any two admissible pivots with the same \(u,w\). Thus a sharp \(H\)-window admits at most one pivot in each such fibre for \(u>X^{2/9}\), for every real start and with either sharp endpoint coincident with an integer.

For \(u\le X^{2/9}\), the native partner angle is \(O(X^{-5/18})\), since \(Q\gg\sqrt X\). The pinned angular incidence bound (2) of the angular proof shows that the whole small-minor sector, even before the new filters, has averaged positive same-start mass \(O_\epsilon(\mu^2 X^{-1/18+\epsilon}L(1+\log L))\). The new signed result improves the estimate on its own selected sector relative to that sector's actual mass. The angular estimate already makes the sector negligible on the full scale.

For the full private pool, the inherited positive prunings of equal anchors, nonprivate directions, degenerate own hits and old pivot collisions leave averaged sharp mass at least \((1-o(1))\mu^2\) by \(\mathbb E_J F_3^2\ge\mu^2\). The same holds after excluding the small-minor sector by the angular bound. This last assertion is on the full private pool, with no middle-spacing requirement. At the remaining real-start points, taking absolute values individually over fixed-\((u,w)\) groups at fixed source and partner anchor gives exactly the positive sharp mass on that part. The corresponding obstruction is to the order of summation that takes absolute values pointwise before summing these fibres. It leaves open signed coupling of different fibres or cancellation after integrating the two sharp terms.

## 5. An operator test sufficient on the complementary pool

For any proposed complementary ordered pair mask \(M(i,j)\), keep the actual \(q,p\), branch, orientation, and both privacy gates. At fixed source \(i\) and fixed \(p,\varepsilon_j\), define the weighted matrix \(R^{i,p,\varepsilon_j}_{x,y}(Z')\) by grouping partner entries with \(x=v_{j,1}\bmod p\) and \(y=Y(Q)\bmod q\), adding exactly \(M(i,j)w_j{\bf 1}_{I_j}(Z')\). The normalized variables run over \(\mathbb F_p^\times,\mathbb F_q^\times\). For this group the signed sum is a constant sign times
\(\sum_{x,y}R_{x,y}\chi_p(x)\chi_q(y)\). The constant sign uses (3) and \(\det(v_i,v_j)=\varepsilon_j\omega_p x(v_{i,1}+\varepsilon_j\omega_p v_{i,2})\bmod p\). This identity preserves nonseparable masks inside the matrix, including any previously removed conductor or geometric classes. It does not follow from either one-coordinate unsigned marginal.

Let \(g_i(Z')\) be the sum of these actual signed groups, equivalently \(\sum_jM(i,j) w_j{\bf 1}_{I_j}(Z')s_{ij}\), and \(\bar g_i=\mathbb E_{Z'\in J}g_i(Z')\). A sufficient complementary estimate is
\[
 \frac1{|J|}\int_J\sum_i w_i{\bf 1}_{I_i}(Z)
       |g_i(Z)-\bar g_i|^2\,dZ=o(\mu^3). \tag{5}
\]
Cauchy–Schwarz for the positive source measure, of mass \(O(\mu)\), then bounds the complementary centered fixed Legendre–Legendre sum by \(o(\mu^2)\). Our sector satisfies (5) with \(O_\epsilon(\mu^3\tau^2 X^{-2\gamma+\epsilon})\). The proof does not give (5) for the remaining partner fibres. In that range the actual progression can be too short for the \(q\)-completion in (4), and the complementary kernel would need further arithmetic or cross-fibre cancellation. Even the full fixed-character bound would be a signed statement, separate from the unsigned Boolean overlap threshold.

Run `python3 -I -B verify.py` for exact checks with both phases, true anchors, original optional weights, distinct singleton rays, a native large-minor singleton in the new grouping, and both real atoms. The finite checks are on consecutive native packets within sharp windows.

Local source pins

- [Singleton-ray obstruction](https://github.com/Samsen879/a303656/pull/3306) · 809a34791939ac95bfb5e377702a085c6af239ecc96d5af86ab3efe2d4c14a78
- [Fixed-ray optional Fourier argument and original weight bounds](https://github.com/Samsen879/a303656/pull/3301) · 96741f85fe700a0f586405440f28cf4357d7c10358b73034d046175a3d454dea
- [Private anchors and own-vector degeneracy pruning](../a303656-gap24-private-anchor-phases/PROOF.md) · 4302914a8411f5255017fcf2bd1dad8e3b82ab8c233c87a054aa84d29a3a6c00
- [Native angular result and short-window two-bottom pruning](../a303656-gap24-macroscopic-overlap/PROOF.md) · 657d4cfcc76116928ed878072fd3e20dde95c9ce37266cb078138e7f98a99426

- [Positive sharp-pool prunings](../a303656-gap24-partial-crt-cells/PROOF.md) · 764960563db104c0bcadc4507854d5276b6c59235fffa605f62d69faef50e336
