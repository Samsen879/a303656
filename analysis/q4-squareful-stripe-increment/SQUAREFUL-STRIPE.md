# Q4 d=65. One squareful complementary prime power with the original shifts

Extend the simultaneous-period-shift theorem in [#2667](https://github.com/Samsen879/a303656/pull/2667) at the frozen base [21ca85cc4eb2058ea165ceedabeb60425532a54d](https://github.com/Samsen879/a303656/commit/21ca85cc4eb2058ea165ceedabeb60425532a54d). Keep the original selected \(m,m'\asymp X^{3/8}\), \(Q=mn,\ Q'=m'n'\), \(n,n'\asymp T\), \((m,n)=(m',n')=1\). Change only the left complement to
\[
 n=Wn_0,\qquad W=\ell^k,\quad k\ge2,\quad (W,n_0)=1,
\]
with \(n_0,n'\) squarefree and prime \(\ell\ge5\). The right version follows by exchanging sides. \(\ell\) is a private prime, coprime to the unchanged shared period \(s\) and original native denominators as required by their unit gates. Throughout, \(P\asymp X^{47/80}, T\asymp X^{4/5}, B=|J|\), and the full original stripe has \(B=L_*\asymp X^{57/80}\).

For \(\ell\equiv2\bmod3\), or for \(k=2\) at any \(\ell\ge5\), the original conclusion holds with its original periods:
\[
 |\mathcal C_i(J)|\ll_{s,\epsilon}
 X^\epsilon T\sqrt B\ \mathcal V_i\sum_{z\ {\rm hard}} |G(z)|,\qquad
 P\ll B\le L_* .
 \tag{1}
\]
The implied constant in this version is uniform in the private prime power. Thus the full stripe saves \(X^{-3/160+\epsilon}\) relative to the original near-pair budget. For a cube \(W=\ell^3\) at \(\ell\equiv1\bmod3\), a sufficient factor on the right of (1) is \(W^{1/12}\). For an arbitrary single \(W\) the trivial local bound gives \(W^{1/4}\) there. In particular a fixed \(W\) of either congruence type preserves the power saving with the indicated \(W\)-dependent constant. The cube estimate also saves a power for \(W\le X^\rho\) with fixed \(\rho<9/40\). The arbitrary-power trivial estimate saves for \(\rho<3/40\).

This extension is disjoint for the **specified original split** because \(n\) is genuinely squareful. A fixed \(W\) could be moved to the periodic side under an existential refactorization of #2667. That operation changes the prescribed shifts. If \(W\ge X^{7/16+\delta}\) for fixed \(\delta>0\) in the uniform \(\ell\equiv2\) branch, all coprime refactorizations with squarefree complements put \(W\) in their periodic factor. Such a period has exponent at least \(7/16+\delta\), so its exponent plus the minimal \(2/5\) on the other side exceeds the \(67/80\) threshold of the published unequal-period criterion. This gives a disjoint sufficient condition even after refactorization. The large-\(W\) assertion is conditional on the stated splits. The native existence statement below concerns fixed \(W\).

## Reusable full-modulus Fourier bound

Put \(e_a(x)=\exp(2\pi i x/a)\). For any unit \(c\bmod\ell^k\), integer displacement \(d\), and integer Fourier twist \(b\), define
\[
 S_k(c,d,b)=
 \sum_{\substack{x\bmod\ell^k\\ \ell\nmid x(x+d)}}
    e_{\ell^k}\!\big(c((x+d)^{-1}-x^{-1})+b x\big),
 \quad g=\min(v_\ell(d),k).
\]
Use \(g=k\) for \(d=0\bmod\ell^k\). With an absolute constant one has
\[
 |S_k(c,d,b)|\ll K\,\ell^{(k+g)/2},\qquad
 K=
 \begin{cases}
 1 & \ell\equiv2\bmod3\ \text{or }k=2,\\
 \ell^{1/2} & \ell\equiv1\bmod3,\ k=3,\\
 W^{1/2} & \text{arbitrary single }W .
 \end{cases}
 \tag{2}
\]
The first two estimates are uniform over all additive twists and both original unit gates; the third is trivial. More precisely, at \(g=0,\ell\equiv1\bmod3\), the square-root conclusion still holds whenever \(b\bmod\ell\) avoids the at most two critical values specified below. This exclusion on an individual complete coefficient is not a condition one can impose on the full selector Fourier integral.

For \(g=k\) the reciprocal difference is identically zero and the sum is the Ramanujan sum of the unit gate. If \(b\equiv0\bmod\ell^k\), it is \(\ell^k-\ell^{k-1}\). At valuation exactly \(k-1\) it is \(-\ell^{k-1}\), and it is zero otherwise. For \(0<g<k\), first group the original residues modulo \(\ell^{k-g}\). The exact sum is zero unless \(\ell^g\mid b\). If divisible, it is \(\ell^g\) times the complete sum modulo \(\ell^{k-g}\) with phase
\[
 -\frac{c(d/\ell^g)}{x(x+d)}+(b/\ell^g)x
\]
on the same unit gate. This is an identity on the full original modulus obtained by summing the lift character. Modulo \(\ell\) the reduced reciprocal part is a nonzero multiple of \(x^{-2}\), and its second derivative is a nonzero multiple of \(6x^{-4}\). In particular all stationary points are simple. When the reduced exponent is one, apply the usual rational additive [Weil bound](https://doi.org/10.1073/pnas.34.5.204) on the finite field. The pole order is two and is prime to \(\ell\).

When \(g=0\), the derivative of the phase \(f(x)\) has numerator of degree at most four on the unit domain, and the numerator is nonzero modulo \(\ell\). Its second derivative vanishes only when \(x+d=\zeta x\bmod\ell\) with a nontrivial cube root \(\zeta\). Indeed
\[
 f'(x)=c(x^{-2}-(x+d)^{-2})+b,\qquad
 f''(x)=2c((x+d)^{-3}-x^{-3}).
\]
There is no such root if \(\ell\equiv2\bmod3\). Otherwise the only exceptional \(b\bmod\ell\) are \(-c(x^{-2}-(x+d)^{-2})\) at \(x=d/(\zeta-1)\). For exponent two, every critical residue costs at most \(\ell\) whether simple or not. For exponent three, a critical residue costs at most \(\ell^2\), giving the cube line in (2). The first line covers all higher powers when the critical residues are simple.

For the latter fact, if the remaining exponent is \(2j\), split \(x=u+\ell^j v\); summing \(v\) imposes \(f'(u)=0\bmod\ell^j\) and gives \(\ell^j\) for each simple Hensel lift. If the exponent is \(2j+1\ge3\), split \(x=u+\ell^{j+1}v\). The inner sum imposes \(f'(u)=0\bmod\ell^j\). Over each lifted root modulo \(\ell^j\), the remaining last digit of \(u\) gives a quadratic Gauss sum with unit quadratic coefficient \(f''(u)/2\). Its magnitude is \(\sqrt\ell\), by squaring and orthogonality. The unit domains are stable throughout because the lifts do not change the residue modulo \(\ell\). There are at most four roots, and in the reduced branch at most three. Restoring the prefactor \(\ell^g\) proves (2).

Consequently for any literal consecutive integer interval \(I\) and any real \(\theta\), the complement \(n=W n_0\) satisfies
\[
 \left|\sum_{\substack{x\in I\\(x(x+d),n)=1}}
   e_n\!\big(c((x+d)^{-1}-x^{-1})\big)e(\theta x)\right|
 \ll_\epsilon n^\epsilon K\sqrt{n(d,n)}(1+|I|/n).
 \tag{3}
\]
Here \((c,n)=1\). Coprime CRT combines (2) with the ordinary rational additive bounds on the squarefree part. Completion of the exact hard window has logarithmic Fourier \(\ell^1\) for every real twist, including a real non-lattice center. For \(|I|>n\), partition only into consecutive blocks of length at most \(n\). These operations preserve both real ends defining the integer interval. Equation (3) is the Fourier input for the selector; neither \(I\) nor \(\theta\) has been restricted to avoid resonances.

## Insert the estimate without changing the stripe

Use #2667's exact simultaneous shifts \((hm,km')\) in \((v,r)=(r+j,r)\). The same literal intersections are \(I_r\cap(I_r-km')\) in \(r\) and \(J\cap(J-(hm-km'))\) in \(v-r\). The two arithmetic times remain \(z-r-j,z-r\) at the same physical \(z\); the original signed weight \(G(z)\), both real physical endpoints \(Z,Z+H\) and the phases of the full shared period stay unchanged. This includes both \(53/77\) neighborhoods and both unequal shared layers.

For \(h\ne0\) use (3) with the true displacement \(d=\pm hm\), so \((d,n)=(h,n)\). This inserts \(K\) only into the nonzero left displacement correlation, both in the double-displacement term and on the \(k=0\) axis. The other axis and zero term are unchanged. The original divisor counting remains valid for a non-squarefree \(n\): the majorant \(\sqrt{(h,n)}\le\sum_{d\mid(h,n)}\sqrt d\) uses all true divisors, and \(\sum_{d\mid n}d^{-1/2}\ll_\epsilon n^\epsilon\). For the slanted difference set, use the same nonzero restriction \(d\ll T/m\) and the interval count for multiples, exactly as in #2667. The averaged bracket in the squared bound is therefore
\[
 O_\epsilon\!\big(X^\epsilon[mm'+m\sqrt{n'}+K m'\sqrt n+K\sqrt{nn'}]\big)
 \ll_\epsilon K T X^\epsilon.
\]
After Cauchy this costs \(K^{1/2}T\sqrt B\). Sum the original near-pair and full shared-class terms and the actual hard \(z\) times with their original \(G(z)\). This proves (1) with the stated losses, without moving \(W\) into \(m\).

## Exact cubic obstruction on a split prime

At \(d=c=1,\ell=31,k=3,b=715\), the full sum is
\[
 S_3(1,1,715)=31^2 e_{31^3}(28477).
\]
The only critical residue modulo \(31\) is \(x=8\): the derivative numerator is \(2(x-8)^2(x^2-13x+8)\) and the latter discriminant \(13\bmod31\) is nonsquare. At \(x=8\), \(f'(8)=0\bmod31^2\) and \(f''(8)=0\bmod31\). The full \(31^2\) points on that disc have the indicated common phase, while the other discs vanish by the last digit sum. This is an obstruction to the uniform square-root complete bound, even with unit displacement. It transports to any actual units \(c,d\bmod31^3\) by \(x=d y\) and \(b=715 c d^{-2}\bmod31^3\). Under that change the phase is \(c d^{-1}\) times the displayed phase, with the same two unit gates. In particular a native shift \(d=\pm m\) can hit the exceptional local completion frequency, since completion ranges over all modes; this is a local coefficient obstruction.

The obstruction persists for a fixed prime \(31\) and increasing powers \(k=3u\). In \(\mathbb Z_{31}\) lift the cube root \(\zeta\equiv5\bmod31\), take \(x_*=1/(\zeta-1)\equiv8\), and choose \(b\) modulo \(31^k\) by the exact \(31\)-adic value \((x_*+1)^{-2}-x_*^{-2}\). Then \(f'(x_*)=f''(x_*)=0\) and \(f'''(x_*)/6\) is a unit. On the unique critical disc write \(f(x_*+y)=f(x_*)+y^3U(y)\), \(y\in31\mathbb Z_{31}\), with \(U(0)\) a unit. The root \(w(y)=(U(y)/U(0))^{1/3}\equiv1\bmod31\) exists by Hensel. It respects congruences modulo every power since the difference of two such cubes has a unit divided difference. The map \(y\mapsto yw(y)\) preserves distances on that disc and bijects each finite reduction. Thus it suffices to sum \(e_{31^{3u}}(U(0)y^3)\). Each shell \(1\le v_{31}(y)<u\) vanishes after reduction and the last digit sum on units. The remaining ball contributes \(31^{2u}\). Noncritical discs vanish as before, giving exactly \(31^{2u}\) in magnitude. This rules out a constant independent of \(k\) in the split-prime bound \(O(31^{k/2})\). It supplies no lower bound for the signed physical stripe.

## Native fixed-factor compatibility and exact replay

In the fixed native progression of #2667 one may put \(W=\ell^k\) on the left minus quotient \((2y+C)/p\), keeping the prescribed plus-leg cofactors \(a,b\) and resulting \(m,m'\). Here \(p\) is the distinct full shared prime. Require \(\ell\) to avoid the fixed products \(Mp C(C-2\Delta)\Delta\), the two chosen cofactors, and the actual original forbidden unit/slope products involving that left minus leg at the reference row. A sufficient condition is to avoid all original forbidden products. Impose the one congruence \(2y+C\equiv pW\bmod\ell W\). It forces exact valuation \(k\) and leaves the other three quotients prime to \(\ell\). Because this is one compatible fixed extra CRT class, #2667's sieve count goes through with a constant depending on \(\ell,k\): omit \(\ell\) from the ordinary squarefree exclusions, impose them on the other primes, and retain every original gcd condition. In the medium square cut the shift step is still a unit for every unforced prime. The original count of exceptional squares beyond that cut is unchanged. This proves compatibility for each fixed admissible factor, with no claim that a preselected prime avoids the forbidden products on every native slice.

Run `python3 -IB check_squareful_stripe.py --local-only` for the standalone exact controls. Drop the flag for the full replay with the two original q4-high-mask-increment and q4-simultaneous-stripe-increment bundles as siblings. The full replay forces an admissible \(\ell^3\) on that exact minus quotient, leaves the original m construction in place, and recomputes the original unit tests and phase identities at both physical hard ends in both native windows.
