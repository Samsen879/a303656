# Fixed Legendre–Legendre cancellation on the native small-conductor ray sector

Work in either original phase \(73,181\bmod216\) separately, with \(m=3\bmod5\), the primitive high top \((Q,u)\equiv(659,656)\bmod1080\), \(A=Q^2+u^2\in[X/10^6,X/1000]\), and the exact determinant \(Qw-uz=6\). Set \(a=(Q,u), B=(-w,z), \ell=\det(a,B)=Qz+uw\), and \(D_a=\ell^2+36=A|B|^2\). The two native represented vectors are \(a+B,a-B\), of norms \(m,m+24\). Retain distinct true split anchors \(q,p\in[X^b,2X^b)\), \(\beta/2<b<\beta<1/87\), each missing both norms of the other address. Fix a genuine hit branch and a nonzero isotropic orientation on each side. The private phases use the actual two marked vectors \(v_i,v_j\):
\[
 d_q=\det(v_i,v_j)\bmod q,\qquad d_p=\det(v_i,v_j)\bmod p .
\]
Use the fixed Legendre coefficients \(\chi_q(d_q)\chi_p(d_p)\), with no character averaging or replacement at either anchor.

Let \(H=CX^{2/3}\), \(L=1+\log X\), \(J=[U,V]\subset[X/3,X]\), \(\Delta=V-U\ge(\log\log X)X^{17/20}\), and use \(I_i=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty)\), \(a_{0,i}=A_i+36/A_i-12\). The high-top bulk cut is automatic on these starts. Keep the actual complete Brun weight \(w_i=-y(q_i)P_{q_i}(A_i)(1-R_{q_i}(A_i)/q_i)\). The inherited normalization is \(\mu=\mathbb E_J F_3\asymp H/L^2\), with \(c/L\le w_i\ll(1+\log L)/L\). [Original first mean and weights](../a303656-gap24-native-f3-variance/PROOF.md)

**Result.** On the complete two native ray families specified below, with the exact coupled conductor restriction in Section 2 and \(H/5\le m_j-m_i\le H/3\), the fixed Legendre–Legendre sum is
\[
 O_\epsilon\bigl(\mu^2 X^{-1-b/2+\epsilon}\bigr)
 \tag{1}
\]
uniformly at any two literal real starts \(Z,Z'\in J\). Consequently the same estimate holds for the averaged sharp overlap and its independent-start subtraction. The positive sharp same-start comparator for this sector lies between \(\gg_\epsilon\mu^2 X^{-1-\epsilon}\) and \(O(\mu^2 X^{-1}(1+\log L)^2)\). This gives a power saving relative to the ray sector. It uses a nonseparable arithmetic mask on the actual pair and applies in the bounded-conductor, order-\(X\)-quotient complement. The ray sector is thin compared with the original total \(\mu^2\).

## 1. The actual ray sectors and the Legendre factor to complete

On the two sides use \((c,d)=(2,427),(5,619)\), respectively. The two choices of \(j\), in source then partner order, are \(270,370\) for phase 73 and \(100,540\) for phase 181. Put \(t=dj+2-2c,\ \kappa=t/d\). The native ray is
\[
 Q=cu+d,\qquad w=(tu+6)/d,\qquad z=(tQ+6c)/d,
 \qquad u\equiv656\bmod1080,\quad tu\equiv-6\bmod d .
 \tag{2}
\]
It gives the required top residues, the original determinant, and \((z,w)\equiv(2+jQ,2+ju)\bmod1080\). Substitution gives the two stated phases and \(m=3\bmod5\). The resulting norm is a strictly increasing quadratic for \(u\asymp\sqrt X\), with leading coefficient \(\lambda=(1+c^2)(1+\kappa^2)\). Its derivative on the physical range is \(\asymp\sqrt X\). The tops are primitive since any common coordinate divisor divides 6 and is excluded by the native residues. These tops lie in the actual high-top range whenever \(m\in[X/3,X+H]\) and \(X\) is large. The projected shift tends to the non-half-integral \(\kappa\). For \(\Delta\le X^{7/8}\) its opposite shift stays outside \(J+[0,H]\) when the designated bottom is active.

For every sufficiently large split anchor the chosen isotropic branch imposes just one affine root in \(u\bmod q\) or \(u'\bmod p\). Indeed each split factor of the squared norm is affine along (2). Both affine coefficients are nonzero modulo all but finitely many primes, and their roots cannot coincide except at primes dividing the fixed coefficient cross determinant. Nor does \(Q\) vanish at a hit root outside finitely many primes. For the last assertion the quadratic norm has no real roots whereas the pivot root is real. The finite-prime exclusions are independent of \(X\), including all denominators in (2).

Fix an actual source \(i\) and the two anchors. The source is \(x_i(1,\varepsilon_q\omega_q)\bmod q\), \(\omega_q^2=-1\); the partner is \(x_j(1,\varepsilon_p\omega_p)\bmod p\). At \(q\),
\[
 d_q=-\varepsilon_q\omega_q x_i(v_{j,1}+\varepsilon_q\omega_q v_{j,2})\bmod q .
\]
The final factor is a nonconstant affine function \(F(u')\bmod q\) on the actual partner ray. Its leading coefficient is nonzero away from finitely many primes, as the nonzero real leading vector of the represented leg has nonzero Gaussian norm. At \(p\), the source is fixed and \(x_j\) is constant on the partner's own branch root. Thus \(\chi_p(d_p)\) is constant over the partner progression. After fixing the source, the varying part of the double Legendre sign is exactly \(\chi_q(F(u'))\). Privacy at \(q\), together with the \(q\)-pivot exclusion, removes at most five \(u'\bmod q\) values. On the source side we require privacy at \(p\) and \(\gcd(D_a,qp)=1\), together with both pivot exclusions. The restriction \(q\nmid D_a\) is automatic for large \(q\) on the source hit: the normalized linear coefficient of either norm polynomial lies strictly between those of \(A(u)\) and \(|B(u)|^2\), and all are irreducible real sums of two affine squares over the rationals. The two latter normalized coefficients differ by \(12/(\kappa d)\), so their crossed resultants with the norm are nonzero. For fixed \(i\), the additional exclusions for \(p\) discard only \(O_b(1)\) dyadic primes, as the excluded integers \(D_a Q m_i(m_i+24)\) have polynomial size. [Actual private phase factorization](https://github.com/Samsen879/a303656/pull/3288)

## 2. Exact conductor filtration and completion on the same sharp intervals

For fixed \(i,p\), before the private \(q\)-test, the target parameter is on one progression \(u'=u_0+s n\) of step \(s\asymp p\) from (2) and the marked root at \(p\). Define
\[
 P_i(u')=d_1(\ell'-\ell_i)
        =t_1 A(u')+6((c_1^2+1)u'+c_1d_1)-d_1\ell_i ,
 \tag{3}
\]
where subscript 1 denotes the partner ray. Let \(\mathcal B\) be the fixed primes dividing \(2\cdot1080\,d_1t_1(c_1^2+1)\). We take \(q,p\) outside \(\mathcal B\), which holds for sufficiently large dyads. In the index \(n\), the polynomial (3) has leading coefficient \(A_2=t_1(c_1^2+1)s^2\). At \(\pi\in\mathcal B\) set \(e_\pi=1+v_\pi(2A_2)\); these exponents are bounded independently of \(p\). At least one of \(n=0,1,2\) gives a nonzero value modulo \(\pi^{e_\pi}\), from the second difference \(2A_2\). Fix the class of the least such \(n\) at each \(\pi\) and join them by CRT. This is a deterministic source-dependent restriction with bounded modulus, ensuring bounded bad-prime valuations of \(\ell'-\ell_i\).

Let \(D^\flat\) be the squarefree product of the primes of \(D_a\) outside \(\mathcal B\). As part of the coupled mask require \(\gcd(P_i(u'),D^\flat)=1\). These two requirements give \(G=\gcd(D_a,\ell'-\ell_i)=O(1)\). They are joint in the source and partner, and cannot in general be imposed on two independent row arrays. Expand the latter requirement by the exact finite identity
\[
 {\bf1}_{\gcd(P_i(u'),D^\flat)=1}
   =\sum_{d\mid D^\flat}\mu_{\mathrm{Mob}}(d){\bf1}_{P_i(u')=0\bmod d}.
 \tag{4}
\]
Here \(\mu_{\mathrm{Mob}}\) denotes the Möbius function. Every \(d\) is coprime to \(q,p\) and the fixed bad steps. The quadratic leading coefficient is a unit at each prime of \(d\), so the roots give at most \(2^{\omega(d)}\) progressions of step \(\asymp p d\) after the native hit, the fixed bad restrictions and CRT. The exact time test at the partner is \(Z'<m_j\le Z'+H\). Also require \(H/5\le m_j-m_i\le H/3\), keeping the middle overlap. Since \(M_1(u')\) is increasing on the native range, these cuts and the high-top range intersect in a real interval with the appropriate open or closed endpoints. On a progression of step \(\asymp p d\) it has \(O(H/(\sqrt X\,p d)+1)\) terms.

The character \(\chi_q(F(u'))\) on every such progression has all normalized additive coefficients \(O(q^{-1/2})\). The affine slope remains nonzero modulo \(q\) and the standard complete Gauss sum gives the bound. Removing private and pivot holes changes the complete sum by \(O(1)\). In the optional polynomial \(P_p(A')\), retain the variable \(t_q(A')=y(q)R_q(A')/q\) through the exact decomposition \(P_p=P^{(0)}+t_q P^{(1)}\); the second term can be zero. This local factor changes the complete bound by at most \(O(1)\) when present, using \(t_q=O(1/q)\). At fixed \(p\)-root the anchor factor \(1-R_p(A')/p\) is constant. All remaining optional polynomials, restricted to (2), have normalized additive Fourier norm \(L^{O(1)}\): \(R_\pi(A')=4-2{\bf1}_{A'=0}-{\bf1}_{A'=6}-{\bf1}_{A'=-6}\) at each eligible split prime, and \(A'(u')\) is quadratic. Each equality has at most two residue classes or is constant. The indicator of a class has Fourier norm one, so \(t_\pi\) has norm \(O(1/\pi)\), and the bounded coefficients of the exact squarefree extraction give a product bound. [Original optional Fourier extraction](../a303656-gap24-graded-affine-mean/PROOF.md)

For \(N\) consecutive terms on each progression and any real Fourier twist from those weights, completion on the \(q\)-grid has bound
\[
 O\!\left(q^{-1/2}(N+q\log(2q))\right).
\]
Indeed the coefficient maximum is \(O(q^{-1/2})\) and the translated geometric sums cost \(O(N+q\log(2q))\) after isolating the nearest frequency. This estimate is for the exact integer interval of indices, regardless of the real lower and upper endpoint conventions. Summing (4) costs at most \(3^{\omega(D_a)}=X^{o(1)}\), since \(D_a=O(X^2)\). Also \(q\log q\ll H/(p\sqrt X)\). Thus the total signed weighted partner sum, with the bare own Legendre factor at \(p\) and the unit phase included, is
\[
                   O_\epsilon\!\left(
                  \frac{X^\epsilon H}{p L\sqrt X\sqrt q}\right).
 \tag{5}
\]
The harmless \(L\)-powers, including writing the baseline as \(H/(p L\sqrt X)\), are absorbed by \(X^\epsilon\). This is an incomplete signed sum on the native short physical cut with the true coupled divisor restrictions. No transfer from an independent-start mean is used.

The positive source sum on its actual ray at \(Z\) is \(O(H(1+\log L)/(q L\sqrt X))\), by its genuine \(q\)-root progression. Multiply (5) by this source bound and sum over ordered actual anchor pairs. The sums of \(q^{-3/2}\) and \(p^{-1}\) are \(O(X^{-b/2}/L)\) and \(O(1/L)\). This gives (1) uniformly at \(Z,Z'\) and for each fixed phase. Integrating on the diagonal in the real \(J\) gives the same-start product; integrating \(Z,Z'\) independently gives its independent-start counterpart. In both cases the masks belong to the original pair, and the exact \(I_i\) and \(I_j\) indicators are used.

## 3. Size and geometry of the paid sector

The positive comparator follows from the same progressions with an elementary lower sieve. Place source norms in \(Z+(H/4,H/2]\). Per \(q\), on its native progression there are \(\gg H/(q\sqrt X)\) genuine addresses; then for each source exclude the \(O_b(1)\) dyadic primes dividing \(D_aQm_i(m_i+24)\) and the first anchor itself when choosing \(p\). For every remaining \(p\) and assigned partner branch and orientation, place the partner norm in the interval \(m_i+[H/5,H/3]\), which lies inside the same true start. The base progression after the fixed bad restrictions has \(\asymp H/(p\sqrt X)\) terms in this interval. The \(q\) gate excludes at most five residues; a good prime divisor of \(D^\flat\) excludes at most two. CRT inclusion–exclusion over the forbidden classes has error \(X^{o(1)}\) since the sum of the local numbers of choices is bounded by a fixed constant times \(3^{\omega(D_a)}\). The remaining density is \(X^{-o(1)}\), from the product of the nonzero local survival fractions and the factorial bound on \(\omega(D_a)\). Thus there are \(\gg_\epsilon X^{-\epsilon}H/(p\sqrt X)\) true partners. Using the native \(w_i\gg1/L\) and summing the actual anchors proves the scale claimed after (1). The same source and partner ray counts give its upper bound with the weight envelope. Privacy, the bounded conductor, and the physical gap are present in both bounds.

From (2), along either ray the cross-ordinate satisfies \(\ell/A\to\kappa\) and \(A/m\to(1+\kappa^2)^{-1}\). At middle gap the two different \(\kappa\)'s therefore give \(|\ell'-\ell|\asymp X\), so the actual quotient \(|\ell'-\ell|/G\asymp X\). The top angles tend to \(\arctan(1/2)\) and \(\arctan(1/5)\), and each represented leg modulo \(\pi\) lies in the limit within \(1/99\) of its top angle plus \(\pi/2\). All crossed directions are separated. The top-norm offset and pivot separation are macroscopic on their respective scales, by the distinct limits of \(A/m\) and \(Q/\sqrt m\). Direct substitution gives \(\lambda_0/\lambda_1=5092786451907953/49729795365188666\) in phase 73 and \(698618038685813/105927473072339282\) in phase 181. The numerator times denominator is a nonsquare modulo 5 and 29 respectively. Thus with \(u'/u=\sqrt{\lambda_0/\lambda_1}+O(H/X)\), the directions of both the top and bottom differences tend to quadratic irrational slopes, which are nonconstant rational linear-fractional transforms of this ratio. A rational slope of denominator \(k\) approximates a fixed quadratic irrational with error at least \(c/k^2\), by evaluating its integer quadratic polynomial. Here the error is \(O(X^{-1/3})\), so both primitive displacements are \(\gg X^{1/6}\). This verifies that the comparison is made in the large-displacement, small-conductor complement rather than in a previously aligned sector.

## Scope and controls

The signed advance is for the specified rays and the exact conductor sieve. The two-start estimate is pointwise there, and its covariance conclusion uses the actual real-start integral. The unconditioned fixed Legendre–Legendre covariance and the full unsigned \((215/112)\mu^2\) threshold remain open. [Previous same-start character result](https://github.com/Samsen879/a303656/pull/3290)

Run the adjacent standard-library script with python3 -I -B verify.py. It keeps the two native phases and exact weights, solves the fixed bad classes, verifies a genuine nontrivial conductor-pruning congruence, and checks actual middle-band fixed-character overlaps and the two literal atoms. It also constructs six translated same-sign native cohorts for the same fixed Legendre tests. In that deliberately selected family the exact same-start sum dominates the independent-start term. It is a control on sign-selective subfamilies, distinct from the complete ray cancellation in (1).

Local source pins.

- Private-anchor phases and bounded conductor ray construction. 4302914a8411f5255017fcf2bd1dad8e3b82ab8c233c87a054aa84d29a3a6c00
- Native split characters. 192153145c67fef2abac5f79c32a65c00b41a08f087af5791d3bf4b30fd49ba5
- Same-start characters. e7ce8f943d00cbd3221c0be710507f6472f4500a3604a874882182d08dc04b6f
