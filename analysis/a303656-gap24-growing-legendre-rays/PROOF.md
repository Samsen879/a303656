# Growing ray panels and the singleton obstruction for native Gap 24

Work separately in the original phases 73 and 181 modulo 216 and with norm residue 3 modulo 5. Use the primitive high-top chart
\[
 a=(Q,u)\equiv(659,656)\pmod {1080},\qquad
 0<u<Q,\quad A=|a|^2\in[X/10^6,X/1000],
 \quad B=(-w,z),\quad Qw-uz=6.
\]
The two norms are \(m=|a+B|^2=A+|B|^2-12\) and \(m+24=|a-B|^2\). Set \(\ell=Qz+uw\), \(D_a=\ell^2+36\), \(H=CX^{2/3}\), \(L=1+\log X\), and \(J=[U,V]\subset[X/3,X]\) with \((\log\log X)X^{17/20}\le V-U\le X^{7/8}\). The real hit support of a row is
\[
 I_i=J\cap[m_i-H,m_i)\cap[A_i+36/A_i-12+H,\infty).
\]
Use the original distinct split anchors \(q,p\in[X^b,2X^b)\), \(\beta/2<b<\beta<1/87\), and genuine hit marks, each missing the other row's two norms. Retain the signed determinant test \(\chi_q(\det(v_i,v_j))\chi_p(\det(v_i,v_j))\), where \(v_i,v_j\) are the actual marked legs and each \(\chi\) is Legendre. The actual positive weight is \(w_i=-y(q_i)P_{q_i}(A_i)(1-R_{q_i}(A_i)/q_i)\) with the original signed optional polynomial. Use \(c/L\le w_i\ll(1+\log L)/L\) and \(\mu=\mathbb E_J F_3\asymp H/L^2\) from the pinned inputs.

**Panel theorem.** Fix \(0<\theta<1/6-3b/2\), put \(D=X^\theta\), and let
\[
 \gamma=\min\{b/2,\,1/6-3b/2-\theta\}>0.
\]
On the ordered panel and exact coupled mask below, the unsigned weighted sharp same-start mass, also at each real \(Z\in J\), is between
\[
 \gg_\epsilon\mu^2X^{-1-\epsilon}(D/\log D)^2
 \quad\text{and}\quad
 \ll\mu^2X^{-1}(D/\log D)^2(1+\log L)^2 .
 \tag{1}
\]
The signed two-start sum is \(\ll_\epsilon\mu^2 X^{-1-\gamma+\epsilon}(D/\log D)^2\) for every real \(Z,Z'\in J\), including \(Z=Z'\). This yields the same bound for independent-start centering with the original pair mask. In particular \(\theta=1/8\) gives relative mass \(X^{-3/4+o(1)}\) on the \(\mu^2\) scale and a power saving \(X^{-b/2+\epsilon}\) relative to the panel up to subpower factors. The mass grows polynomially over the fixed-ray result. The disjoint union of this panel with the old fixed pair sector (under its own unchanged coupled filter) obeys the same estimates. This gives a literal extension of the old sector. The extension keeps each original ordered pair and adds the ordered panel pairs.

**Obstruction.** In the full private sharp pool, group the partner by a fixed integral slope \(c\ge2\) as below. Averaged over the same real \(J\), at least \((1-o(1))\mu^2\) of positive same-start mass has singleton partner fibres, even before imposing the partner anchor. Summing absolute values of the pointwise individually completed signed fibres pays this mass in full. This statement addresses that summation order. Signed averaging across fibres or across starts remains possible.

## 1. The ordered native panel

Use \(E=1080\), \(c=2\) on the source, \(c=5\) on the partner. For both use primes \(D\le d<2D\), \(d\equiv659-656c\bmod E\). Let \(j=270,370\) on the two sides in phase 73, and \(j=100,540\) in phase 181. Take every \(t\equiv dj+2-2c\bmod E\) with \(|t/d-(j-1/4)|<1/100\). The ratio is between consecutive integers, so \(\gcd(d,t)=1\). With \(\kappa=t/d\), use
\[
 Q=cu+d,\quad w=(tu+6)/d,\quad z=(tQ+6c)/d=cw+t,\quad
 u\equiv656\bmod E,\quad tu\equiv -6\bmod d. \tag{2}
\]
The \(E\)-congruences imply \(z\equiv jQ+2,\ w\equiv ju+2\bmod E\), giving \((m\bmod216,m\bmod5)=(73,3)\) or \((181,3)\) as specified. The top is primitive since \(Qw-uz=6\) and neither 2 nor 3 divides \(Q\). Each native row has a unique ray on its assigned side, as \(d=Q-cu,\ t=z-cw\). Anchor labels remain separate.

On \(m\in[X/3,X+H]\) the derivative of \(m(u)\) is \(\asymp\sqrt X\), with constants uniform over this panel. Indeed the exact derivative is
\[
 m'(u)=2(1+\kappa^2)(cQ+u)+12\kappa(c^2+1)/d. \tag{3}
\]
Also \(Q,u\asymp\sqrt X\), \(m/A=1+\kappa^2+o(1)\) uniformly, and all these rows lie strictly in the high-top band. In particular \((1+540^2)^{-1}/3>10^{-6}\) and \((1+99^2)^{-1}<10^{-3}\) give a margin at both extremes. The bulk atom is automatic at allowed starts. The projected ratio \(\ell/A=\kappa+O(1/(d\sqrt X))\) stays separated from \(\frac12\mathbb Z\). Every other bottom adds \(k a\) to \(B\), \(k\in\mathbb Z\setminus\{0\}\), and changes \(m\) by \(A k(2\ell/A+k)\), of absolute size \(\gg X\) uniformly. Thus a ray hit in \(J+[0,H]\) selects the unique bottom in that interval. In the middle gap \(m_j-m_i\in[H/5,H/3]\), the two disjoint ratio ranges give \(|\ell_j-\ell_i|\asymp X\) because \(\ell/m=\kappa/(1+\kappa^2)+o(1)\), strictly decreasing in these ranges. Likewise the top-norm separation is of order \(X\).

Fix one hit branch (norm \(m\) or \(m+24\)) and one orientation on each side. At an own split anchor the specified isotropic line is one affine condition in \(u\) over the field. Exclude anchors dividing the denominators, the norm of the leading vector of either leg, and the resultant of that norm polynomial with \(Q\) or with \(A,|B|^2\) where needed. These are nonzero rational quantities with numerator and denominator \(X^{O(1)}\) uniformly. The affine vectors for \(A,|B|^2\) span the plane, with determinants of the linear and constant coefficient vectors equal to \(-d,-\kappa^2 d\) with \(B=(-w,z)\). For either leg the determinant is \(-d(1+\kappa^2)\pm6(c^2+1)/d\), nonzero here. Their norms are thus irreducible quadratics over the rationals. The normalized linear coefficients of \(A\) and \(|B|^2\) differ by \(12/(\kappa d)\), and that of \(m\) and \(m+24\) is strictly between them. This proves the asserted nonzero resultants, including the linear pivot whose root is real. One may also exclude primes dividing the determinant for either leg to ensure its two line roots differ. Each exclusion costs \(O_b(1)\) primes in the actual dyad for an individual ray. In particular exclude \(q\) bad for the partner's private linear factor, by the same leading norm. Choose \(q\) first from anchors good for both rays, then actual source rows at its hit root, then \(p\) good for the partner, distinct from \(q\), and missing \(D_a Q m_i(m_i+24)\). The last product has size \(X^{O(1)}\) and is nonzero. It discards \(O_b(1)\) choices of \(p\) per actual source. This order proves a lower bound with these exclusions even though they depend on the rays and source.

## 2. Coupled sieve with a fixed bad part even as \(d,t\) grow

For fixed source \(i\) and two anchors, write the partner's own hit progression as \(u'=u_0+d\Lambda n\), \(\Lambda=E p\), with \(t u_0\equiv-6\bmod d\). The polynomial \(F(n)=\ell'-\ell_i\) has integral coefficients. The quadratic and linear coefficients are, for the partner's \(c,d,t\),
\[
 a_2=t(c^2+1)d\Lambda^2,\qquad
 a_1=\Lambda\big[2t(c^2+1)u_0+2tcd+6(c^2+1)\big]. \tag{4}
\]
This follows from \(d\ell'=t A'+6((c^2+1)u'+cd)\); the constant is integral by (2). Take the fixed set \(\mathcal B\) of primes dividing \(6E(c^2+1)\). For all sufficiently large \(X\), \(d,p,q\) miss this finite set. If \(\pi\notin\mathcal B\), \(\pi\mid D_a\), then \(\pi\ne p,q\) by the source gates. If \(a_2\) vanishes modulo \(\pi\), either \(\pi\mid t\) and \(a_1\equiv6(c^2+1)\Lambda\), or \(\pi=d\) and \(a_1\equiv-6(c^2+1)\Lambda\), both nonzero. The second conclusion uses the actual division condition \(tu_0\equiv-6\bmod d\). Thus even these primes have at most two roots. In this particular panel \(d\equiv3\bmod4\), so it cannot in fact divide \(D_a\) for \(d>3\). The calculation at \(d\) also checks that the integral polynomial retains the division digit.

For each \(\pi\in\mathcal B\) write \(f=v_\pi(6(c^2+1))\) and \(e=1+v_\pi(2)+v_\pi(c^2+1)+2v_\pi(E)+f\), fixed independently of everything else. If \(v_\pi(t)\le f\), the second difference \(2a_2\) has valuation \(<e\); otherwise \(a_1\) has valuation \(v_\pi(E)+f\), while \(a_2\) has strictly higher valuation. In the latter case the first difference \(a_1+a_2\) has valuation \(<e\). Hence at least one of \(n=0,1,2\) has \(F(n)\not\equiv0\bmod\pi^e\). At each bad prime restrict to the class of the least such index modulo \(\pi^e\). On top of these fixed-power classes impose \(\gcd(F(n),\prod_{\pi\mid D_a,\,\pi\notin\mathcal B}\pi)=1\). This exact source-dependent mask leaves \(G=\gcd(D_a,\ell'-\ell_i)\) bounded by a fixed constant, so the surviving conductor quotient \(|\ell'-\ell_i|/G\asymp X\).

Expand the good-prime mask by Möbius and CRT. Its terms at divisor \(r\) have at most \(2^{\omega(r)}\) progressions, each with step in \(u'\) equal to \(d E p r\) times the fixed bad-prime modulus. All steps are units modulo \(q\). The exact number of integer indices per progression is \(O(H/(p d\sqrt X\,r)+1)\) on the sharp cut
\[
 Z'<m_j\le Z'+H,\qquad m_i+H/5\le m_j\le m_i+H/3 .
\]
The monotonicity in (3) makes this a literal interval of indices with the stated inclusions. Nothing has been rounded to a period.

## 3. Signed completion and summing ray counts

At \(q\) the source's own marked leg is \(x_i(1,\varepsilon_q\omega_q)\) with \(\omega_q^2=-1\); its determinant factor is
\( -\varepsilon_q\omega_q x_i(v_{j,1}+\varepsilon_q\omega_q v_{j,2})\).
On the actual partner progression the last parenthesis is a nonconstant affine function modulo \(q\), by the excluded leading norm. The factor at \(p\) is constant on the partner hit root. The partner's privacy and pivot at \(q\) remove at most five residue classes. The exact optional polynomial splits as \(P^{(0)}+t_q P^{(1)}\) at \(q\), where \(t_q=O(1/q)\). Consequently the normalized Fourier coefficients at \(q\) of the varying Legendre factor, times the private gates and either \(1\) or \(t_q\), are \(O(q^{-1/2})\) by the complete Gauss sum and the \(O(1)\) changes in unnormalized sums.

For completeness, the other optional primes have Fourier norm \(O(1/\pi)\) for their own \(t_\pi=y(\pi)R_\pi(A')/\pi\), since \(R_\pi=4-2\,1_{A'=0}-1_{A'=6}-1_{A'=-6}\) over their field, and each equality on an affine progression gives at most two residues or a constant. The coefficients of the exact squarefree extraction have absolute value at most one, yielding total normalized Fourier norm \(L^{O(1)}\). This bound also applies to the two exact groups after separating \(q\). The anchor factor \(1-R_p(A')/p\) is constant at the selected \(p\)-root. The finite geometric sum of each real twist against the \(q\)-grid costs \(O(N+q\log(2q))\) on the actual \(N\) consecutive indices. These facts give the signed partner bound per ray
\[
 \ll_\epsilon\frac{X^\epsilon}{L}\left(
          \frac{H}{p d\sqrt X\sqrt q}+\sqrt q\log(2q)\right).
 \tag{5}
\]
Here \(\sum_{r}2^{\omega(r)}\le 3^{\omega(D_a)}=X^{o(1)}\), since \(D_a=O(X^2)\), absorbs all sieve and bounded Fourier losses. Relative to the positive row scale \(H/(p d\sqrt X L)\) the two powers are \(X^{-b/2}\) and \(X^{-(1/6-3b/2-\theta)}\) up to logs. This is why one can allow a range wider than the condition that each progression's base length exceed \(q\).

For fixed source ray and \(q\) the positive source sum is \(O(H(1+\log L)/(q d\sqrt X L))\); the same upper bound holds for the corresponding unsigned partner sum with anchor \(p\). The additive \(+1\) in counting each base progression is absorbed since \(H/(p d\sqrt X)\) has a positive power of \(X\). In either panel,
\(\sum_{\mathrm{rays}}1/d\asymp D/\log D\): each prime \(d\) offers \(\asymp d\) choices of \(t\) and the prime number theorem in the fixed reduced progression gives \(\asymp D/\log D\) such primes. Both true split-anchor reciprocal sums are \(\asymp1/L\). Multiply (5) by the source bound before summing the two ray indices and anchors. This gives the signed theorem. All weights, determinant phases and source-dependent masks stay inside the two-start product, so its real diagonal integral and independent integral obey the claimed estimate.

For the lower bound, at a given \(Z\) choose all source rows with norm in \(Z+(H/4,H/2]\), at their exact hit root. For each eligible anchor this yields \(\gg H/(q d_0\sqrt X)\) rows. Each source then uses precisely the order of good \(p\) choices in Section 1 and the partner's own progression with norm in \(m_i+[H/5,H/3]\), lying in the same sharp window. The bad classes have fixed joint modulus. At good primes the lost residue fractions are at most \(2/\pi\) and at \(q\) at most \(5/q\). They have product survival \(X^{-o(1)}\): all the good primes here are at least 7, and \(\omega(D_a)=o(\log X)\). Inclusion-exclusion counts the survivors within an additive \(X^{o(1)}\). Since the base partner length has a fixed positive power of \(X\), this keeps \(\gg_\epsilon X^{-\epsilon}H/(p d_1\sqrt X)\) partners per ray and anchor. The pinned lower weight, the two ray sums, and the two reciprocal anchor sums now give (1).

## 4. Why individual ray completion cannot cover positive-scale mass

For an arbitrary actual native partner in the chart and a fixed integral \(c\ge2\), put \(d=Q-cu,\ t=z-cw\), with no sign restriction. Then \(dw-tu=6\), so any nonempty fibre with \(d\ne0\) has \(\gcd(d,t)\mid6\). At fixed \(c,d,t\) equation (2) is still exact except that the panel congruences on \(d,t\) are unnecessary. Its integer \(u\)'s have spacing at least \(|d|/6\), already without the partner's anchor. Formula (3) still holds for negative \(d\) or \(\kappa\). On the chart \(cQ+u\gg\sqrt X\), and \(2|\kappa|\le1+\kappa^2\), so the negative part of the correction in (3) cannot affect \(m'\gg\sqrt X\) for \(|d|\ge1\) and large \(X\). Between two chart parameters the same lower bound holds because \(Q>u>0\) is an interval constraint and \(A\) is increasing. Two points in the same sharp window therefore differ by \(O(X^{1/6})\) in \(u\). For \(|d|>X^{2/9}\) each ray supplies at most one actual row at every real start, also when endpoints land on atoms.

On \(|d|\le X^{2/9}\), including \(d=0\), the angle \(\arctan(u/Q)\) lies in a fixed band of width \(O(X^{-5/18})\) around \(\arctan(1/c)\), since \(Q\gg\sqrt X\). Apply the pinned original angular incidence (2), with this partner restriction for each source. Its same-start positive overlap bound is
\[
 O_\epsilon\big(\mu^2 X^{-1/18+\epsilon}L(1+\log L)\big)=o(\mu^2).
\]
This comparison is for the full physical start average. Its scope includes the one-bottom private pools. For the complementary mass use \(\mathbb E_J F_3^2\ge\mu^2\) and the previously paid positive prunings of equal anchors, nonprivate directions, degenerate own hits and pivot collisions. The earlier two-bottom pruning is available on the stated short \(J\). This leaves \((1-o(1))\mu^2\) or more outside the thin strip on the private sharp pool. No claim about the mass of the bounded-\(G\) filter on the entire pool is needed or made.

Fix a source, actual partner anchor and its hit mark. For any of the singleton fibres at a specific start the absolute value of the fibre's signed sum equals its unsigned sharp mass, since both private character factors are nonzero. Summing absolute fibre bounds pointwise and then integrating accordingly incurs at least \((1-o(1))\mu^2\) on this pool. The same argument holds for a fixed finite list of slopes, since the union of the corresponding thin angle bands still costs \(o(\mu^2)\). The obstruction does not constrain operations that couple different rays before absolute values, or average a signed fibre across starts before charging it.

## Replay and scope

Run the adjacent standard-library script with `python3 -I -B verify.py`. It checks multiple native rays per side in each phase, the demanding good-prime digit \(\pi=d\), the bad-prime high-valuation branch, exact double Legendre weights and both time atoms, and re-expresses an actual partner as a wide-spacing singleton at a distinct fixed slope. It verifies a finite collection of native controls. The panel estimates and the full-pool scale comparison follow from the proof above. The full signed covariance and the unsigned Boolean threshold remain open.

Local source pins.

- Fixed-ray proof including the Brun Fourier and private gate inputs. [Proof](https://github.com/Samsen879/a303656/pull/3301) · 96741f85fe700a0f586405440f28cf4357d7c10358b73034d046175a3d454dea
- Original physical angular bound (2) and two-bottom pruning. [Proof](../a303656-gap24-macroscopic-overlap/PROOF.md) · 657d4cfcc76116928ed878072fd3e20dde95c9ce37266cb078138e7f98a99426
- Positive sharp-mass prunings of private degeneracies. [Proof](../a303656-gap24-partial-crt-cells/PROOF.md) · 764960563db104c0bcadc4507854d5276b6c59235fffa605f62d69faef50e336
