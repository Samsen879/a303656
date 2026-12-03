# A native split-leg character bound for the private-anchor row array

Use either phase \(73,181\bmod216\) separately, \(m=3\bmod5\), the primitive top \((Q,u)\equiv(659,656)\bmod1080\), \(0<u<Q\), \(A=Q^2+u^2\in[X/10^6,X/1000]\), and the exact determinant \(Qw-uz=6\). Write \(v_\sigma=(Q-\sigma w,u+\sigma z)\), \(\sigma=\pm1\), with squared norm \(m+12(1-\sigma)\). Keep a true split own anchor \(q\in[X^b,2X^b)\) and a distinct private split prime \(p\) in the same dyad, \(\beta/2<b<\beta<1/87\). Thus \(q\mid |v_\sigma|^2\) on the fixed own branch, and both norms miss \(p\). Require \(\gcd(Q,qp)=1\), the previously retained coprime-pivot mask. Define \(H=CX^{2/3}\), \(L=1+\log X\), and the real start interval \(J=[U,V]\subset[X/3,X]\), \(\Delta=V-U\). The sharp support is \(J\cap[m-H,m)\cap[a_0+H,\infty)\), \(a_0=A+36/A-12\). The bulk cut is automatic in this chart for large \(X\). The exact weight is the original \(w_q(A)=-y(q)P_q(A)(1-R_q(A)/q)\), including all optional primes and marks. [Native anchor weights and cuts](https://github.com/Samsen879/a303656/blob/bce5f7c549e553c146767cf6ebda51559988a974/analysis/gap24_native_f3_joint_anchor_variance/PROOF.md)

Choose \(\omega_q^2=-1\bmod q\) and a fixed split line \(v_{\sigma,2}=\varepsilon\omega_q v_{\sigma,1}\), \(\varepsilon=\pm1\). Let \(\chi\) be any nonprincipal multiplicative character at \(q\), extended by zero at zero. Write \(S(Z)\) for the actual signed hit array on this line and branch, with multiplier \(\chi(v_{\sigma,1})\). A second permissible multiplier is \(\psi(v_{\sigma,1}+\tau\omega_p v_{\sigma,2})\) for either fixed \(\tau=\pm1\) and any nonprincipal multiplicative \(\psi\bmod p\). This uses the actual private leg coordinate at \(p\), where both split coordinates of \(v_\sigma\) are nonzero.

**Results.** With only the own character, still retaining privacy and both pivot exclusions, we have
\[
 |\mathbb E_J S|
 \ll_\epsilon \frac H{qL} X^\epsilon
      \left(q^{-1/2}+p^{-1}+\frac{q X^{5/6}}{\Delta}\right).
 \tag{1}
\]
In particular this saves a power at the original \(\Delta\ge(\log\log X)X^{17/20}\), for the whole given \(b\)-range. With both nonprincipal multipliers,
\[
 |\mathbb E_J S|
 \ll_\epsilon \frac H{qL} X^\epsilon
      \left(\frac1{p\sqrt q}+\frac{q p^{2/3}X^{5/6}}{\Delta}\right).
 \tag{2}
\]
This saves a power for \(\Delta\ge X^{5/6+5b/3+\eta}\) with fixed \(\eta>0\), including \(\Delta\ge X^{7/8}\) for all the listed \(b\). For \(b<1/100\) it also saves a power on the original \(X^{17/20}\) range. These are actual signed row-array means. They apply to the independent-start character terms after rank-one factorization, with the required averaging of at least one of the two starts. No same-start character covariance estimate is inferred.

## 1. The own split phase and its complete hybrid sums

On the chosen native line write \(t=u-\varepsilon\omega_q Q\). Solving \(Qw-uz=6\) and \(v_{\sigma,2}=\varepsilon\omega_q v_{\sigma,1}\) gives
\[
 z=\sigma\varepsilon\omega_q Q-\frac6t,\qquad
 x_q(u)=v_{\sigma,1}=-\varepsilon\omega_q\frac{A-6\sigma}{t}.
 \tag{3}
\]
At \(t=0\) there is no point on this line, because the remaining equation would require \(6\varepsilon\omega_q=0\). The numerator of the second rational function is nonzero at the sole finite pole because \(A=0\) at \(t=0\). Thus it has a simple pole and is not an \(e\)-th power of a rational function for the order \(e>1\) of \(\chi\). At \(x_q=0\) the marked vector vanishes; its character is zero, so there is no overlap cost from the two split lines.

For all complete frequencies \(h,k\), the \(q\)-factor coming from the actual marked inverse branch is bounded by \(O(\sqrt q)\):
\[
 \sum_{t\ne0}\chi(x_q(u))\bigl(1-R_q(A)/q\bigr)
        e_q\!\left(ku+h\left(c-\frac{c_1}{t}\right)\right)
       \ll \sqrt q .
 \tag{4}
\]
Here \(c,c_1\) include the fixed invertible CRT scalars and digits; \(c_1\ne0\). This is the classical mixed rational-function Weil bound in bounded degree. The multiplicative non-power condition follows from (3), even when the quadratic numerator has a repeated root. If the additive character is present, its rational argument has a simple pole at \(t=0\) or at infinity unless it is constant; the non-power condition also covers the constant case. The actual factor \(1-R_q(A)/q\) changes the uncorrected complete sum by \(O(1)\), since \(0\le R_q\le4\). It is retained in all incomplete sums. In particular (4) applies to the zero-bottom-frequency coefficients and bounds the normalized additive coefficients of the own factor by \(O(q^{-1/2})\). [Mixed rational-function bound, Lemma 3.1](https://arxiv.org/pdf/2211.08452)

## 2. The private prime with a second character

For (2), keep the exact private mask at \(p\). At fixed \(u\), using \(w=(6+uz)/Q\bmod p\), the other split coordinate is
\[
 \ell_p(u,z)=Q-\sigma 6/Q+\tau\omega_p u
                +\sigma(\tau\omega_p-u/Q)z .
 \tag{5}
\]
The coefficient of \(z\) vanishes at one \(u\) modulo \(p\). For each fixed \(u\) the private mask removes at most four \(z\)'s. This follows by factoring the two norms into their two affine split factors. Away from the two exceptional \(u\)'s with \(A=0\bmod p\) the factors are nonconstant; at an exceptional \(u\), every factor with zero slope is a nonzero constant, since \(Qw-uz=6\) and \(p\nmid6\). Thus no whole fibre is removed.

At nonzero bottom frequency let \(a(u)z+d(u)\) denote (5), transformed by the fixed native affine change of \(z\) if present. Before the privacy holes, summation in \(z\) off the single pole \(a(u)=0\) gives a Gauss sum times
\(\overline\psi(h/a(u))e_p(-h d(u)/a(u))\). Its prefactor has magnitude \(\sqrt p\). Complete the remaining sum over \(u\), including any additive frequency \(k u\). The character of the nonconstant linear \(a(u)\) and the rational phase of bounded degree meet the same mixed Weil bound, giving \(O(p)\) for the two-variable complete sum. At the pole the \(z\)-sum for \(h\ne0\) is zero. At \(h=0\) each non-pole \(z\)-sum before privacy is zero, and the lone pole costs at most \(p\). Removing the privacy holes changes either complete sum by \(O(p)\). In this paragraph \(h\) is reduced modulo \(p\), so \(h=0\) includes any integer frequency divisible by \(p\).

The optional variable at \(p\) enters the same completed sum. Expand the exact squarefree polynomial \(P_q=P^{(0)}+t_p P^{(1)}\), where \(t_p=y(p)R_p(A)/p\); the second term is zero if \(p\) is absent. The two polynomials in the remaining digits have normalized \(\ell^1\) norm \(L^{O(1)}\) as functions of \(u\) at fixed \(Q\). This follows from the bounded original coefficients and the pinned \(O(1/\pi)\) norm of each optional prime variable. The \(p\)-factor is now the privacy-and-character sum times \(1\) or \(t_p(u)\). The latter has bounded normalized Fourier norm, so it only shifts the completed \(k\)'s and preserves \(O(p)\). The zero-bottom-frequency average over \(z\bmod p\), as a function of \(u\), has mean absolute value \(O(1/p)\): each non-pole value is \(O(1/p)\) by the at most four holes, and the pole has mass \(1/p\). Hence every one of its normalized Fourier coefficients is \(O(1/p)\). This treats the actual two-prime dependence and all remaining Brun variables. [Original optional Fourier extraction](https://github.com/Samsen879/a303656/blob/c153f64423634d488cee8471364a8e9346dd98a5/analysis/gap24_graded_affine_start_mean/PROOF.md)

## 3. Real affine endpoints and the weighted norm interval

Here are details of the cutoff in the actual \((Q,u,z,w)\) lattice. Fix \(Q\asymp\sqrt X\) in the chart and \(u\equiv656\bmod1080\). Since \(Q\) is a unit modulo 1080, the phase and residue test is a fixed union of \(O(1080)\) values \(z_0\bmod1080\); the companion digit is determined. In \(z=z_0+1080z'\) the exact row condition gives an inverse residue for \(z'\bmod Q\) with unit coefficient. CRT joins it to (3) modulo \(q\). In the mixed case keep the full \(p\)-digits of \(u,z'\) in the private factor of Section 2.

Consider an affine bottom interval in \(z'\), over a real interval of \(u\). In a fixed \(z'\bmod p\) slice its progression modulus is \(P=pqQ\) (use \(p=1\) in the single-character calculation before privacy). Use the original affine-endpoint Vaaler and Fejér estimates with degree \(P\). In the signed sawtooth polynomial, sum the \(p\)-slices jointly. At integer frequency \(h\) the CRT completion in \(u\) has the following factors: at \(Q\) the ordinary inverse sum \(O_\epsilon(X^\epsilon\sqrt{Q(h,Q)})\); at \(q\) the bound \(O(\sqrt q)\) of (4); at \(p\) the full two-variable bound \(O(p)\) of Section 2. The real slope of the affine endpoint produces an arbitrary real additive twist in \(u\). Completing that twist over the interval costs a logarithm, and the fixed native \(u\)-class has Fourier norm one. Optional terms outside \(q,p\) give arbitrary such twists with their total norm \(L^{O(1)}\). The divisor bound
\(\sum_{1\le h\le P}\sqrt{(h,Q)}/h\ll_\epsilon X^\epsilon\) pays the signed polynomial.

Use a positive bound for the Fejér error and any literal endpoint atom. For this error drop all local signed factors and sum the \(p\)-slices. Their Fejér kernels are equally spaced in the progression variable by \(1/p\). The sum kills every frequency except multiples of \(p\); its coefficients become \(O(1/(qQ))\) at indices \(h=pj,\ |j|\le qQ\), exactly the single-anchor upper-bound scale. This uses the same affine endpoints on the slices. At \(q\) use the unweighted Kloosterman bound \(O(\sqrt{q(j,q)})\), and at \(Q\) the usual inverse bound. The normalized Fejér sum of their gcd factors is \(O_\epsilon(X^\epsilon)\) after taking out \(\sqrt{qQ}\). Thus the per-pivot affine error in the mixed case is \(O_\epsilon(X^\epsilon p\sqrt{qQ})\), and in the single case \(O_\epsilon(X^\epsilon\sqrt{qQ})\). Both actual endpoint conventions are included. [Affine atom control](https://github.com/Samsen879/a303656/blob/c153f64423634d488cee8471364a8e9346dd98a5/analysis/gap24_graded_affine_start_mean/PROOF.md) · [Single-anchor complete inverse sum](https://github.com/Samsen879/a303656/blob/bce5f7c549e553c146767cf6ebda51559988a974/analysis/gap24_native_f3_joint_anchor_variance/PROOF.md)

For a real norm interval \(I=(Y_0,Y_1]\subset[X/4,2X]\), both disk endpoints are smooth in \(u/Q\) with second derivative \(O(\sqrt X)\). Divide the chart into \(K\) affine pieces and use both endpoint secants, moving each by at most \(O(\sqrt X/K^2)\). Only such boundary strips can change the sharp count. For them use the positive single-anchor majorant (drop the private test and both characters only for this upper bound); the zero strip cost summed over pivots is \(O_\epsilon(X^{1+\epsilon}/(qK^2))\). The total affine errors and strips are thus
\[
 O_\epsilon\!\left(X^\epsilon\left[
             p X^{3/4}K\sqrt q+\frac{X}{qK^2}\right]\right)
\]
in the mixed case, with \(p=1\) in the single case. The zero term can be evaluated using the *actual* continuous length, by the same strip estimate. For this length, both the supremum and total variation in \(u\) are \(O(|I|/\sqrt X)\), by the difference of the two square roots with \(Y_i-a_0\asymp X\).

The zero term contains \(1/(qQ)\) times that length, up to the fixed native modulus factor. Its periodic signed \(u\)-factor is the \(q\)-factor in (4) at bottom frequency zero and the \(p\)-average in Section 2. Their CRT product has normalized additive coefficients \(O(q^{-1/2}/p)\) in the mixed case, or \(O(q^{-1/2})\) in the single case. Keep the true primitive condition by Möbius expansion over divisors of \(Q\), all coprime to \(qp\). On a progression so obtained, an arbitrary real twist has geometric-sum cost \(O(N+qp\log(qp))\) for an interval of \(N\) terms after summing the frequencies on the \(qp\)-grid. This follows by isolating the nearest frequency and summing reciprocal distances for all others. Here \(qp\ll\sqrt X\). Partial summation using the actual length variation and the optional Fourier norms, then summing the pivots, gives a mixed zero term \(O_\epsilon(X^\epsilon |I|/(p q\sqrt q))\); the single zero term omits the factor \(p\). Thus the weight dependencies do not absorb the character saving.

Take \(K=\lceil X^{1/12}q^{-1/2}p^{-1/3}\rceil\) in the mixed case and omit \(p\) for the single case. The two optimized norm-interval error bounds are respectively \(O_\epsilon(X^{5/6+\epsilon}p^{2/3})\) and \(O_\epsilon(X^{5/6+\epsilon})\). These are signed estimates for the sum in a *real norm interval*, and the zero terms have the additional bounds just proved. The single estimate to this point allows all rows missing or hitting \(p\) with \(p\nmid Q\). To restore privacy subtract rows hit at both \(q\) and \(p\). The original divided-form bound gives \(O(H/(qp))\) unweighted such addresses in each critical window. Multiplying by the exact weight upper envelope pays \(O(H(1+\log L)/(qpL))\) at each real start. [Two true-anchor short survivor count](https://github.com/Samsen879/a303656/blob/ac0d2d706367cb8e181bb64ebb42244d54df0749/analysis/gap24_log_smoothing_two_prime_survivors/PROOF.md)

## 4. The actual start average and the rank-one factor

For any fixed native address, integrating its two sharp atoms over the real starts is exactly the same as integrating the shifted real norm intervals:
\[
 \int_U^V {\bf1}_{Z<m\le Z+H}\,dZ
       =\int_0^H {\bf1}_{U+s<m\le V+s}\,ds .
\]
Both sides are the length of \(J\cap[m-H,m)\). The bulk cut is automatic here. Apply the signed norm-interval estimates for every \(s\), divide by \(\Delta\), and absorb logarithms into \(X^\epsilon\). This gives (1) and (2), with the optional variables and allocations unchanged. The two normalized error exponents at \(\Delta=X^{7/8}\) in (2) have a power margin since \(5/6+5/(3\cdot87)<7/8\). In (1) the analogous strict inequality is \(5/6+1/87<17/20\).

To link this to the prior rank-one diagnostic, fix \(q,p,\sigma,\sigma'\) and both split orientations. At \(q\) the source is \(x_i(1,\varepsilon\omega_q)\); hence
\(\det(v_i,v_j)=-\varepsilon\omega_q x_i(v_{j,1}+\varepsilon\omega_q v_{j,2})\).
At \(p\) the partner is \(x_j(1,\varepsilon'\omega_p)\); hence
\(\det(v_i,v_j)=\varepsilon'\omega_p x_j(v_{i,1}+\varepsilon'\omega_p v_{i,2})\).
The two-character phase product therefore factors, up to a unit phase constant, into exactly the two row multipliers of (2). All the private-anchor gates and individual masks separate for these fixed labels. For two independent real starts, averaging just the first over the stated \(J\) gives a power saving for its factor while the partner is bounded by its genuine one-anchor positive count \(O(H(1+\log L)/(pL))\) at *each* real second start. Averaging both factors pays both savings when their interval lengths satisfy (2). Summing anchors uses \(\sum_q1/q\ll1/L\). For a single multiplicative phase at \(q\), (1) instead gives the first-start saving at the original range. Arbitrary additional coupled pair masks are outside this factorization. [Rank-one private-phase diagnostic](https://github.com/Samsen879/a303656/blob/c2b18a07c8759e38d299e6e9f64acef357c98506/analysis/gap24-native-signed-bilinear-phase-tests/PROOF.md#3-a-limitation-of-the-norm-argument)

The proof gives a native power saving in the indicated real-start averages and for the independent-start character term. The pointwise problem at width \(H\), the same-start character covariance and the full positive overlap target remain open.

## Native controls and offline replay

The replay checks the rational own branch including its absent pole, the affine private coordinate, and genuine private anchored rows with both Legendre signs on the same split orientation in both original phases. It verifies cross-determinant character factorization with a true partner anchor, all original optional weights and the two real endpoint atoms. Its exact integration test checks the shifted-interval identity for both signed rows on real cuts. These finite identities accompany the analytic bounds.

Local source pins.

- Bilinear private phases. 397a7dfde08f2c3ebfe6a8461e369eb4f87db9825f95e90b7f326fc31943fb78
- Native variance and anchor completion. bd12853cbf2acac63fa43682afea123f5f4575c07c0fbb5f91a7dddd1c23d58a
- Private-anchor phases. 9d4d713ed7f6c5ff7fd349486b1345096dbbe5b7c12377cfe7792179efa22faa

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B replay.py | cmp ROOT_REPLAY.txt -
