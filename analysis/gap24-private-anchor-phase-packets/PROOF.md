# Coupled private-anchor phases in the small-conductor gap-24 overlap

Use either original phase \(73,181\bmod216\) separately and \(m=3\bmod5\), with primitive top \(a=(Q,u)\equiv(659,656)\bmod1080\), \(0<u<Q\), \(A=|a|^2\in[X/10^6,X/1000]\), and \(B=(-w,z)\) with \(Qw-uz=6\). Write \(v_0=a+B,\ v_{24}=a-B\), so \(|v_\delta|^2=m+\delta\) for \(\delta=0,24\). The label \(q\in[X^b,2X^b)\), \(\beta/2<b<\beta<1/87\), is a true split anchor. A label fixes exactly one \(\delta\) with \(q\mid m+\delta\). Take distinct anchors \(q,q'\) which are private, meaning each misses both norms of the other address. Use \(H=CX^{2/3}\), \(L=1+\log X\), and the literal real interval \(J=[U,V]\subset[X/3,X]\), \(\Delta=V-U\ge(\log\log X)X^{17/20}\). A labelled hit of weight \(w_i=w_{q_i}(A_i)=-y(q_i)P_{q_i}(A_i)(1-R_{q_i}(A_i)/q_i)\) contributes on
\[
 I_i=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty),\qquad a_{0,i}=A_i+36/A_i-12.
\]
Keep all original optional marks and all label multiplicities. The pinned native mean is \(\mu=\mathbb E_J F_3\asymp H/L^2\); the per-label upper weight is \(O((1+\log L)/L)\). [Pinned first mass](https://github.com/Samsen879/a303656/blob/bce5f7c549e553c146767cf6ebda51559988a974/analysis/gap24_native_f3_joint_anchor_variance/PROOF.md)

For a source \(i\), let \(v_i=v_{\delta_i}\) be its actual marked leg. At the partner \(j\) use its actual marked \(v_j=v_{\delta_j}\), and put
\[
 d_q=\det(v_i,v_j)\bmod q,\qquad
 d_{q'}=\det(v_i,v_j)\bmod q'.
 \tag{1}
\]
A joint phase packet \(\mathcal S_{i,q',\delta_j}\subset\mathbb F_q^\times\times\mathbb F_{q'}^\times\) may be any prescribed set of at most \(K\) pairs. It may depend on the first physical label, the second anchor, and the second branch. Define the paid sector by \((d_q,d_{q'})\in\mathcal S_{i,q',\delta_j}\). Its actual ordered overlap obeys
\[
 \mathcal P_{\mathcal S}:=\frac1\Delta\sum_{(i,j)\in\mathcal S}w_iw_j|I_i\cap I_j|
 \ll \mu^2(1+\log L)\sqrt L
       \sup_{i,q',\delta_j}\left(\frac{|\mathcal S_{i,q',\delta_j}|}{qq'}\right)^{1/2}.
 \tag{2}
\]
For \(K\ll X^b\), for instance a graph coupling the two private residues, the right side is \(O(\mu^2(1+\log L)\sqrt L\,X^{-b/2})\). Single phase pairs give a stronger saving. Equation (2) permits arbitrary further masks on conductor size, quotient, angle and displacement. Section 3 supplies native witnesses with bounded conductor and quotient of order \(X\), in both phases and all allocations of the true private branches.

## 1. Exact complete signed balance at the private anchors

Fix \(i,q',\delta_j\) and write \(v=v_j\), \(w=v_{24-\delta_j}\) for the partner legs. At either prime they have \(|w|^2=|v|^2+c\), \(c=24-2\delta_j\ne0\). The partner top norm is \(A'=|v+w|^2/4\). Since the anchors are split, choose a square root of \(-1\) at each prime \(p\) and take split coordinates \(v_\pm=v_1\pm\omega v_2\). The norm is their product. The map \((x_+,x_-)\mapsto(t x_+,t^{-1}x_-)\), \(t\ne0\), preserves norms and, when applied simultaneously to both legs, preserves \(A'\).

At the source prime \(q\), assume the marked \(v_i\) is nonzero modulo \(q\). It is isotropic, so for each fixed nonzero \(d_q\) one split coordinate of the partner \(v\) is fixed and nonzero. The other coordinate parametrizes its norm bijectively. Privacy at \(q\) excludes the two norms \(0,-c\), leaving exactly \(q-2\) partner vectors, and each has \(q-1\) mates \(w\) with the specified nonzero norm. The simultaneous split rotation is a bijection from the states at one nonzero phase to those at another and preserves their \(A'\) histogram. At \(q'\), the source vector has nonzero norm by privacy. At each nonzero \(d_{q'}\) there is exactly one partner vector on each of the two isotropic lines, both nonzero. Each has \(q'-1\) mates. Independently on each line the same rotation argument preserves the full \(A'\) histogram when changing phase. These are complete joint counts of the two legs over the field; the defect relation follows from the two norms.

Consequently, after CRT the complete sum against any function of \((A'\bmod q,A'\bmod q')\) is constant over nonzero phase pairs. This includes the full original weight as a function of those two variables after fixing its other prime digits. In fact the optional factors evaluate the actual root counts \(R_p(A')\) as functions of \(A'\bmod p\), and the anchor factor \(1-R_{q'}(A')/q'\) has the same property. The fixed mod-1080 phase and residue can be conditioned in the CRT. In particular any signed phase test centered over the complete set of nonzero pairs sums to zero in the complete cell. This calculation keeps the statistical dependence of the two legs and does not replace their \(A'\) law by a scalar unweighted density.

There is a controlled version for the older mask \(q,q'\nmid Q'\). For fixed \(v\) the equation \(Q'=0\bmod p\) fixes the first coordinate of \(w\), hence omits at most two possible mates. The omitted counts per phase are at most \(2(q-2)\) and 4 at the two primes. If \(\phi(d_q)\) and \(\psi(d_{q'})\) are bounded and centered separately on the nonzero phases, the complete signed sum with both pivot holes has magnitude
\[
 O\!\left(q^2 q'\,\|\phi\|_\infty\|\psi\|_\infty\|W\|_\infty\right)
\]
for any residual weight \(W(A'\bmod q,A'\bmod q')\). To see the two gains, take the signed \(A'\) histogram at each prime. The complete histogram sum is zero at each \(A'\), so each depleted signed histogram is minus its hole contribution. CRT pairs the two depleted histograms, giving the product of their total variation bounds, \(O(q^2)\) and \(O(q')\). The unsigned full-state scale here is \(\asymp q^3 q'^2\). If only one pivot hole is taken, the other complete histogram still gives zero. Extending this complete-cell identity across the sharp physical cuts requires a distribution estimate.

## 2. The physical phase-packet bound

The own-vector degeneracy \(v_i=0\bmod q\) is negligible on the full overlap scale. It forces \(q^2\mid m+\delta_i\). The fixed-resultant short representation estimate with the actual divisor \(q^2\) gives \(O(H/q^2)\) such unweighted physical addresses per real start and anchor. Here one divides the marked norm by \(q^2\), uses \(f(q^2n)\le3f(n)\) for the split prime and \(f=r_2/4\), and applies the same first-power divided-form estimate as for \(q\), to \(n,q^2n\pm24\). The forms are primitive, distinct and have resultant of magnitude 24. The starting scale \(\asymp X/q^2\), coefficient height \(O(q^2)\), and length \(H/q^2\) satisfy the uniform hypotheses with power margins. In particular \(H/q^2\gg(X/q^2)^{1/2}\), and the only exceptional primes in the sieve product are \(2,3,q\). Summing the exact weight bound with \(\sum_q q^{-2}\ll X^{-b}/L\) shows that all such rows have pointwise mass \(O(\mu(1+\log L)X^{-b})\). The analogous unweighted bound with \(q\) gives \(\sup F_3\ll\mu(1+\log L)\). Pairing the counts proves an \(O(\mu^2(1+\log L)^2 X^{-b})\) upper bound for pairs touching a degenerate marked vector on either side. [Fixed-resultant short survivor count](https://github.com/Samsen879/a303656/blob/c700edb53518c0878a865a13f8664a6e3f2a58a5/analysis/gap24_log_smoothing_one_prime_survivor/PROOF.md)

Fix the source, the partner anchor and branch, and a literal real start \(Z\). For each permitted phase pair, the possible **two-coordinate selected partner vectors** \(v\) occupy \((q-2)\cdot2\) residue classes modulo \(q q'\), by the exact projection counts in Section 1. Therefore at most \(2(q-2)|\mathcal S|\) classes are admitted in total. Their real position satisfies \(Z+\delta_j<|v|^2\le Z+H+\delta_j\). Tiling that annulus by half-open \(q q'\)-squares gives
\[
 O\!\left(H/(q q')^2+\sqrt X/(q q')+1\right)
\]
squares intersecting it. The second and third terms are smaller than the first because \(2b<1/6\). Counting the exact residue classes within each square, with closed boundary covers for the upper bound, therefore gives at most
\[
 O\!\left(\frac H{q'}\frac{|\mathcal S|}{q q'}\right)
 \tag{3}
\]
selected vectors. This argument handles a genuine joint packet, rather than summing products of separately conditioned mean profiles.

Each such vector has at most \(r_2\) of the mate norm possible mate vectors. The squared sum of that multiplicity over the selected vectors is at most \(O((H/q')L)\). This is the pinned anchor-conditioned mixed moment with \(t=2\): retain the true divided branch \(m+\delta_j=q'n\) and apply corrected Henriot to \(n,q'n\pm24\), with weights \(f,f^2\) in the appropriate order. Its logarithmic exponent is one, from split-prime factors with \(f(p)+f(p)^2-2=4\) and inert factors with first coefficient \(-2\). The height, branch and endpoint conditions are exactly those of the pinned proof. [Anchor-conditioned mate moment, formula (4)](https://github.com/Samsen879/a303656/blob/d497ab8e0a09f5b91965da6100daaa0be7fc8aae/analysis/gap24-anchor-represented-angular-bands/PROOF.md)

Cauchy–Schwarz with (3) bounds physical partner addresses by
\[
 O\!\left(\frac H{q'}\sqrt L\sqrt{|\mathcal S|/(qq')}\right).
\]
The two branch choices are disjoint. Sum over actual partner anchors, keep all weights using their upper envelope, and use \(\sum_{q'}1/q'\ll1/L\). In the original triangular overlap identity
\[
 \mathcal P_{\mathcal S}
   =\sum_i\frac{w_i}{\Delta}
        \int_{I_i}\sum_{j:(i,j)\in\mathcal S}w_j{\bf1}_{I_j}(Z)\,dZ
\]
this partner bound is uniform in the real start, and the first masses sum to at most \(\mu\). This yields (2), retaining both time atoms and actual bulk clipping. No whole-scale equidistribution of \(d_q,d_{q'}\) in the physical annulus is used.

## 3. Small conductor and many quotient witnesses

We give an asymptotic construction as well as a fixed replay. Use \(H=X^{2/3}\), \(\Delta=X^{7/8}\) and \(J=[(X-\Delta)/2,(X+\Delta)/2]\). On the source and partner rays use \((c,d)=(2,427),(5,619)\), respectively. For phase 73 take shifts \(j=270,370\), and for phase 181 take shifts \(j=100,540\), in source and partner order. Set \(t=dj+2-2c\), \(\kappa=t/d\), and
\[
 Q=cu+d,\qquad w=(tu+6)/d,\qquad z=(tQ+6c)/d,\qquad
 u\equiv656\bmod1080,\quad tu\equiv-6\bmod d .
\]
Here \(d\) is coprime to \(t\) and \(1080\). These give the actual determinant six, primitive tops of native residues, and bottom residues \((z,w)\equiv(2+jQ,2+ju)\bmod1080\). Substitution gives the required phase and \(m=3\bmod5\). The two norm polynomials \(M(u),M(u)+24\) are sums of squares of affine functions. Their two coefficient–constant cross determinants are \(-d(1+\kappa^2)\pm6(1+c^2)/d\), both nonzero here. Their leading coefficient is \(\lambda=(1+c^2)(1+\kappa^2)>0\). The projected shift tends to the non-half-integral \(\kappa\), so an opposite shift cannot be in \(J+[0,H]\) once one shift is there. The same-sign lattice spacing excludes a second hit on that sign.

For either source branch choose a sufficiently large eligible split \(q\) and a root of the source hit polynomial, with \(q\nmid Q\), \(q\nmid D_a\) and marked leg nonzero modulo \(q\). The excluded primes are finite uniformly in \(X\). In particular \(A(u),|B(u)|^2\) and the two norm polynomials all have negative discriminant, and the normalized linear coefficient of either norm polynomial lies strictly between those of \(A(u)\) and \(|B(u)|^2\). The latter two normalized coefficients differ by \(12/(\kappa d)\). Thus their crossed resultants with either norm polynomial are nonzero. Place the source norm near \(X/2\) on its progression of step \(O(q)\). Then choose \(q'\ne q\) in the dyad excluding the divisors of the actual \(D_a Q m(m+24)\) and the finitely many bad primes for the partner ray. Only \(O_b(1)\) dyadic primes have been excluded. At \(q'\) choose a root of either partner branch with nonzero marked vector and \(q'\nmid Q'\). At \(q\) prescribe a partner residue with \(q\nmid Q'\) and \(q\) missing both partner norms. This is possible since the two quadratics and the pivot exclude at most five residues. This gives a progression in the partner parameter \(u'\) of step \(O(qq')\). The two private anchor conditions hold in the progression, and both phases in (1) are fixed and nonzero. They can be used as a singleton packet independent of any later choice within the progression.

Write \(\ell_i=\det(a_i,B_i)\) and \(D_a=\ell_i^2+36\) for the already chosen source. To find a partner with bounded conductor in that progression, impose \(H/4\le M_1(u')-m\le H/3\). The allowable progression-index interval has length \(M\asymp X^{1/6}/(qq')\), by the positive quadratic derivative of order \(\sqrt X\). Before the last choice, the polynomial
\[
 d_1(\ell'-\ell_i)=t_1 A(u')+6((c_1^2+1)u'+c_1d_1)-d_1\ell_i
 \tag{4}
\]
is an integer quadratic in that index with nonzero leading coefficient. Here subscript 1 denotes the partner ray. The only varying prime factors of its leading coefficient are \(q,q'\), both excluded from \(D_a\). Enlarge a fixed bad set of primes to include \(2,3\), \(d_1\), the native step factors and the fixed leading-coefficient factors. For a fixed bad prime \(p\), take \(e=1+v_p(2A_2)\) for the leading coefficient \(A_2\) of the index polynomial. The values at \(0,1,2\) cannot all vanish modulo \(p^e\), since their second difference is \(2A_2\). Fix an index class modulo \(p^e\) on which the valuation is at most \(e-1\). These moduli at bad primes stay bounded, since \(q,q'\) are units there for large \(X\).

For each remaining prime divisor \(p\) of \(D_a\), forbid the at most two zeros of (4). On the new progression after the fixed bad restrictions the polynomial still has unit leading coefficient at these primes. Inclusion–exclusion with CRT counts
\[
 M_0\prod_{p}(1-\nu_p/p) + O(3^{\omega(D_a)}),
\]
where \(M_0\asymp M\) is the remaining index length and \(\nu_p\le2\) is the number of forbidden residues. The absolute remainder bound counts signed choices of forbidden classes, at most \(\prod_p(1+\nu_p)\); it also holds for primes larger than \(M_0\). Since \(D_a=O(X^2)\), the elementary factorial bound on a product of distinct primes gives \(\omega(D_a)=O(\log X/\log\log X)\). The product is \(X^{-o(1)}\) and the remainder is \(X^{o(1)}\). Thus there are allowable partners, with \(G=\gcd(D_a,\ell'-\ell_i)=O(1)\), since all its possible valuations lie at the fixed bad primes and are bounded there. As \(m,m'\sim X/2\), the distinct limits of \(\kappa/(1+\kappa^2)\) give \(|\ell'-\ell_i|\asymp X\), so the quotient has order \(X\).

The two top norms and pivots differ by fixed nonzero multiples of \(X\) and \(\sqrt X\) respectively. Indeed \(\kappa_0\ne\kappa_1\) gives different top norms at the common physical norm, and the leading pivots \(c/[\sqrt{2(1+c^2)(1+\kappa^2)}]\) are distinct for the listed pairs. All crossed represented directions are separated modulo \(\pi\): the top angles tend to \(\arctan(1/2)\) and \(\arctan(1/5)\), and at either row each represented angle modulo \(\pi\) is within \(1/99\) of the top angle plus \(\pi/2\). Both primitive displacements are \(\gg X^{1/6}\). In fact \(u'/u=\sqrt{\lambda_0/\lambda_1}+O(H/X)\), and \(\lambda_0/\lambda_1\) is a rational nonsquare in either phase (the replay checks residues after clearing denominators). The limiting directions of both differences are nonconstant rational fractional transforms of this quadratic irrational, since the limiting top rays and likewise the bottom rays are nonparallel. Their rational slopes therefore have approximation error at least a constant times the inverse square of the primitive denominator. The \(O(X^{-1/3})\) approximation proves the claim. Thus the singleton packet contains actual pairs in the small-conductor and many-quotient complement, even after the earlier near-angle and short-displacement removals, at both real time atoms of a middle-band overlap.

## Scope and replay

The bound is an averaged weighted sharp-overlap estimate derived from a pointwise conditional incidence. It also bounds, in magnitude, either sign of any sharp sum with test coefficients of modulus at most one supported on the packet. Its complete signed identity uses the actual anchor branches and exact optional weight dependence at the two primes. Transferring that signed identity to the entire physical pair family would require a new distribution estimate. The full \((215/112)\mu^2\) comparison remains open. [Previous conductor sectors](https://github.com/Samsen879/a303656/blob/c410e0f0244c9408052abef616a1a5f102ada7a3/analysis/gap24-gaussian-ordinate-conductor/PROOF.md) · [Original physical complement](https://github.com/Samsen879/a303656/blob/2a47a78af00bc152f243f45d0ef96e8571416bef/analysis/gap24-native-physical-covariance-complement/PROOF.md)

Local source SHA-256 pins.

- Gaussian conductor. 0fcba6c9b720d0920b45aa96b5f9fce7e3fa03e63690a86e591f4a735f4dc2b4
- Anchor-conditioned mate moment. 97b2ec4ea553d62db77edd9367257a4f366f06c7b0257f290b76ed99c3c684d0
- Short survivor count. 093b7deca1f5aecf6cbcfa79f58f2fe5c07d54c4234c6dd3c29fc173d898d7c1

The standard-library replay verifies both phases and the four private hit allocations, conductors 4 and 8 with quotients of order \(X\) at the replay scale, both large primitive differences, both physical atoms and the original weighted overlap. It checks exact complete \(A'\)-histograms at both actual anchors and tests the double pivot-hole budget with a coupled weight. The growing-family and analytic estimates are proved above.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B replay.py | cmp ROOT_REPLAY.txt -
