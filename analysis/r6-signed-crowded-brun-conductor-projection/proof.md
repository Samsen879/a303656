# A303656 independent audit, Wave 285

**Verified the centered residual-conductor transfer and the crowded-bin saving at every retained frequency.** For the original signs, either phase, every real critical start, and a common selection of first rows with squared norm comparable to \(X\), the family \(\mathcal F_J\) costs
\[
 O\!\left(\frac{H}{\log v}\sum_{j\ge J}\frac{C_0^j}{j!}\right)
   +O_\varepsilon(X^{-1/3+\varepsilon}).
\]
With the stated \(J\), this saves \((\log v)^{-1/10+o(1)}\) relative to \(H/\log v\); the included active conductors are \(>\sqrt v\) and have reciprocal mass \(\gg(\log v)^{1/20}\). I also verified the thinner-family bound and the aperture and paired-frequency estimates, retaining the lattice boundary term for very narrow apertures. These pay specified parts of the signed remainder. The complementary remainder and critical every-window Boolean lower bound remain open. [Frozen Brun construction](https://github.com/Samsen879/a303656/tree/e2909766b4ebc89e1dfbc4ea46c0225ff45d23eb) · [Frozen endpoint smoothing](https://github.com/Samsen879/a303656/tree/a1b996637cd56b0de19fe82d7cece9bebefa1d55)

## 1. Exact all-frequency transfer

Fix the original determinant-six first row \((gs,gt)\) and write the second row as \((c+s k,b+t k)\), \(k\in\mathbb Z\), \(sb-tc=n=6/g\). Put \(A=s^2+t^2\), \(M=g^2A\), and \(m(k)=M+(c+s k)^2+(b+t k)^2-12\). The phase has period 108 in \(k\), and the split gate \(I_p(k)=1_{p\mid m(k)(m(k)+24)}\) has period \(p\). For each squarefree \(d\) in the original Brun expansion, CRT separates its gate into the phase factor and the \(I_p\)'s. The conductor \(d/(d,h)\) at Fourier index \(h\) records exactly the split coordinates on which the character is nontrivial. Thus projecting onto the frequencies of residual conductor \(f\mid d\) gives the **pointwise** product of the unchanged phase, \(\prod_{p\mid d/f}\eta_p\), and \(\prod_{p\mid f}(I_p-\eta_p)\), where \(\eta_p=\nu_p/p\). This includes rows sharing primes with the shift pivot.

For comparison, if \(e=d/f\) and \(g_1\mid f\), averaging the gate over \(eg_1\) translates of spacing \(108d/(eg_1)\) retains exactly \(eg_1\mid h\). It produces \(\eta_{eg_1}\) and the phase with the remaining \(f/g_1\) gate. Möbius summation in \(g_1\) imposes \((h/e,f)=1\) and removes the zero frequency for \(f>1\). This is the equivalent physical gate form of the same projection. Summing the original \(a_d=\rho_v(d)y(d)\) over \(e\), and using multilinearity, gives the full coefficient of the selected \(f\) before the paired endpoint weighting:
\[
 (\partial_f\mathscr L)(t)\prod_{p\mid f}(z_p-t_p),\qquad
 z_p=y_p I_p,\quad t_p=y_p\eta_p .
\]
This is an exact coefficient of the original signed polynomial. The cutoff and the row coordinate are common to all divisor terms. Each of the two smoothed endpoint weights can therefore be paired with the same projection, with the upper endpoint positive and lower negative.

For the kernel estimate, at \(p\nmid A\) use
\[
 A((c+s k)^2+(b+t k)^2)=(sc+tb+Ak)^2+n^2.
\]
The two local targets have right sides \(-(M-6)^2\) and \(-(M+6)^2\) after multiplication by \(g^2\) and rearrangement. Since \(p\ge5\) is split, the counts are two plus two, except one double root when \(p\mid M^2-36\). At \(p\mid A\), the linear coefficient is nonzero. Orthogonality to the nonzero isotropic first row would make the second row dependent, contrary to \(n\ne0\bmod p\). Thus there are exactly two roots in that case. The exact formula is
\[
 \nu_p=2\quad(p\mid A),\qquad
 \nu_p=4-1_{p\mid M^2-36}\quad(p\nmid A).
\]
The exceptional integer \(A(M^2-36)\ne0\) at the stated heights, with absolute size \(O(X^3)\). The finite replay verifies 5,376 residue controls and the two literal rows at phases 73 and 181, including their signs and the shared \(65\) gate.

## 2. A uniform physical estimate for peeled gates

For a squarefree split \(\ell\), the two alternatives at each forced prime are disjoint since \(p\nmid24\). Fix an allocation \(\ell=\ell_1\ell_2\) and take \(0\le a<\ell\) with \(\ell_1\mid a,\ \ell_2\mid a+24\). In the CRT variable \(m=a+\ell u\) the peeled forms are
\[
 Q_1=\ell_2u+a/\ell_1,\qquad Q_2=\ell_1u+(a+24)/\ell_2.
\]
Their resultant is exactly \(\ell_2(a+24)/\ell_2-\ell_1a/\ell_1=24\). Each is primitive: a prime of a nonunit slope leaves a unit constant, since it divides the other physical norm and not 24. Thus the quadratic has fixed discriminant \(576\). At a forced prime one form has no root at any depth and the other has one; at 2 and 3 the roots coincide mod \(p\); at every other prime the two roots are distinct. There is no fixed prime divisor. In particular the forced gates are treated with the peeled forms and Corollary 3, without using a coprime-progression hypothesis for the original gate.

In Corollary 3, \(g=2\); one may choose \(\delta=1/2,\epsilon_0=1/128\), so the allowed interval lengths start at \(x^{1/8}\). The product height is \(O(\ell^2)\). For the thinner-family estimate \(\ell\le v^{29}<X^{1/3}\), and the crowded proof has the stronger \(\ell\le v^2\); in both cases \(x\asymp X/\ell\) and \(y\ge B/\ell\gg X^{1/3}/\log\log X\). Long intervals can be divided a bounded number of times to fit \(y\le x\). The coefficient-height condition is uniform. The discriminant parameter on which the theorem's implicit constant can depend is fixed by 576. The post-peeling multiplicative weights have at most one tilt at each prime, with factor bounded by 3, hence prime-power values at most \(3(e+1)\le6^e\). The class \(M(6,B_0,\epsilon_0\delta/3)\) holds with a common \(B_0\) by \(3^{\omega(n)}\tau(n)\ll_\kappa n^\kappa\), uniformly in the chosen bins and primes. [Nair–Tenenbaum, Theorem 1 and Corollary 3](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf#page=7)

Each forced prime costs \(C/p\) after combining all effects. The CRT length supplies \(1/p\); Gaussian peeling \(r_2(pn)\le2r_2(n)\) at a split prime, the now constant tilt, the at-most-two allocations, and the root-factor ratio \((1-1/p)/(1-2/p)\) cost only absolute factors. In the reciprocal products the rootless form contributes no local harmonic term at that prime. Enlarging to the baseline product with a tilt there, if needed, is an upper bound. The 23 exact CRT controls check both root disappearance and the fixed discriminant.

In the crowded estimate, untouched primes use physical weight \(1-z_p\), giving first-power factor \(2(1-y_p)<1\) at split primes \(p\le v\); the unweighted factor is two above \(v\) and zero at inert primes. Higher powers cost a bounded product. The sieve factor is \(O((\log x)^{-2})\) times the bounded-by-\(C\)-per-prime forced loss. The two reciprocal products together give \(O((\log x)^2/\log v)\) before tilt losses. A tilt on an entire bin changes its logarithm by \(O(\sum_{p\ {\rm in\ bin}}1/p)=O(1)\). These are bounds for nonnegative multiplicative majorants of original signed coefficients, taken only **after** the projection. [Mertens in the split progression](https://doi.org/10.1016/0022-314X(74)90032-8)

## 3. Crowded bins with divergent reciprocal mass

In each product defining \(\mathscr L\), let \(R_j\) be the centered degrees \(\ge j\) in bin \(j\). The union over \(j\ge J\) is exactly the original product minus the product with each such bin replaced by its factor minus \(R_j\). The top positive-degree condition projects the top bin to its value at actual \(z\) minus its centered constant; it commutes with that union because \(J\ge1\). For \(h_p=|z_p-t_p|\), the bound
\(\sum_{s\ge j}e_s(h)\le e_j(h)\prod_p(1+h_p)\) follows by expanding and allowing overcount of disjoint choices. All mixed derivatives of either original bin factor at \(t\) are bounded by a common \(\exp(\sum t_p)\). Since \(h_p\le I_p+C/p\) and \(\sum t_p=O(1)\) on each bin, a projected bin is bounded by
\[
 C\prod_{p\text{ in bin}}(1+I_p)
   \sum_{D_j\subset \text{bin},\ |D_j|=j}\prod_{p\in D_j}(I_p+C/p).
\]
The top bin costs a single analogous tilt. In an unprojected bin \(U_j(z)\) is bounded by the Euler product plus \(V_j(z)\); \(V_j(z)\le2^{-m_j}\prod_p(1+2z_p)\) by retaining its elementary symmetric term. These tilts remain multiplicative weights and create **no additional forced moduli**.

For a projected subset, expand each \(I_p+C/p\) into the physical gate or its mean choice. The forced integer has \(\ell\le v^{\sum_{j\ge1}j2^{-j}}=v^2\). By the previous section both choices cost \(C/p\), including peeling and allocation in the physical choice. Summing \(j\)-element subsets costs at most \(C_0^j/j!\), since each reciprocal bin mass is uniformly bounded and the bin tilt costs a constant. Unprojected truncation bins cost \(O(2^{-m_j})\) with their own tilts. If \(S\) denotes projected bins and \(T'\) the unprojected truncation terms, the possible distinguished single \(V_i\) is at the top, in \(S\), or in \(T'\). Including the all-\(U\) product gives multiplicity at most \(2+|S|+|T'|\). Both sequences of positive bin costs are summable, so the product expansion over nonempty \(S\) pays \(O(\sum_{j\ge J}C_0^j/j!)\) with a uniform constant.

The paired weight is bounded by the literal half-open interval indicator plus the two tails \(O((1+|m-Y|/B)^{-4})\). Exact closed-disk atoms are included in those tails, and outside the endpoint-comparable heights the total error is \(O_\varepsilon(X^{-1/3+\varepsilon})\): the full centered absolute expansion is at most \(\prod_p(1+z_p+2t_p)\ll_\varepsilon X^\varepsilon m^\varepsilon\), and the fourth-power decay gives \(X^{1+\varepsilon}(B/X)^4\). At comparable heights, dyadic shells can be covered by short intervals of length at least \(B\), with summable charges. The actual selected matrices are bounded by the full representation product once the sign and endpoints have been preserved through recombination. This proves the claimed signed upper bound in absolute value. [Frozen kernel, zero mode and atoms](sources/2353.md)

For reciprocal divergence, choose one top-bin prime, \(J\) distinct primes in bin \(J\), and independently zero or one in each other bin up to \(\lfloor L/(2\log2)\rfloor\), where \(L=\log\log v\). The lower log cutoffs in these bins are \(\gg e^{L/2}\), so the split Mertens formula uniformly gives reciprocal mass at least \(1/4\) for all large \(v\). Removing the previously chosen primes in the \(J\)-th bin leaves at least \(1/8\) at each draw. Every product is in the actual pure-\(U\) support, with coefficient \((-1)^{\omega(f)}\); none is in a distinguished-\(V\) term. The reciprocal mass is therefore at least a constant times
\[
  (1/8)^J(J!)^{-1}(5/4)^{L/(2\log2)-O(1)} .
\]
At \(J=\lfloor L/(10\log L)\rfloor\) its exponential rate in \(L\) exceeds \(1/20\), since \(5^{10}>2^{23}\). The summable factorial tail is at most \((\log v)^{-1/10+o(1)}\) by Stirling, and the first-bin prime always gives \(f>\sqrt v\).

