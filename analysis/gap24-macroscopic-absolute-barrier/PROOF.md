# Angular incidence across macroscopic offsets in the native gap-24 overlap

Retain the original high-top \(F_3\) chart. Fix one of the two phases \(73,181\bmod216\) and norm residue \(3\bmod5\). The primitive top is \((Q,u)\equiv(659,656)\bmod1080\), \(0<u<Q\), \(A=Q^2+u^2\in[X/10^6,X/1000]\). The two bottom coordinates satisfy \(Qw-uz=6\). The physical norm is \(m=(Q-w)^2+(u+z)^2\), with companion \(m+24=(Q+w)^2+(u-z)^2\). Each label \(i=((Q,u),q)\) uses its actual split anchor \(q\in[X^b,2X^b)\), \(\beta/2<b<\beta<1/87\), true gate \(q\mid m(m+24)\) and complete Brun weight \(w_q(A)=-y(q)P_q(A)(1-R_q(A)/q)\). Use \(H=CX^{2/3}\), \(L=1+\log X\), \(G=\log\log X\), \(J=[U,V]\subset[X/3,X]\), \(\Delta=V-U\ge GX^{17/20}\), and \(a_0=A+36/A-12\). A hit has support \(I=J\cap[m-H,m)\cap[a_0+H,\infty)\). The bulk cut is automatic on this high-top chart for sufficiently large \(X\).

Let \(F_i,\Lambda_i,R_i=F_i-\Lambda_i\) be the native sharp, continuous and residual masses. Write \(\mu=\mathbb E_J\sum_i F_i\asymp H/L^2\). The following inherited inputs keep every original mark:
\[
 \begin{gathered}
 c/L\le w_q(A)\ll(1+\log L)/L,\qquad
 \mathbb E_J\sum_i(F_i+\Lambda_i)\ll\mu,\\
 0\le\Lambda_i\ll w_qH/(qX),\qquad
 |\Lambda_i'|\ll \Lambda_i/X,\qquad
 \sum_q1/q\asymp1/L .
 \end{gathered}
 \tag{1}
\]
These are the native first-mass and continuous-density inputs for the historical physical-row decomposition. Covariances use the physical probability measure \(dZ/\Delta\) and independent-start centering. [First-mass inputs](https://github.com/Samsen879/a303656/blob/bce5f7c549e553c146767cf6ebda51559988a974/analysis/gap24_native_f3_joint_anchor_variance/PROOF.md) · [Original Brun coefficients](https://github.com/Samsen879/a303656/commit/d7d3615b041e8bff950fdd47752bbbe0b0cf4fcd) · [Historical physical-row bound](https://github.com/Samsen879/a303656/blob/2a47a78af00bc152f243f45d0ef96e8571416bef/analysis/gap24-native-physical-covariance-complement/PROOF.md)

## 1. A bound over all offsets in an angle band

For each first label \(i\) and each possible second minor coordinate \(u'\), prescribe an arbitrary real angle interval of length at most \(\sigma\), where \(0<\sigma\le1\). The interval is fixed with respect to the two starts. Require \(\theta'=\arctan(u'/Q')\) to lie in it. This includes nonlinear angle bands, or choosing a center \(\theta_i\) and imposing \(|\theta'-\theta_i|\le \sigma/2\). No condition on \(A'-A\) is imposed. For any subset \(\mathcal E\) of the allowed physical ordered label pairs,
\[
 \sum_{(i,j)\in\mathcal E}
  \left(\mathbb E_J(F_iF_j)+|\operatorname{Cov}_J(R_i,R_j)|\right)
 \ll_\epsilon
  \mu^2 X^\epsilon L(1+\log L)\left(X^{-1/9}+\sigma X^{2/9}\right).
 \tag{2}
\]
In particular any such band with \(\sigma\le X^{-2/9-\rho}\) saves a power for fixed \(\rho>0\). This applies directly on the remaining macroscopic offsets and can be intersected with the different-anchor, separated-pivot and one-candidate masks. It is a bound on full physical row pairs, including both endpoint contributions.

Fix the first label and a real start \(Z\). Drop phase and prime gates only to majorize partner incidence. For readability omit the primes on partner coordinates. At fixed \(u\) the admitted \(Q\)'s form one interval, intersected with the chart. Its length is \(O(\min(\sqrt X,\sigma X/u))\) by the derivative \(d\theta/dQ=-u/A\). Put \(D=X^{1/6}\).

For \(u>X^{1/3}\), subdivide this interval into \(O(1+\sigma X^{5/6}/u)\) intervals of \(Q\)-width at most \(D\). In each, both literal physical edges have the companion form
\[
 w^\pm(Y)=6Q/A\pm u\sqrt{(Y-a_0)/A},\qquad Y=Z,Z+H .
\]
Their motion over the \(Q\)-interval, and the distance between the cuts on the same branch, are \(O(uX^{-1/3}+X^{-1/2})\). Use closed boxes to majorize the two exact sharp pieces. The native \(u\) is even and \(3\nmid u\), so \(w\) is even and \(Q(w/2)\equiv 3\bmod u/2\) is a unit inverse. Here \(u/2\equiv328\bmod540\) is composite for large \(u\). Apply the historical rectangular inverse bound (1) of the physical-row proof, on sides \(O(D)\), \(O(uX^{-1/3})\) and modulus \(u/2\), with the fixed constants absorbed in the bound. The two side constraints hold in this range. Each box gives \(O_\epsilon(X^\epsilon(1+u^{1/3}X^{-1/9}))\) actual addresses. The actual \(w\)'s at given \(u,Q\) are spaced by \(u\). Thus lifting a box from residues back to its real width costs only a fixed factor. Summing the products gives
\[
 \begin{aligned}
 &\sum_{X^{1/3}<u\ll\sqrt X}(1+\sigma X^{5/6}/u)(1+u^{1/3}X^{-1/9})\\
 &\hspace{3em}\ll X^{5/9}+\sigma X^{5/6}\log X+\sigma X^{8/9}
 \ll X^{5/9}+\sigma X^{8/9}.
 \end{aligned}
 \tag{3}
\]
The historical rectangular estimate enters only after conditioning on the actual minor coordinate. The sum in (3) runs over those coordinates across the full range of offsets.

For \(u\le X^{1/3}\), keep the whole angular \(Q\)-interval. The derivative of the edge in \(Q\) is \(O(u/\sqrt X+1/X)\); across that interval and the physical width \(H\), each allowed \(w\)-range has length \(O(1+\sigma\sqrt X)\). This bound includes both signs. Fix an integer \(w\) in it. Its admissible \(Q\)'s lie in a single class modulo \(u/2\) if \(w/2\) is a unit there, and otherwise there are none. Substituting \(z=(Qw-6)/u\) gives the exact derivative
\[
 \frac{d}{dQ}\bigl((Q-w)^2+(u+(Qw-6)/u)^2\bigr)
 =2Q(1+(w/u)^2)-12w/u^2\gg\sqrt X .
\]
The lower bound is uniform even for a signed \(w\), by completing the square in \(w/u\). At this fixed bottom coordinate the real interval of \(Q\) allowed by \(Z<m\le Z+H\) has length \(O(D)\). The count per \(w\) is \(O(1+D/u)\). Summation over small \(u\) gives
\[
 O\bigl((1+\sigma\sqrt X)(X^{1/3}+X^{1/6}\log X)\bigr)
 =O(X^{1/3}+\sigma X^{5/6}).
 \tag{4}
\]
The change of pivot in this step avoids the much larger cost of walking the full angular range in small rectangles for small \(u\).

The sharp partner count is therefore \(O_\epsilon(X^\epsilon(X^{5/9}+\sigma X^{8/9}))\) at every real start. Restore the actual weights and labels. Each bottom can meet \(O_b(1)\) true anchors, since they divide \(m(m+24)=O(X^2)\). The sharp bound acquires a factor \((1+\log L)/L\) from (1). The continuous sum is smaller. The total number of eligible tops before marks is at most
\[
 O\left(\sqrt X+\sum_{1\le u\ll\sqrt X}\min(\sqrt X,\sigma X/u)\right)
 =O(\sqrt X+\sigma X\log X).
\]
Multiplying by \(H(1+\log L)/(X L^2)\) bounds the continuous partner mass using (1). For \(G_i=F_i+\Lambda_i\), use the resulting pointwise bound for \(\sum_{j:(i,j)\in\mathcal E}G_j(Z)\) both in the same-start product and in the product of independent-start means. Then sum \(\sum_i\mathbb E_JG_i\ll\mu\). This proves (2).

One can replace a single angle interval by a finite union and charge each interval according to its length. For source-dependent bands, one can average those charges with the actual weights \(\mathbb E_JG_i\), since the proof is linear in that source weight. Covering an entire fixed-width angular interval by these bands leaves the same \(\sigma X^{2/9}\) cost with total length of order one.

## 2. Growing native families on the remaining macroscopic offsets

There are actual labelled pairs in the complement of both the short top-norm band and the near-parallel angle band. Over a growing range of macroscopic offset slices, both signs of the centered residual occur on original rows in explicitly controlled families. The scale below measures what these families obstruct.

Take \(J=[X/2-\Delta/2,X/2+\Delta/2]\) with \(\Delta=X^{7/8}\). Take \(d=427\), \(f=-2/d\), and \(c=2,1082\) on the two rays respectively. Use
\[
 u=dn+3,\quad Q=cu+d,\quad
 (z_0,w_0)=(-2cn-2,-2n),\quad
 (z,w)=(z_0+jQ,w_0+ju),\quad n\equiv1079\bmod1080 .
 \tag{5}
\]
The true determinant \(Qw_0-uz_0=6\) follows by substitution. The tops are primitive since \(\gcd(Q,u)=\gcd(d,3)=1\), and the top and bottom origin residues are exactly \((659,656)\) and \((2,2)\) modulo 1080. The ordered shifts \((j_1,j_2)\) are \((270,370)\) for phase 73 and \((100,540)\) for phase 181. Both \(j\)'s give the actual phase and \(m=3\bmod5\). Write \(\kappa_j=j+f\). At \(m\sim X/2\) the top norms are \(A\sim X/(2(1+\kappa_j^2))\), strictly inside the true chart for all four choices.

The norm polynomial in \(n\) is
\[
 M_{c,j}(n)=([d(c-j)+2]n+3c+d-3j)^2+
            ([d+c(jd-2)]n+1+j(3c+d))^2 .
\]
Its discriminant is minus four times the square of the determinant formed by its two linear coefficients and its two constants. The determinant is nonzero for these cases, as checked by the explicit integer formulas below. Thus for every sufficiently large split anchor \(q\), with the finitely many divisors of the leading coefficient and determinant excluded, there are exactly two distinct roots of \(M_{c,j}\bmod q\). The roots have \(q\nmid Q\) for sufficiently large \(q\), by evaluating \(M_{c,j}\) at the fixed rational zero of \(Q\), where it is strictly positive. For each ray and anchor choose one true \(M_{c,j}=0\bmod q\) root. With the native residue it gives a progression of step \(1080q\) in \(n\). The norm spacing near \(X/2\) is \(\asymp\sqrt X\,q=o(H)\).

The projected shift at the origin is \(f+O(X^{-1/2})\). This follows from \(w_0=fu+6/d\), \(z_0=fQ+6c/d\), and the exact projection \((Qz_0+uw_0)/A\). At a hit of shift \(j\), a hit on the opposite sign would require a shift within \(O(\Delta/X+X^{-1/2})\) of \(-j-2f\). Its distance to an integer is bounded below by \(4/d\) independently of \(X\). Therefore these rows have exactly one possible determinant bottom in \(J+[0,H]\), even before restricting to marks. They survive the historical removal of rows with two candidate bottoms.

Take first norms \(m\) in the central half of \(J\) and second norms \(m'=m+s\). For a positive family require \(H/4\le s\le H/3\). For a negative family require \(5H/4\le s\le4H/3\). All supports are internal to \(J\) and lie in the bulk. The exact normalized sharp centered overlap, including its Brun weights, is
\[
 w_iw_j\left(\frac{(H-s)_+}{\Delta}-\frac{H^2}{\Delta^2}\right).
 \tag{6}
\]
The continuous terms cannot change these signs as \(X\to\infty\). Writing \(\nu=\Delta/X\), (1) gives \(\operatorname{osc}\Lambda_i\ll w_iH\Delta/(q_iX^2)\). Hence the two mixed centered terms are \(O(w_iw_jH^2/X^2)\), and the continuous-continuous term is smaller. This error is \(o(w_iw_j H^2/\Delta^2)\), a saving even on the negative family. Thus this is a sign test for the full physical residual covariance, with both time atoms, before imposing any pairwise frequency decomposition.

The top-norm offset evolves with the first physical norm:
\[
 A'-A=\left(\frac1{1+\kappa_{j_2}^2}-\frac1{1+\kappa_{j_1}^2}\right)m
                  +\frac{s}{1+\kappa_{j_2}^2}+O(\sqrt X).
 \tag{7}
\]
The coefficient of \(m\) is a fixed nonzero number. Across the available first norms, offsets have absolute size \(\asymp X\) and range over an interval of length \(\asymp\Delta\). The two \(Q\)'s differ by order \(\sqrt X\) because \(Q/\sqrt X\to c/\sqrt{2(1+c^2)(1+\kappa_j^2)}\) on each ray, with distinct limits. The two angles have distinct limits \(\arctan(1/c)\). The pairs are outside the near-parallel case of (2). Taking \(c=2\) on both rays, while keeping their different \(j\)'s, gives macroscopic offsets *inside* that case and across the same growing range of offset centers.

Here is the aggregate size with distinct anchors and genuine labelled multiplicities. For fixed \(q\), an allowed interval of first norms of length \(D_0\gg H\) contains \(\asymp D_0/(\sqrt X q)\) first addresses. For each first norm and any \(q'\ne q\), either designated interval for \(s\) contains \(\asymp H/(\sqrt X q')\) second addresses. The latter follows from the actual quadratic spacing, uniformly in \(m\), since \(b<1/6\). The split-prime reciprocal sum after removing equal anchors is \(\sum_{q\ne q'}1/(qq')\asymp L^{-2}\). Weight bounds (1) and (6) therefore give, over the central first-norm interval of length \(\asymp\Delta\), a lower bound \( \gg\mu^2/X\) on positive residual covariance from the positive family, and \(\gg\mu^2 H/(X\Delta)\) on the magnitude of negative residual covariance in the separate negative family. The positive sharp overlap has the same lower bound as the positive residual covariance. The two aggregate magnitudes are also at most the displayed scales times \(O((1+\log L)^2)\).

For instance choose offset-bin width \(D_0=X^{4/5}\) and take any inner subinterval of the available offset range of length a fixed positive fraction of \(\Delta\). It contains \(\gg\Delta/D_0\) disjoint such bins. Equation (7) gives an interior first-norm interval of length \(\asymp D_0\) for each bin, with \(O(H+\sqrt X)=o(D_0)\) movement from the second norm and error. The corresponding covariance lower bounds in each bin are those above times \(D_0/\Delta\). Thus a termwise \(o(w_iw_jH/\Delta)\) estimate for all overlapping macroscopic-offset pairs, or a termwise sign rule based on the offset bin alone, fails even along growing families. These examples are too small to obstruct a collective bound at the scale \((215/112)\mu^2\). They identify the limitation of the termwise shortcut at its own scale.

## 3. The absolute covariance budget fails at the target scale

Use \(GX^{17/20}\le\Delta\le X^{7/8}\). Let \(\mathcal D\) be the original ordered pair complement on short \(J\) after the paid equal-anchor, nearby-pivot, zero-centered top-norm band and two-candidate removals. One may additionally remove the power-saving angle bands from (2). Write \(\mathcal P_{\mathcal D}\) for its sharp same-start overlap and \(\mu_i=\mathbb E_J F_i\). The historical removals and (2) cost \(o(\mu^2)\) in the absolute residual covariance, the sharp product and the independent-start product. For the last assertion the historical proofs use the same pointwise partner envelope for the product of means. The rows with two possible bottoms also have total mean \(o(\mu)\). We may therefore use \(\sum_{(i,j)\in\mathcal D}\mu_i\mu_j=\mu^2+o(\mu^2)\). The remaining labelled rows have one possible bottom, or contribute zero sharp mass.

For pairs with intersecting supports, the independent-start product is negligible:
\[
 \sum_{I_i\cap I_j\ne\varnothing}\mu_i\mu_j
   \ll \frac{H}{\Delta}(1+\log L)\mu^2=o(\mu^2).
 \tag{8}
\]
In fact, intersection forces \(|m_i-m_j|\le H\). For each \(i\), apply the pinned fixed-rank unweighted short count to this real interval, with the actual \(q'\)-gate, and use the uniform Brun weight bound in (1). The total partner atom weight is \(O(H(1+\log L)/L^2)\). Multiplication by \(H/\Delta\) bounds the partner mean, and summing \(\mu_i\) gives (8). Endpoint contacts between half-open intervals may be included in this upper bound. For disjoint supports the sharp centered term is exactly \(-\mu_i\mu_j\).

The sum of absolute errors in replacing residual by sharp centered covariances over any physical pair set is \(O((\Delta/X)\mu^2)=o(\mu^2)\). Indeed the sum of centered oscillations of the positive \(\Lambda_i\)'s is \(O((\Delta/X)\mu)\) by (1), and \(\sum_i\mathbb E_J|F_i-\mu_i|\le2\mu\). Thus the entire charged absolute sum has the exact asymptotic reduction
\[
 \sum_{(i,j)\in\mathcal D}|\operatorname{Cov}_J(R_i,R_j)|
 =\mathcal P_{\mathcal D}+\mu^2+o(\mu^2)
 \ \ge\ (2-o(1))\mu^2.
 \tag{9}
\]
For the inequality, the full sharp product satisfies \(\mathbb E_J F_3^2\ge\mu^2\), and the paid sharp pieces cost \(o(\mu^2)\). To obtain the identity, on overlapping supports use \(\big||a-b|-a\big|\le b\) for \(a=\mathbb E_J(F_iF_j)\ge0\) and \(b=\mu_i\mu_j\ge0\); charge the error by (8). On disjoint supports the absolute sum is the independent-start product. In particular the absolute residual covariance sum cannot pay even a \(215/112\) budget. The target \(215/112\) is on the sharp overlap, whose signed residual target is \(103/112\).

There is also an obstruction on genuinely macroscopic offsets alone. For any fixed \(\eta>0\), let \(\mathcal D_{\eta,0}\) be the complement pairs with \(|A'-A|\ge\eta X\) and disjoint supports. There is a finite constant \(C_0\), independent of \(\eta\), for which
\[
 -\sum_{(i,j)\in\mathcal D_{\eta,0}}\operatorname{Cov}_J(R_i,R_j)
 \ \ge\ (1-C_0\sqrt\eta-o(1))\mu^2 .
 \tag{10}
\]
We need only an upper bound on the mean in any \(A\)-interval of length \(2\eta X\), uniform in its center. Here is the localization of the inherited first count. At fixed pivot \(Q\), restriction to that interval adds a single \(u\)-interval since \(u>0\). The joint anchor completion is uniform on real \(u\)-subintervals. Intersect each of the same \(K=\lceil X^{1/12}q^{-1/2}\rceil\) affine pieces with that interval. The per-piece completed error and its number are unchanged, and the positive curved-strip main term is bounded by the unrestricted term. Thus the exact localized norm mass on any real norm interval in \([X/4,2X]\) differs from its localized continuous main term by \(O_\epsilon(X^{5/6+\epsilon})\) per anchor, with a constant independent of \(\eta\) and the endpoints. The restriction commutes with the four root branches and their collision corrections, including the extra prime digit when \(q\mid Q\). [Joint anchor first count, formula (2)](https://github.com/Samsen879/a303656/blob/bce5f7c549e553c146767cf6ebda51559988a974/analysis/gap24_native_f3_joint_anchor_variance/PROOF.md#the-weighted-interval-and-longer-window-variance)

An elementary lattice-square cover gives \(O(\eta X+\sqrt X)\) tops in any such annulus. The weight envelope from the native count obeys \(w_q(A)\ll W_g(A)/L\) and the pinned weighted top estimate \(\sum_{\rho}W_g(A)^2\ll X\) on the full chart. Cauchy–Schwarz gives a localized total \(O(X\sqrt{\eta+X^{-1/2}}/L)\) of the weights for each anchor. The continuous density on that annulus is therefore \(O(\sqrt{\eta+X^{-1/2}}/(qL))\) uniformly over the two physical edges. Integrating the localized first count for the actual real windows and summing over the anchors gives
\[
 \sum_{i:A_i\in I}\mu_i
 \ll \mu\sqrt{\eta+X^{-1/2}}+
            H X^{5/6+b+\epsilon}/\Delta
 =O(\mu\sqrt\eta)+o(\mu).
\]
The integration uses the interval-count error on each translated real prefix of length \(\Delta\), by Fubini over the physical \(H\). Take \(\epsilon>0\) with \(5/6+b+\epsilon<17/20\). In particular the stated error comes from that prefix estimate, rather than from a pointwise first-mass claim at \(H\). [Squared top weight and short survivor inputs](https://github.com/Samsen879/a303656/blob/3228d51382f0d1e7d4722868ac775edf40dff9b3/analysis/gap24_local_centered_second_moment/PROOF.md#positive-estimates-with-the-actual-graded-cut)

Summing the independent means of near-norm partners against \(\mu_i\) shows they cost at most \((C_0\sqrt\eta+o(1))\mu^2\). Remove those pairs, the paid classes and the overlapping independent products of (8). On the remaining disjoint pairs the sharp covariance equals minus the mean product, and the continuous replacement still costs \(o(\mu^2)\). This proves (10). Choose, for instance, \(\eta\) so that \(C_0\sqrt\eta\le 9/448\). Then the absolute charge on the genuinely macroscopic disjoint sector alone exceeds \((103/112)\mu^2\) for sufficiently large \(X\). The contribution itself is negative. The proof gives a positive fixed offset fraction through the finite inherited constant \(C_0\), whose numerical value has not been evaluated.

## Remaining signed estimate

The original sharp overlap on \(\mathcal D\) still needs a bound below \((215/112)\mu^2\) with a fixed margin. Equations (9) and (10) give obstacles to bounding the full signed covariance by absolute pair costs. The sharp positive overlap still requires its own estimate. The prior exact variance partition extends the reduction to longer \(J\). The pointwise assertion here concerns the conditional partner incidence in Section 1. All covariance and residue-zero threshold statements use the actual start average. [Historical overlap threshold and variance partition](https://github.com/Samsen879/a303656/blob/2a47a78af00bc152f243f45d0ef96e8571416bef/analysis/gap24-native-physical-covariance-complement/PROOF.md#3-the-remaining-comparison)

## Offline replay

The local source SHA-256 pins are as follows.

- Physical row complement. cd9b412dbe2b4069fa67c5a1ab2727f22db6e3d9ab01eaebdcb747bd1d89c755
- Native joint anchor first count. bd12853cbf2acac63fa43682afea123f5f4575c07c0fbb5f91a7dddd1c23d58a
- Local second moment and squared top weights. 088b8733bbb88ae0a72a6e080fd94a1b422cfe1b1a03088d61971e981b9cfad2

The following standard-library check verifies exact ray marks, both phase choices, the prime roots and geometric absence of a second bottom, both time atoms, disjoint and overlapping centered signs, and aligned and separated angular examples at true macroscopic offsets. It also checks the exponent balances in (2)–(4). The analytic proof supplies the growing-family counts.

The exact standard-library fixture is in replay.py.

Cold replay from any directory, using the absolute path to this file.
~~~sh
awk '/^~~~python$/{in_code=1;next} /^~~~$/{if(in_code)exit} in_code' /absolute/path/PROOF.md | python3 -I -B -
~~~

Expected output.
~~~text
phase 73: true marked rays, three macroscopic bins with both signs, aligned and separated angles, sharp endpoints passed
phase 181: true marked rays, three macroscopic bins with both signs, aligned and separated angles, sharp endpoints passed
PASS: angular incidence exponents and exact centered-overlap controls
~~~
