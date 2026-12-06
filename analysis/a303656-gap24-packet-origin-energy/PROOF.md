# Disjoint CRT packets leave a full-scale diagonal in the three-anchor Gap-24 correlation

Use either native phase 73 or 181 modulo 216 and \(m=3\bmod5\). Keep the original primitive high-top determinant-six chart, the coprime-pivot mask, and three distinct private split anchors \(q,p,p'\in[X^b,2X^b)\), \(\beta/2<b<\beta<1/87\). The source and both partners use their actual nonzero isotropic marked legs. Write \(H=CX^{2/3}\), \(J=[U,V]\subset[X/3,X]\), \(\Delta=V-U\), and retain the pinned range \((\log\log X)X^{17/20}\le\Delta\le X^{7/8}\). Use the literal supports
\[
 I_i=J\cap[m_i-H,m_i)\cap[A_i+36/A_i-12+H,\infty)
\]
and original Brun weights \(w_i=-y(q_i)P_{q_i}(A_i)(1-R_{q_i}(A_i)/q_i)\). Put
\[
 f_i(Z)=w_i{\bf1}_{I_i}(Z),\qquad c_i=f_i-\mathbb E_Jf_i,\qquad
 F=\sum_i f_i,\qquad \mu=\mathbb E_JF\asymp H/L^2,\quad
 L=1+\log X,\quad W=1+\log L .
\]
The original envelope gives \(\sup_JF\ll\mu W\).

This note concerns the unit-frequency part of the three-distinct-anchor sum, after specifying its exact local function. It does not use the previously proved bounds for zero components or for short mixed-character packets. The new average is over the common **frequency partition origin**, while the actual real-time integral remains in place.

**Result.** For a partition of the combined CRT frequency circle into packets of length at most \(M^{13/24}\), \(M=pp'\), delete one such packet or a fixed number of them. With a common translated origin, the averaged signed off-diagonal between the surviving packets in the local square is \(O(\mu^3W^2X^{-11b/12})\). The averaged diagonal, and the averaged squared full surviving kernel, are both \((1+O(X^{-11b/12}))\) times the native positive weighted centered mass, which is at least \((1-o(1))\mu^3\) on the stated pool. Thus even this genuine orthogonality cancels only the packet cross terms. For most common origins the remaining local squared kernel still has full-scale mass. This is an obstruction to a packet square-mean saving against the positive centered measure, not a lower bound for the original signed three-anchor sum.

## 1. The actual unit kernel and the exact time measure

For a fixed source top \(Q,u\), branch \(\sigma\), own anchor \(q\), own orientation, and native bottom residue, let \(n\) be the literal source progression index
\[
 z=z_0+1080Qq\,n,\qquad w=(6+uz)/Q .
\]
The determinant sign at \(q\) in the product of the two correlations has its common source scalar squared out. It leaves the exact sign of the product of the two partner split coordinates at \(q\). At a partner prime \(s=p,p'\), with its actual orientation \(\tau_s\), the source factor and exact privacy mask are
\[
 F_s(n)=\chi_s\!\left(Q-\sigma6/Q+\tau_s\omega_s u+
                      \sigma(\tau_s\omega_s-u/Q)z\right)
                    {\bf1}_{s\nmid m(m+24)},\qquad \omega_s^2=-1\bmod s .
\]
Let \(Z_s=s^{-1}\sum_{n\bmod s}F_s(n)\). When \(s\nmid A_i\), the affine slope is a unit and there are at most four privacy holes. Thus \(|Z_s|\le4/s\) by summing the unmasked affine Legendre character. On each unremoved class, \(|F_s(n)|=1\); any zero of the affine character is among the forbidden classes. The exact normalized unit-frequency function for \(M=pp'\) is therefore
\[
 G(n)=(F_p(n)-Z_p)(F_{p'}(n)-Z_{p'}).
 \tag{1}
\]
The functions \(F_s\) retain all private residues, and (1) describes the two nonzero local frequency indices without any estimate for their removed axes. The true source row is private at both primes, so
\[
 |G(n)|^2=1+O(p^{-1}+{p'}^{-1})
\]
at that row. The same local magnitude bound holds at arbitrary digits off the two sets of holes, and \(\|G\|_\infty\le4\) everywhere. The unchanged signs from the actual source and partners have modulus one and may multiply every spectral packet.

For each triple and real start use the positive measure
\[
 d\nu(i,j,k;Z)= f_i(Z)|c_j(Z)c_k(Z)|\,dZ/\Delta,
\]
on genuine ordered triples. Write \(\mathcal N=\int d\nu\). This is the literal centered product, using \(\mathbb E_J f_i=w_i|I_i|/\Delta\); the absolute value defines the weight of the square-mean test. Neither physical atom is moved. In particular this measure is not an independent-start replacement.

The mass has \((1-o(1))\mu^3\le\mathcal N\ll\mu^3W^2\) on the stated native pool, including the generic slope restriction \((pp',A_i)=1\). For the lower bound start with \(\mathbb E_J F^3\ge\mu^3\). The prior positive pair prunings of equal anchors, nonprivate directions, degenerate own marks, and own or cross anchor-pivot sharing have power savings at the pair scale. Multiplying each by \(\sup F\ll\mu W\) and using a union bound makes their triple cost \(o(\mu^3)\). For cross slope failures count, for each source, the \(O_b(1)\) dyadic anchor divisors of its nonzero \(A_i\), then charge their partner mass by the pinned per-anchor envelope \(O(\mu LW X^{-b})\). This also costs \(o(\mu^3)\) in the positive triple overlap. These are only positive mass comparisons for the pool, not bounds on the sought sign. Wherever all three hits are sharp and active, \(|c_jc_k|\ge (1-H/\Delta)^2 f_jf_k\) since \(|I_j|,|I_k|\le H\). The upper bound follows from \(\mathbb E F(F+\mu)^2\). Further ordered masks may be retained throughout with the same result **relative to their own \(\mathcal N\)**; the full-scale lower bound refers to the indicated pool. [Pinned positive pair prunings](../a303656-gap24-partial-crt-cells/PROOF.md#3-obstruction-on-the-phase-marginals-with-the-pivot-frozen) · [Power margin for anchor-pivot sharing](../a303656-gap24-critical-common-pivot-tail/PROOF.md)

## 2. Exact translated-packet second moment

Use \(e_M(x)=\exp(2\pi ix/M)\) and normalized Fourier coefficients \(\widehat G(h)=M^{-1}\sum_xG(x)e_M(-hx)\). Choose a partition of the circle \(\mathbb Z/M\) into consecutive packets \(B_\ell\) of lengths \(R_\ell\le R_*\), \(\sum_\ell R_\ell=M\). For origin \(a\), let
\[
 S_{\ell,a}(n)=\sum_{h\in B_\ell+a}\widehat G(h)e_M(hn).
\]
The function \(G\) has only unit Fourier support, so each \(S\) automatically pays only the intended modes. For arbitrary \(G\) and arbitrary subset \(B\) of the circle,
\[
 \mathbb E_a S_{B,a}(n)=\frac{|B|}{M}G(n),\qquad
 \mathbb E_a|S_{B,a}(n)|^2
   =\frac1{M^2}\sum_{x\bmod M}|G(n+x)|^2
                                  \left|\sum_{h\in B}e_M(hx)\right|^2 .
 \tag{2}
\]
Indeed Fourier inversion in \(n+x\) gives \(S_{B,a}=M^{-1}\sum_x G(n+x)e_M(-ax)\sum_{h\in B}e_M(-hx)\). Averaging a excludes each \(x\ne0\); squaring keeps exactly equal \(x\)'s. The right-hand side is at most \(\|G\|_\infty^2|B|/M\). This is a translate average on the frequency circle at a fixed **actual** source index. It needs no pseudorandomness in the physical rows or Kerr-type estimate.

For a packet of length \(R\) write \(D_R(x)=\sum_{j=0}^{R-1}e_M(jx)\). At a given class \(x_0\bmod s\), \(s\mid M\), the Dirichlet weight obeys the exact upper bound
\[
 \frac1{M^2}\sum_{x\equiv x_0\bmod s}|D_R(x)|^2
 \le \frac{R}{Ms}+\frac{R^2}{M^2}. \tag{3}
\]
Summation in that progression keeps only pairs \(j,k\) with \(j=k\bmod M/s\). Their number is at most \(R\lceil R/(M/s)\rceil\), and the normalization is \((M/s)/M^2\). This proves (3) including a class immediately next to the peak of the Dirichlet kernel.

On a generic native triple the holes of \(F_p\) and \(F_{p'}\), after translation by the true \(n\), occupy at most four classes at each prime. Thus (2), (3), and the exact modulus bound off the holes give, uniformly in the source digit and every subset \(\mathcal L\) of surviving packet indices,
\[
 \mathbb E_a\sum_{\ell\in\mathcal L}|S_{\ell,a}(n)|^2
 = \sum_{\ell\in\mathcal L}\frac{R_\ell}{M}
       +O\!\left(\frac1p+\frac1{p'}+\frac{R_*}{M}\right).
 \tag{4}
\]
In the error use \(\sum R_\ell^2/M^2\le R_*/M\). No term here is bounded by completing an individual packet at its fixed origin.

## 3. Complementary packets and their cross terms

Delete a designated collection of packets of total cardinality \(d\), and let \(E\) be their union before translation. The following also holds for an arbitrary translated deleted subset in the expression for the surviving full kernel. Put \(S_{\rm rem,a}=\sum_{\ell\ {\rm retained}}S_{\ell,a}=G(n)-S_{E,a}\). Equation (2) yields the exact identity
\[
 \mathbb E_a|S_{\rm rem,a}(n)|^2
   = (1-2d/M)|G(n)|^2+\mathbb E_a|S_{E,a}(n)|^2
   =1+O(p^{-1}+{p'}^{-1}+d/M).
 \tag{5}
\]
In particular no **untranslated** short-band estimate has been invoked. Subtract (4) from (5). The resulting signed off-diagonal
\[
 \mathbb E_a\sum_{\substack{\ell\ne\ell'\\\ell,\ell'\ \rm retained}}
                  S_{\ell,a}(n)\overline{S_{\ell',a}(n)}
\]
is \(O(p^{-1}+{p'}^{-1}+(R_*+d)/M)\) at every actual generic digit. Thus translating produces a genuine cancellation of the cross terms while leaving a diagonal of size one.

Take one common \(\theta\in[0,1)\) and use \(a=\lfloor M\theta\rfloor\) for every modulus in the native sum. It is uniform for each \(M\), without independent random origins across triples or moduli. Integrate (4) and (5) against the original \(\nu\). With \(R_*\le M^{13/24}\) and \(d=O(R_*)\), the relative error is \(O(X^{-11b/12})\), giving the announced off-diagonal bound and the diagonal lower bound. This holds with either phase separately. It also holds with any signed measure bounded in magnitude by \(\nu\) **as an absolute bound for the averaged cross term**. The lower bound itself uses the positive measure \(\nu\).

The remaining kernel itself has full-scale squared mass for most common origins. Indeed if \(\delta=\sup d/M\), (2) implies
\(\mathbb E_\theta\int |S_{E,a}|^2\,d\nu\le16\delta\mathcal N\).
Except for a set of origins of measure \(O(\delta^{1/2})\), the integral is at most \(O(\delta^{1/2}\mathcal N)\). The triangle inequality in this positive \(L^2\) space gives
\[
 \int |S_{\rm rem,a}|^2\,d\nu
       =(1+O(X^{-b}+\delta^{1/4}))\mathcal N .
\]
No analogous claim for every deterministic erased interval or simultaneous diagonal concentration is needed.

Finally the original unsquared signed term behaves differently. Multiplying the first identity in (2) by the true signed centered weights, the common-origin average of the surviving signed sum equals the full unit sum with each tuple weighted by \(1-d/M\). Its difference from the full unit sum is at most \(O(\delta\mathcal N)\). Packet-origin averaging alone does not reduce that unsquared correlation; what remains is cancellation across true rows with their actual signed centered weights. In particular the calculations above give no nonzero lower bound for the signed sum itself.

## 4. A deterministic fixed deletion on a native source ray

There is also a fixed-deletion control without averaging the packet origin. Work on either original native source ray \((c,d)=(2,427)\), \(j=270\) for phase 73 and \(j=100\) for phase 181, with \(t=dj+2-2c,\ \kappa=t/d\) and
\[
 Q=cu+d,\qquad w=(tu+6)/d,\qquad z=(tQ+6c)/d .
\]
Fix the actual source branch, own orientation and a large eligible \(q\), on the genuine progression \(u\equiv656\bmod1080,\ tu\equiv-6\bmod d\) and its own \(q\)-root. The excluded finitely many primes of the fixed ray are as in the pinned source-ray proof. Fix two true partners of distinct anchors \(p,p'\), both private at \(q\), with their actual branch orientations, and retain the source privacy and coprime pivot tests at \(p,p'\). This control may be evaluated for every real source start and every norm subinterval of length \(\asymp H\) inside its literal hit interval. Require the true high-top chart as before. It is a bound relative to this ray's actual positive mass, not an estimate of the ray's share in the full pool.

For a fixed partner prime \(s\) put \(\vartheta=\tau_s\omega_s\). The pure affine character at the source progression index has its root \(n_{0,s}\). At the actual source value its translated argument is exactly
\[
 x_s=n-n_{0,s}
     =\frac{1+\sigma\vartheta\kappa}{1080q\,\sigma\vartheta}
       +\frac{6(-1+\vartheta c)}
              {1080q\,d\,\vartheta\,(Q+\vartheta u)}
       \pmod s .
 \tag{6}
\]
This follows by writing the split source coordinate as
\((1+\sigma\vartheta\kappa)(Q+\vartheta u)+(6\sigma/d)(-1+\vartheta c)\)
and dividing by its derivative in the actual \(n\) digit, \(1080q\,\sigma(\vartheta Q-u)\). The varying real progression origin in \(n\) cancels. Outside the pole, (6) is injective as a function of \(u\bmod s\): \(Q+\vartheta u=(c+\vartheta)u+d\), and the multiplier of its reciprocal is nonzero for \(s\nmid 6d(1+c^2)\). Pruning the fixed-ray bad primes makes the norm polynomials nonconstant modulo \(s\), so all primitive/privacy/pivot holes delete only \(O(1)\) residues at each partner prime. CRT gives an injection into the combined dual residue \(x\bmod M\) in each full \(u\)-period modulo \(M\).

Let \(E\) be any one prescribed set of combined frequencies of cardinality \(d_E\le M^{13/24}\), fixed for the ray and these partner types independently of the source row. The pure character contribution deleted at a source row is a unit phase times the Fourier projection of the primitive Jacobi character at \(x\). Across one complete physical \(u\)-period, its squared sum on the retained source rows is at most \(d_E\) by the injection and Parseval, since every unit coefficient has magnitude \(M^{-1/2}\). The exact private holes change each unit coefficient by \(O(M^{-3/4})\) using their support at at most four classes at either prime. Thus they add a uniform pointwise deleted error \(O(d_E M^{-3/4})\). These facts use only complete Gauss sums and the actual fractional-linear coordinate.

The exact physical \(u\)-interval has \(N\asymp H/(q\sqrt X)\gg M\) indices before the two partner privacy tests. The progressions remain long because \(b<1/87\). The retained density is \(1-O(1/p+1/p')\) with additive \(O(M)\) in counting these complete periods and the edge; weights satisfy \(1/L\ll w_i\ll W/L\). Bounding the first and final incomplete intervals by complete nonnegative squared sums gives
\[
 \frac{\sum_i w_i |P_EG(n_i)|^2}{\sum_i w_i}
   \ll W\left(\frac{d_E}{M}+d_E^2M^{-3/2}\right)=o(1) .
\]
Both sums use the same actual source norm cuts and retained rows. Since \(|G(n_i)|^2=1+O(1/p+1/p')\) on those rows, the fixed complementary projection has weighted squared mean \(1+o(1)\). One may multiply by the two partners' original centered factors in absolute value and integrate the real starts, using the same sharp norm pieces on both sides. This supplies a deterministic native adverse control even for a specified short deletion. The full-pool scale statement in Section 3 instead uses the common-origin average.

## Verification

Run `python3 -I -B verify.py` for both exact native phases. It reconstructs the true \(41,73,53\) triples and both endpoint atoms, verifies the centered time product, checks (3) as a symbolic cyclotomic identity on the actual privacy holes and verifies the actual injective map (6), and replays the translated diagonal and remaining-square identities in two exact finite fields. The finite lower bounds for their real values are certified by rational inequalities from the hole counts, without trigonometric rounding. The field calculations are finite controls, and the analytic uniform estimates follow from (2)–(5).

Local source pins

- [Original three-anchor CRT kernel and native witness construction](https://github.com/Samsen879/a303656/pull/3325) · 2d2020993f8e5f691eb9aab8c4c7f0825462ede22048c3bf518a8086af6c031e
- [Positive sharp-pool prunings](../a303656-gap24-partial-crt-cells/PROOF.md) · 764960563db104c0bcadc4507854d5276b6c59235fffa605f62d69faef50e336
- [Own and cross pivot power margins](../a303656-gap24-critical-common-pivot-tail/PROOF.md) · 083712148c1d25c378e3f1a51af275bddfbf863131ea4f90a26cf0eb33f48f3cd

- [Pinned fixed source rays and affine anchors](https://github.com/Samsen879/a303656/pull/3301) · 96741f85fe700a0f586405440f28cf4357d7c10358b73034d046175a3d454dea
