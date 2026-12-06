# Two logarithmic-scale transfers for the original Gap-24 chart

Fix \(C>0\), \(\beta/2<b<\beta<1/87\), and either phase \(\alpha=73,181\bmod216\). Put \(L=1+\log X\), \(W=1+\log L\), \(G=\log\log X\), \(H=CX^{2/3}\), and \(B=H/G\). The bounds below are for sufficiently large \(X\), uniformly over the literal real endpoints.

- **A. Both norms inside a longer interval.** If \(X/3\le U<V\le X\) and \(Y=V-U\ge C_A X^{5/6+b}L^{28/3}\) with a sufficiently large fixed \(C_A\), the interval \((U,V]\) contains both members of \(\gg_\eta Y/L^{1+2\log2+\eta}\) distinct pairs \((m,m+24)\) in phase \(\alpha\), for every fixed \(\eta>0\). Both norms are sums of two integer squares.
- **B. Favorable starts for the original width.** Let \(J=[U,V]\subset[X/3,X]\) have length \(\Delta\ge C_B X^{5/6+b}L^{46/3}\), with \(C_B>0\) fixed. A fixed positive fraction of real starts \(Z\in J\) satisfy the original middle-band comparison \(S_h-4S_m\ge\mu_J^2/16\), where \(\mu_J\asymp H/L^2\) is the actual drift below. At the same starts there are \(\gg_\eta H/L^{1+2\log2+\eta}\) distinct pairs with both norms in \((Z,Z+H]\).

A is a direct count on the longer physical interval. B gives a bound on gaps between favorable starts for the original physical width. An every-real-start bound at width \(H\), the critical Boolean order \(H/\log v\), and a numerical onset are outside these conclusions.

## The count used in both transfers

The actual primitive tops \((Q,u)\equiv(659,656)\bmod1080\) satisfy \(0<u<Q\) and \(A=Q^2+u^2\in[X/10^6,X/1000]\). The bottom \((z,w)\) satisfies \(Qw-uz=6\). The norms of \((Q-w,u+z)\), \((Q+w,u-z)\) are \(m,m+24\), and
\[
m=a_0+(Qz+uw)^2/A,\qquad a_0=A+36/A-12.
\]
Use the literal anchor set \(\mathcal Q=\{q\text{ prime}:q\equiv1\bmod4,\ X^b\le q<2X^b\}\). Each label is kept on its true hit \(q\mid m(m+24)\). The original Brun weight \(w_q(A)=-y(q)P_q(A)(1-R_q(A)/q)\) satisfies \(c/L\le w_q(A)\ll W_g(A)/L\), with
\[
 R_q(A)=4-2{\bf1}_{q\mid A}-{\bf1}_{q\mid A-6}-{\bf1}_{q\mid A+6},
 \quad
 W_g(A)=\prod_{\substack{p\equiv1\bmod4\\ p\mid A(A-6)(A+6)}}(1-2/p)^{-1}.
\]
The starting bottom class \((2,2)\bmod1080\) exists since \(2(Q-u)\equiv6\bmod1080\) and \(\gcd(Q,u)=1\). A translate by \(j(Q,u)\) gives \(m=3+2j^2\bmod5\). Thus \(n_0=n_1=2,\ n_3=1\). The two phases are nonempty on every top modulo 216, as the translates \(j=46,100\) respectively demonstrate. For sufficiently large \(X\), \(q>5\) on the dyad. The \(216,5,q\) marks on the bottom translate combine by CRT; collisions of the two anchor hits are counted once.

For \(k=1,2\), \(M^{(k)}_{r,q}(I)\) counts the original addresses in \(I\subset[X/4,2X]\) with \(m\equiv\alpha\bmod216,\ m\equiv r\bmod5\), weighted by \(w_q(A)^k\). The zero term is \(n_r\int_I\lambda_{k,q}(y)\,dy\), with the original density
\[
 \lambda_{k,q}(y)=\sum_{\rho=(Q,u)}
 \frac{c_\alpha(\rho)R_q(A)w_q(A)^k}{1080q\sqrt A\sqrt{y-a_0}},
\]
where \(c_\alpha(\rho)\) counts phase marks modulo 216. Both square roots are \(\asymp\sqrt X\). There are \(\gg X\) primitive tops: take a fixed interior rectangle of side lengths \(\asymp\sqrt X\) and apply Möbius inversion in the given classes. Only divisors coprime to 1080 contribute, with the positive product \(\prod_{p\nmid1080}(1-p^{-2})\) and error \(O(\sqrt X\log X)\). The Brun weight lower bound and \(R_q(A)\ge2\) thus give \(\lambda_{1,q}\gg1/(qL)\).

**Positive strip envelope.** Write \(D(A)=A(A-6)(A+6)\ne0\), with \(|D(A)|\ll X^3\). The contribution to \(\log W_g(A)\) from \(\sqrt L<p\le L\) is \(O(1)\) by the prime reciprocal sum. There are \(O(L/\log L)\) distinct prime divisors \(p>L\) of \(D(A)\), so their reciprocal sum is \(O(1/\log L)\). These bounds also control the omitted factors in \(W_g(A)^2\). Expand the positive product truncated to the split primes \(p\le\sqrt L\), with coefficients \(c_k(p)=(1-2/p)^{-k}-1\ll_k1/p\). At fixed \(Q\), \(D(Q^2+u^2)\) is monic of degree six in \(u\). For each squarefree product \(d\) of retained primes its zero classes occupy at most \(6^{\omega(d)}\) residues by CRT. Dropping the top restrictions in each positive congruence count gives the bound
\[
 \sum_u W_g(Q^2+u^2)^k
 \ll_k\sqrt X\prod_{p\le\sqrt L}(1+6c_k(p)/p)
                 +\prod_{p\le\sqrt L}(1+6c_k(p))
 \ll_k \sqrt X
\]
on the top range, where the products run over the retained split primes. The first is bounded and the second is \(O_k((\log L)^{O_k(1)})\). Sum over \(Q\) to get \(\sum_\rho w_q(A)^k\ll X/L^k\). Together with the lower bound this proves \(\lambda_{1,q}\asymp1/(qL)\) and \(\lambda_{2,q}\ll1/(qL^2)\), uniformly in \(q\). The square estimate does not use a fallback factor \(W^2\).

**One affine piece.** The pinned completed sum preserves the true anchor hit and accepts arbitrary real twists and both boundary atoms. Its explicit log costs are as follows.

1. At fixed \(Q\), the three disjoint \(A=0,\pm6\bmod p\) tests have at most two \(u\)-roots each. The unnormalized sum of squares of \(4-R_p\) is at most 12, so the normalized additive Fourier norm of \(R_p\) is at most \(4+\sqrt{12}<8\). The actual Brun extraction has coefficients bounded by one on the squarefree monomials. Its Fourier norm is bounded by \(\prod_{p\le v}(1+8/p)\ll L^8\) using the prime reciprocal estimate over all primes and \(\log v\ll L\). The local factor \(1-R_q/q\) has bounded norm. Submultiplicativity gives \(O(L^{8k})\) for \(w_q^k\).
2. When \(q\nmid Q\), the pinned four rational root branches give \(O(\sqrt{q(h,q)})\) from the \(q\)-completion, including the collision and pole corrections. When \(q\mid Q\), keep the actual companion digit \(w_*\bmod q\). With \(z=z_*+1080z'\), the inverse constraint is
   \[
   z'\equiv\overline{1080}((Qw_*-6)\bar u-z_*)\pmod{qQ}.
   \]
   The inverse coefficient has gcd at most 6 with \(qQ\), and there are \(O(q)\) branches in \(u,w\bmod q\). Primitivity and the fixed pivot class give the two inverses. All three \(5\)-residues use boundedly many phase branches.
3. In \(P=qQ\), interval completion with a real twist costs \(O(L)\). The sawtooth and Fejér equality majorant use \(\sum_{h\le P}\sqrt{(h,P)}/h\le\tau(P)(1+\log P)\). Along with Weil–Estermann this gives the bound \(O(L^{8k+2}\tau(qQ)^2\sqrt{qQ}(1+q{\bf1}_{q\mid Q}))\) per pivot. Use \(\tau(n)^2\le d_4(n)\), \(\sum_{n\le T}d_4(n)\ll T(1+\log T)^3\) and \(\tau(q^2n)\le3\tau(n)\) at \(Q=qn\). The extra \(q\) is paid by the census of shared pivots. The total piece bound is \(O(X^{3/4}\sqrt q\,L^{8k+5})\).

The two disk cuts have second derivative \(O(\sqrt X)\) in \(u/Q\), giving boundary strips of width \(O(\sqrt X/K^2)\) when there are \(K\) affine pieces. The zero-strip mass at a top is bounded by its width times \(O(1/(qQ))\) times \(w_q(A)^k\). This density is the one on the actual bottom translate, also at \(q\mid Q\) when the companion digit moves. Since \(Q\asymp\sqrt X\) and the pieces partition the top coordinate, the envelope just proved gives total zero-strip mass \(O(X/(qL^kK^2))\). Apply the affine bound also to the strip edges. This yields, for the real half-open \(I\),
\[
 \left|M^{(k)}_{r,q}(I)-n_r\int_I\lambda_{k,q}(y)\,dy\right|
 \ll K X^{3/4}\sqrt q\,L^{8k+5}+\frac{X}{qL^kK^2}.
\]
All strip enclosures use the actual positive weight.

Take \(K_0=X^{1/12}q^{-1/2}L^{-(9k+5)/3}\) and \(K=\lceil K_0\rceil\). Uniformly on the dyad \(K_0\to\infty\), hence \(K_0\le K\le2K_0\) for sufficiently large \(X\). At balance both terms are \(O(X^{5/6}L^{(15k+10)/3})\). The fixed progression prime number theorem gives \(\#\mathcal Q\asymp X^b/L\) and \(\sum_{q\in\mathcal Q}1/q\asymp1/L\). Summing the absolute error over the actual primes gives
\[
 \mathcal E_1\ll X^{5/6+b}L^{22/3},\qquad
 \mathcal E_2\ll X^{5/6+b}L^{37/3}.
\]
Put \(\lambda_k=\sum_{q\in\mathcal Q}\lambda_{k,q}\). The first density is \(\asymp L^{-2}\); the square density is \(O(L^{-3})\). Comparing the errors with length times \(L^{-k-1}\) gives the two stated thresholds.

## A. Direct projection to distinct pairs

Set \(T=V-24\) and apply the first count on \((U,T]\), keeping \(r=0\) and the actual anchor labels. Since \(T-U\sim Y\), a sufficiently large fixed \(C_A\) ensures original labelled mass \(\gg Y/L^2\). Write \(U_I(m)\) for the sum of the retained weights at the integer \(m\) in \(I=(U,T]\).

The pinned pointwise anchored moment on any literal \(H\)-window is \(O_t(HW^tL^{2^t-3-t})\) for the sum of the \(t\)-th powers of those norm weights, \(t>1\) fixed. This uses the original two-square vectors, \(O_b(1)\) eligible labels per norm, and the divided short correlation of primitive forms \(n,qn\pm24\) of fixed resultant 24. The restriction to \(r=0\) is valid by positivity. This moment has no start-averaging-length hypothesis.

Use the complete consecutive windows of width \(H\) starting at \(U\) and contained in \(I\). If a positive remainder remains, append \((T-H,T]\). This terminal window lies inside \(I\) since \(T-U\ge H\), overlaps at most the preceding complete one, and keeps the literal right endpoint. Every window uses the original start band and automatic bulk gate. Summing their nonnegative moment bounds gives
\[
 \sum_m U_I(m)^t\ll_t YW^tL^{2^t-3-t}.
\]
A norm in the overlap is counted only once in \(U_I\). Hölder now gives at least a constant times \(Y/(W^{t/(t-1)}L^{1+(2^t-2)/(t-1)})\) distinct norms. Take \(t>1\) fixed close to 1 and absorb the fixed power of \(W\) into the remaining \(L^\eta\) margin. The cut includes \(m=V-24\) and excludes \(m=U\). The accepted pair has both norms inside \((U,V]\). Multiple labels at the same \(m\) contribute to its weight and yield just one distinct pair.

## B. Favorable starts at width \(H\)

For \(J=[U,V]\), use \(I_i=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty)\). The bulk gate is automatic since \(a_{0,i}\le X/1000+O(1)\) and \(H=o(X)\). Define \(F_r^{(k)}(Z)=\sum_{i:r_i=r}w_i^k{\bf1}_{I_i}(Z)\), \(F_r=F_r^{(1)}\). Exact Fubini gives
\[
 \mathbb E_J F_r^{(k)}
 =\frac{1}{\Delta}\int_0^H\sum_{q\in\mathcal Q}
 M^{(k)}_{r,q}((U+s,V+s])\,ds.
\]
The shifted endpoints lie in \([X/4,2X]\). Keep the drift \(\mu_J=\Delta^{-1}\int_0^H\int_U^V\lambda_1(Z+s)\,dZ\,ds\asymp H/L^2\). For the stated \(\Delta\),
\[
 \mathbb E_JF_r=n_r\mu_J+O(H/L^8),\qquad
 \mathbb E_J F_r^{(2)}\ll H/L^3.
\]
The first error is \(O(\mu_JL^{-6})\); the second needs only an upper bound, so its \(O(H/L^3)\) error suffices at the endpoint exponent.

The pinned unweighted short survivor count is \(O(T/q)\) for a physical norm interval of length \(T\ge B\) near \(X\). The actual unweighted anchored count at each start is thus \(O(H/L)\). Cauchy–Schwarz gives \(\mathbb E_J F_r^2\ll (H/L)\mathbb E_J F_r^{(2)}\ll\mu_J^2\). The original \(S_r\) sums ordered positive same-residue pairs with distinct physical top rows and different anchors, keeping \(B<|m_i-m_j|<H-B\). Put \(S_h=S_0+S_1,\ S_m=S_3,\ E_r=F_r^2-S_r\ge0\). At either separation edge each hit has \(O(B/L)\) partners, by enclosing the actual partner intervals in intervals of lengths comparable to \(B\). The inequality \(2w_iw_j\le w_i^2+w_j^2\) charges \(O(HB/L^4)=O(\mu_J^2/G)\) to those edges. The pointwise mass at fixed anchor is \(O(HW/(qL))\). It charges \(O(\mu_J^2 W/X^b)\) to equal anchors after the first mean. A top has at most two translates at any one start because each signed translate interval has length \(O(H/X)\). With \(O_b(1)\) labels per norm this charges \(O(\mu_J W/L)\) to equal top rows. Hence \(\mathbb E_J\sum_r E_r\ll\mu_J^2/G\).

The signed grouping \(D_0=F_0+F_1-3F_3\) has mean \((1+o(1))\mu_J\) and second moment \(O(\mu_J^2)\). Cauchy–Schwarz on \(\{D_0\ge\mu_J/2\}\) gives a fixed positive normalized measure. On that set \(F_0^2+F_1^2-4F_3^2\ge (D_0+3F_3)^2/2-4F_3^2\ge\mu_J^2/8\). Markov discards the \(O(1/G)\) fraction where \(E_0+E_1>\mu_J^2/16\). The surviving starts have \(S_h-4S_m\ge\mu_J^2/16\) and \(F_0+F_1\ge\mu_J/2\). Apply the anchored moment and Hölder at these same starts. Removing at most 24 distinct \(m\) in \((Z+H-24,Z+H]\) gives the same order with both norms inside. This removal does not enter the middle-band comparison.

## Source pins and replay

The marked completion, Brun weights and short counts are inherited. The balancing, the positive square-envelope argument and the two transfers are verified above. The standard-library replay can be run as python3 -I -B verify.py from this directory. It checks exact finite controls, with no numerical estimate of an onset. The proof and verifier of #3355 match their published digests at head b8267c91eb5973d27beb1aac70e60b908d6a74db. Their finite fixture uses \(X=337^{600}\) and \(v=337\), with anchor dyad from \(X^b=337^{5/8}\). These imply \(\beta=1/600,\ b=1/960\). The new replay replaces the inconsistent exponent comment in the inherited verifier with exact checks of these parameters and the full finite dyad. This is a correction to the finite fixture documentation only.

- [PR #3355](https://github.com/Samsen879/a303656/pull/3355), locally audited [proof](../a303656-gap24-shorter-good-start-gaps/PROOF.md), SHA-256 c3850227bfdeea0b3c687f6eb173b91de9ae0035303b87cff719efa15e7db0bc.
- [Joint anchor completion](../a303656-gap24-native-f3-variance/PROOF.md), SHA-256 bd12853cbf2acac63fa43682afea123f5f4575c07c0fbb5f91a7dddd1c23d58a.
- [Affine endpoints and Brun Fourier bounds](../a303656-gap24-graded-affine-mean/PROOF.md), SHA-256 c8390cc7a1efbbdf7723b443e578dcd272a0e9f74f4a5f5a0b61200f063a42bd.
- [Anchor moment and original positive comparison](../a303656-gap24-native-boolean-good-starts/PROOF.md), SHA-256 754bad8ba64cc5eb8017e0816663b926606d5a92085e4bd1e310f74c748c1932.
- [Fixed-resultant survivor count and edge budget](../a303656-gap24-local-second-moment/PROOF.md), SHA-256 088b8733bbb88ae0a72a6e080fd94a1b422cfe1b1a03088d61971e981b9cfad2.
