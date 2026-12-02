# Q4 d=65. Average cubic exceptional twists in the literal hard stripe

Use the original selected divisors \(Q=mn,\ Q'=m'n'\), \(m,m'\asymp X^{3/8}\), \(n,n'\asymp T\), and \((m,n)=(m',n')=1\) of [#2667](https://github.com/Samsen879/a303656/pull/2667). Replace only the left complementary modulus by \(n=W n_0\), \(W=\ell^k\), \(k\ge2\), for an odd prime \(\ell\ge5\) with \((W,n_0)=1\). Require \(n_0,n'\) squarefree. The result is new on the split primes \(\ell\equiv1\bmod3\), including growing exponents, and it is uniform in \(\ell\). Use the unchanged private unit coefficients, full shared period, original two windows with \(53/77\), both phase classes and both shifted unequal shared layers. The hard selector is the exact \(r\in I,\ v-r\in J\), \(v=r+j\). Let \(P\asymp X^{47/80}\), \(T\asymp X^{4/5}\), and \(B=|J|\) with \(P\ll B\le L_*\asymp X^{57/80}\).

For one actual window the signed contribution satisfies
\[
 |\mathcal C_i(J)|\ll_{s,\epsilon} X^\epsilon
     \mathcal V_i\sum_{z\ {\rm hard}}|G(z)|
     \left(TB\left[T+m'\sqrt n\,
                 \frac{W^{1/4}}{\sqrt{B/m}}\right]\right)^{1/2}.
 \tag{1}
\]
For the full stripe this gives the original saving \(X^{-3/160+\epsilon}\) whenever \(W\ll X^{31/40}\). In particular it holds uniformly for the native private atom: the two legs within each private modulus are coprime and of order \(P\), so the whole prime power lies on one leg and \(W\ll P\). Even the abstract split with \(W\ll T\) gives a full-width saving \(X^{-1/64+\epsilon}\). If the atom is on the right, interchange the two sides. The physical signed weights stay at the same \(z\), over the original hard \(q\) prefix in \(X/32<q\le X/16\), with both real endpoints \(Z,Z+CX^{2/3}\). The argument keeps the two distinct lattice times \(z-r-j,z-r\).

## Exact critical multiplicities

Write \(e_q(x)=e^{2\pi i x/q}\). The full local sum is
\[
 S_k(c,d,b)=
 \sum_{\substack{x\bmod\ell^k\\\ell\nmid x(x+d)}}
   e_{\ell^k}\big(c((x+d)^{-1}-x^{-1})+bx\big)
\]
with \(c\) a unit. Suppose first \(\ell\nmid d\) and \(\ell\equiv1\bmod3\). For each nontrivial cube root \(\zeta\in\mathbb Z_\ell\), set
\[
 x_\zeta=d/(\zeta-1),\qquad b_\zeta=c(\zeta-1)^3/d^2.
\]
These are units. The exceptional discs are exactly \(x\equiv x_\zeta\bmod\ell\), since for \(f(x)=c((x+d)^{-1}-x^{-1})+bx\), the condition \(f''(x)=0\bmod\ell\) is \((x+d)^3=x^3\bmod\ell\). On such a disc put \(y=x-x_\zeta\). Its derivative has the exact local form
\[
 f'(x_\zeta+y)=b-b_\zeta+y^2 V_\zeta(y),\qquad
 V_\zeta(0)=f'''(x_\zeta)/2\in\mathbb Z_\ell^\times .
\]
Indeed the denominator factors are units there, and \(f'''(x_\zeta)=6c(x_\zeta^{-4}-(x_\zeta+d)^{-4})\) is a unit. The reciprocal expansions have integral coefficients on \(y\in\ell\mathbb Z_\ell\). The map \(y\mapsto y\sqrt{V_\zeta(y)/V_\zeta(0)}\), with square root \(1\bmod\ell\), is an isometry on that disc. For any two input residues the difference of the square roots has at least the valuation of the difference of the inputs, since their sum is a unit. Multiplying by \(y\) then preserves distances there. On every finite disc reduction this gives a bijection.

Let \(R_\nu\) be the number of roots of \(f'\bmod\ell^\nu\) on such a disc, and write \(u=v_\ell(b-b_\zeta)\), including \(+\infty\). The exact count is
\[
 R_\nu=
 \begin{cases}
 \ell^{\lfloor \nu/2\rfloor},&u\ge\nu,\\
 2\ell^a,& u=2a<\nu,\ a\ge1,\
   -(b-b_\zeta)/(\ell^{2a}V_\zeta(0))\ \text{is a square unit mod }\ell,\\
 0,&\text{otherwise}.
 \end{cases}
 \tag{2}
\]
This is the count of the literal square equation in the new coordinate, including the requirement that the coordinate lie in \(\ell\mathbb Z_\ell\). In particular
\[
 R_\nu\ll \sum_{s_0=1}^\nu \ell^{s_0/2}\,
                  1_{b\equiv b_\zeta\bmod\ell^{s_0}},
 \tag{3}
\]
with an absolute constant. Outside these two discs all critical residues are simple, with at most four roots modulo the prime.

For \(k=2j\), summing the last \(j\) digits first shows that the exceptional disc costs at most \(\ell^j R_j\). For \(k=2j+1\), \(j\ge1\), first sum the last \(j\) digits and write each survivor modulo \(\ell^{j+1}\) as \(u_0+\ell^j t\), \(t\bmod\ell\). On an exceptional disc \(f''(u_0)\equiv0\bmod\ell\), so the last \(t\)-sum forces \(f'(u_0)\equiv0\bmod\ell^{j+1}\), because its quadratic term is zero modulo \(\ell^{2j+1}\). All \(\ell\) lifts of this \(u_0\bmod\ell^j\) then solve the derivative equation at precision \(j+1\). Thus this disc costs at most \(\ell^j R_{j+1}\). **The normalized odd cost is \(\ell^{-1/2} R_{j+1}\)**, using the deeper precision instead of a factor \(\ell^{1/2} R_j\). This distinction is needed for a prime-uniform estimate. The simple discs in either parity cost \(O(\sqrt W)\), using the quadratic Gauss sum in odd exponent.

For \(\ell\mid d\) use the exact valuation reduction of [SQUAREFUL-STRIPE.md](../q4-squareful-stripe-increment/SQUAREFUL-STRIPE.md). Its unit-domain derivative is simple after the exact lift sum, including the finite-field Weil bound for reduced exponent one and the original Ramanujan sum at full-zero displacement. It costs \(O(\sqrt{W(d,W)})\). At \(\ell\equiv2\bmod3\) there is no exceptional disc when \(d\) is a unit.

For a short run \(b=b_0+\lambda j_0\), \(1\le j_0\le L\), with \(\lambda\) a unit, the same depth decomposition also gives \(\sum_{j_0}|S_k(c,d,b)|\ll \sqrt W(L+W^{1/4})\) when \(d\) is a unit. Count the exceptional condition at each depth by \(L/\ell^{s_0}+1\), using the odd prefactor above. This average by itself does not account for the hard selector's unequal real Fourier weights. The following displacement mean handles those weights.

## Uniform mean at each complete mode

Let \(g_h(x)=1_{(x(x+d),n)=1}e_n(c((x+d)^{-1}-x^{-1}))\), \(d=\pm hm,\ (c,n)=1\), and let \(\widehat g_h(a)\) be its unnormalized complete Fourier sum with the linear term \(-a x\). The sign of \(d\) makes no difference to the following arithmetic congruences. For a fixed \(a\bmod n\) its local twist \(b=-a\overline{n_0}\bmod W\) and its local unit \(c_W=c\overline{n_0}\bmod W\) are fixed independently of \(h\). The exceptional progression in (3) becomes
\[
 b h^2\equiv c_W(\zeta-1)^3m^{-2}\pmod{\ell^{s_0}}.
 \tag{4}
\]
For each depth and each \(\zeta\) this has exactly zero or two residue classes for \(h\), by Hensel on units. If \(b\) is a nonunit there are zero. CRT with the squarefree complement \(n_0\) bounds the rest by \(O_\epsilon(X^\epsilon\sqrt{n_0(h,n_0)})\).

For \(H\ge1\), use \(\sqrt{(h,n_0)}\le\sum_{D\mid(h,n_0)}\sqrt D\) with \(D\le H\) because \(h\ne0\). In the two classes (4), each \(D\) contributes at most \(O(H/(D\ell^{s_0})+1)\) multiples, since \((D,\ell)=1\). Thus the weighted count in \(|h|\le H\), \(h\ne0\), is
\[
 O_\epsilon\left(X^\epsilon(H/\ell^{s_0}+\sqrt H)\right).
\]
Combine this with (3) and the actual stationary-phase prefactor in each parity. In even exponent the largest boundary term is \(\ell^{j/2}\sqrt H\); in odd exponent it is \(\ell^{-1/2}\ell^{(j+1)/2}\sqrt H\), the same size. The density terms sum geometrically since they involve \(\ell^{-s_0/2}\). The generic term is the usual centered nonzero gcd mean for the original full \(n\). This proves, uniformly at **every** complete index \(a\),
\[
 \sum_{0<|h|\le H}|\widehat g_h(a)|
 \ll_\epsilon X^\epsilon\sqrt n\big(H+W^{1/4}\sqrt H\big).
 \tag{5}
\]
This is an average in actual displacements at a fixed twist, with constants independent of \(\ell,k,H\). The centered displacement and the common unit coefficient \(c\) are required. It is not a bound on an individual exceptional frequency.

A useful hard-window consequence of (5) is
\[
 \sum_{0<|h|\le H}
     \sup_{I_h:\, |I_h|\ll T}
     \left|\sum_{x\in I_h}g_h(x)e(\theta x)\right|
 \ll_\epsilon X^\epsilon\sqrt n(H+W^{1/4}\sqrt H)
 \qquad(\theta\in\mathbb R).
 \tag{6}
\]
Here each \(I_h\) is any consecutive integer interval, with literal endpoints. To see this, exact completion has kernel bounded by \(E_T(\theta+a/n)=\min(C T,\|\theta+a/n\|^{-1})\), independently of its endpoints or of \(h\). Take the common envelope before summing over \(h\) and use \(n^{-1}\sum_{a\bmod n} E_T(\theta+a/n)\ll \log(2n)\), since \(n\asymp T\). This argument allows arbitrary interval dependence on a second displacement. It does not assume any average distribution in the real selector variable.

## Apply the mean to the original slanted shift set

Use the exact mask from #2667 with no recentering in the physical variable. Its autocorrelation has the literal cuts \(I\cap(I-k_1m')\) and \(J\cap(J-(hm-k_1m'))\). Write its nonzero double-displacement term by circle orthogonality in \(v-r\), retaining the original selector and the two signed factors. The right completed interval for \(k_1\ne0\) is \(O_\epsilon(X^\epsilon\sqrt{n'}\sqrt{(k_1,n')})\), uniformly in the real selector twist. For each \(h\), the right gcd sum over supported \(k_1\ne0\) is \(O_\epsilon(X^\epsilon B/m')\), as in #2667: count in the interval \(|hm-k_1m'|\ll B\) with \(|k_1|\ll T/m'\), using \(B\gg\sqrt{Tm'}\). On the left the original change \(x=\beta_1+z-v\) gives displacement \(-hm\) and the same unit coefficient each time. Its linear selector phase changes sign but has no \(h\)-dependent frequency offset. Use (6) on the left at each real selector twist with \(H\asymp T/m\). The shifted selector Dirichlet factor, even though its endpoints depend on \((h,k_1)\), has the common envelope \(E_B(\theta)\) of integral \(O(\log(2B))\). Thus the averaged double-displacement term costs
\[
 O_\epsilon\!\left(X^\epsilon\sqrt{nn'}
                  (1+W^{1/4}/\sqrt{T/m})\right).
\]
The difference multiplicity is at most the cardinality \(N_{\cal H}\asymp TB/(mm')\) of the original shift set. These estimates bound its exact Cauchy expansion; there is no substitution for the signed original sum.

The \(h=0,k_1\ne0\) axis has only the original left unit gate and is unchanged. On \(k_1=0,h\ne0\) the hard \(v-r\) selector for each \(r\) is itself a literal integer interval and there is no real left twist after the constant difference of the original linear phases. Use (6) with \(H\asymp B/m\), then sum over \(O(T)\) exact \(r\)'s. This axis costs \(O_\epsilon(X^\epsilon m'\sqrt n(1+W^{1/4}/\sqrt{B/m}))\) after division by \(N_{\cal H}\). The zero displacement is still \(O(mm')\) in the averaged bracket. Since \(W\le n\asymp T\) and \(W^{1/4}/\sqrt{T/m}\ll X^{-1/80}\), the whole bracket is \(O_\epsilon(X^\epsilon[T+m'\sqrt n W^{1/4}/\sqrt{B/m}])\). Apply the original Cauchy factor \(TB\), then sum the true near pairs and full shared classes and the exact \(z\)-weights. This gives (1).

At full width \(B\asymp X^{57/80}\) the exceptional-axis exponent in the bracket is \(31/40+\tfrac14\log_X W-27/160\). It is at most \(4/5\) when \(W\ll X^{31/40}\). At \(W\ll T\) it is at most \(129/160\); the full relative saving is then \(1/64\). Both terms in (1) increase with the stripe length, so the full-width saving also bounds every literal subinterval in the stated range. The estimate has no hypothesis of avoiding any selector twists. For \(W\ge X^{7/16+\delta}\), the disjointness under refactorization from the published unequal-period criterion follows exactly as in the preceding squareful increment. Availability of that particular large-power subfamily is conditional.

## A growing native atom with the same divisors

There is a native sieve compatibility range under the stated gates, with no additional prime-pattern conjecture, when a fixed split prime \(\ell\ge5\) passes the original unit gates and the fixed cross-difference exclusions of SQUAREFUL-STRIPE.md. For \(W=\ell^k\asymp X^\rho\) with fixed \(0<\rho<13/160\), impose the exact valuation on the original left minus quotient by the single congruence \(2y+C\equiv p W\bmod\ell W\). The prime \(p\ne\ell\) here is the original shared prime. Retain the two original plus cofactors \(a,b\asymp X^{17/80}\) of #2667, excluding \(\ell\) in their choice. For each forced pair the resulting CRT modulus is a fixed constant times \(a b W\). The original sieve main count now has a factor \(W^{-1}\); all uniform small-prime density factors are unchanged, since at \(\ell\) only the already prescribed admissible class is used. The aggregate main count is \(\gg_\ell P/(W(\log X)^3(\log\log X)^{C_0})\), with the same bounded multiplicity. Write \(U=X^{17/80}\). For unforced primes of size between the small sieve cutoff and \(Z_0=X^\gamma\), the aggregate square error is \(O((P/\log X)/(W Y(\log X)^2)+U^2 Z_0/(\log X)^2)\), where \(Y=(\log X)^{1/2}\). The latter is smaller than the main count if \(\gamma<13/80-\rho\). For primes beyond \(Z_0\) the global error \(O(P/(Z_0\log X)+\sqrt P)\) is smaller if \(\gamma>\rho\). These conditions are compatible exactly in this stated range of the sieve. The exact \(a,b\) first-power exclusions have the prior negligible square count with the new CRT stride. This supplies a genuinely growing admissible atom, including exponents \(\rho\) above the earlier arbitrary-power budget \(3/40\). No assertion is made about all possible primes or about larger-power existence.

## Portable exact controls

Run `python3 -IB check_averaged_cubic.py --local-only` for the exact root tables, odd and even stationary phase, critical residue congruences, and finite simultaneous-shift selector tests. Drop the flag for the full replay with the original q4-squareful-stripe-increment, q4-simultaneous-stripe-increment and q4-high-mask-increment directories as siblings. It keeps the original real endpoints and both physical phase classes, forces one split-prime cube on the true minus quotient, and reuses the original hard stripe checks. The replay tests exact identities and the local cubic mechanism. The asymptotic bounds and growing-power availability are the analytic statements above.
