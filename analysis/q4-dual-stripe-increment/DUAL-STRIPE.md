# Q4 d=65. A signed estimate for the full hard stripe on a factored native subslice

Work at the frozen [Samsen879/a303656 commit 21ca85cc4eb2058ea165ceedabeb60425532a54d](https://github.com/Samsen879/a303656/commit/21ca85cc4eb2058ea165ceedabeb60425532a54d). Use the nearby aliases and exact original two-time hard-mask formula of [BILATERAL-STRIPE.md](../q4-bilateral-stripe-increment/BILATERAL-STRIPE.md). The two periods are \(sQ,sQ'\), with the full fixed shared period \(s\), coprime \(Q,Q'\asymp P^2\), \(P\asymp X^{47/80}\), \(T\asymp X^{4/5}\), and \(A\asymp X^{7/80}\). Both \(Q,Q'\) are squarefree here. Impose the additional factorization
\[
 Q=m_1m_2m_3,\qquad
 m_1,m_2\asymp X^{11/40},\qquad m_3\asymp X^{5/8}.
\]
The factors are pairwise coprime and odd. The symmetric assumption on \(Q'\) works as well. The last section proves the existence of actual nearby native aliases with these requirements, with no change in the angular, shifted or endpoint selectors.

Let \(J\) be any consecutive subinterval of the original \(1\le j\le L_*\), \(L_*\asymp T/A\asymp X^{57/80}\). Then in either original window \(i\) its signed high-mode contribution satisfies
\[
 |\mathcal C_i(J)|
 \ll_{s,\epsilon} X^{-1/64+\epsilon}\,
       P^2\mathcal V_i\,\sum_{z\ {\rm hard}}|G(z)|.
 \tag{1}
\]
This includes the full interval \(J=[1,L_*]\) and any literal prefix or suffix of it. All \(r\) lie in the original \(1\le r\le R_*\) and all centered \(\ell_{r,j}=r+jE\) are the original high modes above \(X^{23/20}\). Here \(G(z)\) is the signed weight at the actual hard \(q\) time. It retains the physical endpoints \(Z,Z+H\), \(H=C X^{2/3}\), original \(X/32<q\le X/16\) and \(53/77\). The assertion concerns these two-endpoint cross terms on this nearby pair family. Other high-mask shapes, the unfactored both-squarefree pairs, and the full signed aggregate are open.

## Dual incomplete Kloosterman trace

For a unit \(c\bmod Q\), put \(\xi(x)=1_{(x,Q)=1}e_Q(c\bar x)\), and
\[
 K(a)=Q^{-1/2}\sum_{x\bmod Q}^{*}e_Q(c\bar x-a x).
\]
Under the exact CRT this is a product of normalized rank-two Kloosterman traces at \(-c\overline{Q/p_0}^{\,2}a\bmod p_0\) for each \(p_0\mid Q\). At zero argument retain the true value \(-p_0^{-1/2}\). Each product over a factor \(m_i\) is periodic modulo \(m_i\) and bounded by \(2^{\omega(m_i)}\ll_\epsilon X^\epsilon\).

Put \(D_0=Q/T\asymp X^{3/8}\). Uniformly in any integer interval \(I_0\) of length \(O(D_0)\), its location, and any real twist \(\theta\), one has
\[
 \left|\sum_{a\in I_0}K(a)e(\theta a)\right|
 \ll_\epsilon D_0 X^{-1/64+\epsilon}.
 \tag{2}
\]
Here is the double differencing. Average first along shifts \(h m_1\), using the \(m_1\)-periodic factor, and apply Cauchy. With \(H_i\asymp D_0/m_i\) below a small fixed multiple, the first moment is bounded after squaring by
\[
 \frac{|S|^2}{D_0^2}\ll_\epsilon X^\epsilon
 \left(H_1^{-1}+\frac1{H_1}\sum_{0<h<H_1}|S_h|/D_0\right).
\]
This follows by extending the hard interval by zero before averaging. The average of the translated sequence is supported in an interval of length \(O(D_0)\), and the expansion groups the differences of the shift indices. Each surviving \(S_h\) is the two-factor shifted product on \(I_0\cap(I_0-hm_1)\). Squaring and applying Cauchy in \(h\), then applying the same shift argument using the \(m_2\)-periodic shifted factor in \(S_h\), yields
\[
 \frac{|S|^4}{D_0^4}\ll_\epsilon X^\epsilon
 \left(H_1^{-2}+H_2^{-1}
       +\frac1{H_1H_2}\sum_{\substack{0<h<H_1\\0<k<H_2}}|S_{h,k}|/D_0\right).
 \tag{3}
\]
The interval in \(S_{h,k}\) is the exact intersection of all four shifted hard intervals. The arbitrary linear twists become constants in their first differences.

On \(m_3\) the four factors are the Kloosterman trace at the shifts \(0,d_1,d_2,d_1+d_2\), with \(d_1=h m_1\), \(d_2=k m_2\), and the appropriate conjugations. At an odd prime \(p_0\mid m_3\), if \(p_0\nmid h k\) at least one shift occurs an odd number of times. When \(d_1=\pm d_2\) the two singleton shifts still differ at an odd prime. The affine map by a unit preserves this criterion. Rank-two Kloosterman traces are real. The resulting complete local correlation, twisted by any additive character, is \(O(\sqrt{p_0})\) by Corollary 3.3 of the [v2 preprint by Fouvry, Kowalski and Michel, A study in sums of products](https://arxiv.org/html/1405.2293v2#S3.SS2) (Corollary 3.2 in the published version). If a convention at argument zero differs, at most four points change, with bounded summands. At primes dividing \(h k\) use \(O(p_0)\) with the true local trace. CRT and completion of the hard intersection of length \(O(D_0)\ll m_3\) give
\[
 |S_{h,k}|\ll_\epsilon X^\epsilon\sqrt{m_3}\sqrt{(hk,m_3)}.
\]
The mean of the gcd factor is \(O_\epsilon(X^\epsilon)\). Use \(\sqrt{(hk,m_3)}\le\sqrt{(h,m_3)}\sqrt{(k,m_3)}\) and count nonzero multiples of each divisor \(d\) by \(H_i/d\). In (3), \(H_i\asymp X^{1/10}\), while \(\sqrt{m_3}/D_0\asymp X^{-1/16}\). Taking the fourth root proves (2). The two ordinary factors of size \(\asymp P\) by themselves give no nonzero period shifts on \(D_0\), since \(D_0/P\asymp X^{-17/80}\). The new factorization is an actual hypothesis of this dual argument.

## The original hard completion, including all dual annuli

For a literal consecutive interval \(I=[b,b+N-1]\), \(N\ll T\), and real \(\alpha\), Fourier inversion is exactly
\[
 \sum_{x\in I}\xi(x)e(\alpha x)
 =Q^{-1/2}\sum_{a\bmod Q}K(a)e((\alpha+a/Q)b)
             \sum_{n=0}^{N-1} e((\alpha+a/Q)n).
 \tag{4}
\]
Use the \(Q\) integer representatives in a half-open interval of radius \(Q/2\) about \(-\alpha Q\). For \(|a+\alpha Q|\ll D_0\) the last polynomial has supremum \(O(T)\) and variation \(O(T^2D_0/Q)=O(T)\). Its derivative bound in the real \(a\) coordinate is \(O(T^2/Q)\). Keep the \(b\)-phase in the arbitrary real twist in (2) and apply Abel summation. This costs \(O_\epsilon(QX^{-1/64+\epsilon})\) inside (4) before the \(Q^{-1/2}\) factor.

On each signed dyadic annulus \(|a+\alpha Q|\asymp U\ge D_0\), keep the two exact endpoint phases by expanding the numerator \(1-e((\alpha+a/Q)N)\) of the geometric series. The reciprocal denominator \(1/(1-e(\alpha+a/Q))\) has supremum and variation \(O(Q/U)\) there. Break any subinterval of length \(O(U)\) into blocks of length at most \(D_0\) in (2). This gives \(O_\epsilon(UX^{-1/64+\epsilon})\) for the required dual partial sums with each of the two real twists. Abel summation costs \(O_\epsilon(QX^{-1/64+\epsilon})\) per annulus. Hence the exact hard interval sum in (4) is \(O_\epsilon(P X^{-1/64+\epsilon})\), uniformly in both ends and \(\alpha\). The core calculation also treats exactly integral dual centers.

For each actual \(z,t,t'\) and fixed full shared Fourier classes, use the exact stripe Fourier identity from BILATERAL-STRIPE.md. With \(v=r+j\) the two traces are the original \(F(v),H(r)\) at the distinct arithmetic times \(z-v,z-r\). The affine and shared factors on each are exact linear phases in that variable. An affine change \(x=\beta_1+z-v\) on the first side puts it in (4). Thus its incomplete Fourier transform is \(O_\epsilon(PX^{-1/64+\epsilon})\) uniformly in the selector Fourier variable, and ordinary hard completion on \(Q'\) gives \(O_\epsilon(PX^\epsilon)\) on the right. The finite right endpoint has its original sign. The exact Dirichlet factor of \(J\) has circle \(\ell^1\) integral \(O(\log(2|J|))\), irrespective of width or starting \(j\). This proves the inner saving for the entire hard stripe. Finally sum over the original near pairs and full shared classes by the \(O_s(\mathcal V_i)\) count, and over the actual hard \(z\) with the exact signed \(G(z)\). No shared power is lowered and the physical weight is never evaluated at an arithmetic shifted time.

## Existence within the native alias progression

In the fixed CRT setting of TRANSPORT.md choose \(y\) in the original \(y\equiv y_0\bmod Mp^3\) and in an interval of length \(Y_0\asymp P/\log X\) starting at \(MP\). The four private linear forms come from \(y,2y+C,y+\Delta,2y+C+2\Delta\) by the fixed removals \(p^2,p\), with \(\Delta=Mp^3\). Here \(M,p,C,\Delta\) are fixed through the original CRT and the common phase slice. Retain all the original unit and pairwise coprimality exclusions. They exclude at most four classes per relevant prime outside \(Mp\), and their defining integers have polynomial size. As in TRANSPORT.md their density is \(\gg(\log\log X)^{-C_0}\) uniformly, and expansion by inclusion–exclusion has \(X^{o(1)}\) error.

Let \(L_0=X^{11/40}\). Vary primes \(m_1\in[L_0,2L_0]\), \(m_2\in[3L_0,4L_0]\), avoiding the original forbidden products and fixed cross-differences, and impose \(y\equiv0\bmod m_1m_2\). Removing the forbidden primes leaves \(\asymp L_0/\log X\) choices per interval by the prime number theorem, since a polynomial-size product has \(O(1)\) prime divisors above \(L_0\). The imposed primes divide only the first linear form. Neither can divide it twice since \(m_1^2m_2,m_1m_2^2\gg P\). At every other prime the added progression step is a unit outside \(Mp\). Impose the squarefree conditions at primes up to \(Y=(\log X)^{1/2}\) as in TRANSPORT.md, with a bounded density loss from the earlier local exclusions. The number of pairs of forced primes and candidates \(y\) passing this sieve is
\[
 \gg \frac{Y_0}{(\log X)^2(\log\log X)^{C_0}},
\]
because the aggregate counting error \(L_0^2 X^{o(1)}\) is smaller. The CRT progression already makes the four private quotients units at all the fixed primes of \(Mp\).

For squares of primes \(Y<\ell\le Z_0=X^{1/100}\) other than the forced primes, count in each forced progression. The aggregate bad count is
\[
 O\!\left(\frac{Y_0}{Y(\log X)^2}
              +\frac{L_0^2 Z_0}{(\log X)^2}\right)
\]
since there are at most four bad classes mod \(\ell^2\). For \(\ell>Z_0\), discard the forced congruences and bound the bad \(y\) by \(O(Y_0/Z_0+\sqrt P)\) in the original interval. Each \(y\) can be counted with at most one forced pair, because three distinct primes of size \(\asymp L_0\) cannot divide \(y\asymp P\). The two bad counts are smaller than the main count, using \(2(11/40)+1/100<47/80\). This produces simultaneous squarefreeness and the two factors on the original first private quotient; \(Q/(m_1m_2)\asymp X^{5/8}\). All original nearby-alias relations and the two hard frequency windows then follow unchanged. Varying the forced pair is essential in this count. The proof gives no assertion that each prescribed pair has a squarefree neighbor.

## Exact replay

Run `python3 -IB check_dual_stripe.py` with the previous q4-high-mask-increment package as a sibling. It checks the full CRT factorization in the native numerical fixture, both actual windows, hard boundaries, both signs in (4), local zero and odd-multiplicity controls, and the exact exponent budget. The native replay forces squarefree products of certified small primes as its two factors and verifies the complete CRT identities. It does not factor the remaining huge private quotients. Simultaneous squarefreeness of the analytic family is established above.
