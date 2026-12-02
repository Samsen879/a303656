# Q4 d=65. Two private atoms in the actual simultaneous displacement average

Keep [#2667](https://github.com/Samsen879/a303656/pull/2667)'s original selected periods \(m,m'\asymp X^{3/8}\), \(Q=mn,\ Q'=m'n'\), \(n,n'\asymp T\), and the coprimality of the splits. The squareful part consists of two disjoint private powers \(W_i=\ell_i^{k_i}\), \(k_i\ge2\), \(\ell_i\ge5\) prime. All other primes in the two complements have exponent one. The atoms may lie on opposite sides or on the same side. Let \(W_L,W_R\) be their products on the respective sides, with empty product 1. All original gates and full shared powers are unchanged. Use the original \(P\asymp X^{47/80}\), \(T\asymp X^{4/5}\), \(B=|J|\) and \(P\ll B\le L_*\asymp X^{57/80}\), and put
\[
 H_0=T/m,\qquad L_0=B/m .
\]
The corresponding scales on the right are comparable. \(H_0\) is an auxiliary displacement scale, separate from the physical width \(H=CX^{2/3}\).

At each fixed pair of complete Fourier indices \(a,b\), the absolute correlation weight on the nonzero double-displacement part, divided by the original shift-set cardinality, is at most
\[
 O_\epsilon\!\left(X^\epsilon\sqrt{nn'}\left[
 1+\frac{W_L^{1/4}+W_R^{1/4}}{\sqrt{H_0}}+
 \frac{(W_LW_R)^{1/4}}{L_0}\right]\right). \tag{1}
\]
This uses the actual slanted support and is uniform over every \(a,b\), including both exceptional congruences at their deepest precision. The two nonzero axes cost at most
\[
 O_\epsilon\left(X^\epsilon\left[
 m'\sqrt n(1+W_L^{1/4}/\sqrt{L_0})+
 m\sqrt{n'}(1+W_R^{1/4}/\sqrt{L_0})\right]\right)
 \tag{2}
\]
in the Cauchy bracket, and the zero displacement is unchanged. Consequently the signed physical stripe is bounded by \(\mathcal V_i\sum_{\rm hard\,z}|G(z)|\) times \(\bigl(TB\cdot[\text{sum of (1), (2) and }O(mm')]\bigr)^{1/2}\), with the usual \(X^\epsilon\).

At full width, if there is one atom on each native side, each \(W_i\ll P\) because it lies on a single original private leg. All extra factors in (1), (2) are \(O(1)\), so the relative saving is the original **\(X^{-3/160+\epsilon}\)**. The same saving holds with both atoms on one side if their product is \(O(X^{31/40})\), in particular if they lie on the same original leg. Even two atoms on different legs of one side have product \(O(T)\) and retain \(X^{-1/64+\epsilon}\) at full width. These claims concern the one specified two-atom extension of the original split, with the two real physical endpoints, both phases and unequal shared powers, and the two original \(53/77\) windows.

## Exact local multiplicity and CRT

Use the one-atom derivative calculation in [AVERAGED-CUBIC.md](../q4-squareful-average-increment/AVERAGED-CUBIC.md) on each atom separately. For unit \(d=\pm hm\), the two exceptional discs at a split prime \(\ell\equiv1\bmod3\) correspond to \(\zeta^3=1,\ \zeta\ne1\), with \(x_\zeta=d/(\zeta-1)\) and \(b_\zeta=c(\zeta-1)^3/d^2\). After the exact squared-coordinate change in the disc, the root multiplicity at depth \(s_0\) is
\(\ell^{\lfloor s_0/2\rfloor}\) for \(b-b_\zeta=0\bmod\ell^{s_0}\), \(2\ell^u\) when its valuation is \(2u<s_0\), \(u\ge1\), and the required unit is a square, and zero otherwise. When \(k_i=2j_i+\delta_i\), \(\delta_i\in\{0,1\}\), the normalized exceptional bound is the root-count majorant at depth \(j_i+\delta_i\) with prefactor \(\ell_i^{-\delta_i/2}\). The extra derivative digit at odd exponents is retained. Generic critical discs, or the exact valuation reduction for nonunit displacement, give the old \(\sqrt{(h,W_i)}\) majorant after normalization. Nonsplit atoms have no exceptional term.

Thus for a fixed Fourier index, expand the coefficient bound into generic or exceptional choices on each atom. An exceptional choice at depth \(u_i\le j_i+\delta_i\) requires
\[
 b_i h^2\equiv \kappa_i=c_i(\zeta_i-1)^3m^{-2}\pmod{\ell_i^{u_i}}
\]
on the appropriate side (with its original displacement and period on the right). Here \(b_i,c_i\) are the actual local Fourier twist and unit coefficient after CRT, in particular independent of \(h,k\). It has zero or two classes, and the coefficient cost is \(\ell_i^{(u_i-\delta_i)/2}\). If two exceptional choices lie on the same side their exact root sets combine by CRT: a pair of local two-class sets gives four classes, and an empty set stays empty. No prime-power common factor is dropped. The generic gcd majorant on that side is expanded into \(\sum_{D\mid h}\sqrt D\) over divisors of the complement with all the selected exceptional atoms removed. Hence \(D\) is coprime to the exceptional depth moduli. All CRT classes on that side can now be expressed as \(h\) in \(O(1)\) classes modulo
\[
 r=D\prod_{i\ {\rm exceptional}}\ell_i^{u_i}
 \quad\text{with cost}\quad
 w=\sqrt D\prod_{i\ {\rm exceptional}}\ell_i^{(u_i-\delta_i)/2}.
\]
The generic empty choice is included. On the right use \(r',w'\) likewise. Since \(|h|,|k|\ll H_0\) and both are nonzero, \(D\ll H_0\) on each side. In particular \(w\le\sqrt r\) and \(w\ll\sqrt{H_0}W_L^{1/4}\); the analogous assertions hold on the right. The number of choices of all depths, divisors and root types is \(O_\epsilon(X^\epsilon)\) since the complements have polynomial size and there are at most two atoms.

## The two orders of counting and the boundary

For one specified pair of CRT classes, count the actual nonzero displacement pairs with \(|h|,|k|\ll H_0\), \(|hm-km'|\ll B\). Counting \(h\) first gives \(O((H_0/r+1)(L_0/r'+1))\). Counting \(k\) first gives the mirror bound. Taking their minimum therefore gives
\[
 O\left(\frac{H_0 L_0}{rr'}+\frac{H_0}{\max(r,r')}+
            \frac{L_0}{\min(r,r')}+1\right). \tag{3}
\]
There is no independence assumption for the slanted set. The error terms come from counting actual translated interval endpoints. On multiplying by \(ww'\) the four terms are respectively bounded by
\[
 H_0L_0,\quad H_0,\quad
 O\big(L_0\sqrt{H_0}(W_L^{1/4}+W_R^{1/4})\big),\quad
 O\big(H_0(W_LW_R)^{1/4}\big).
\]
For the middle terms use \(ww'\le\sqrt{rr'}\) for the H term, and charge only the weight on the larger modulus for the L term. The last term is the isolated-pair boundary. Averaging over the shift-set cardinality \(\asymp H_0L_0\) (each difference has at most that multiplicity), and summing the coefficient branches, proves (1). The exact control includes a simultaneous exceptional pair where the product density alone is less than one, so the boundary term cannot simply be omitted.

For the axes, count a single centered nonzero displacement \(|h|\ll L_0\) (or its right counterpart). Each \(r\)-class costs \(O(L_0/r+1)\); multiplying by \(w\) gives \(O(L_0+W_L^{1/4}\sqrt{L_0})\), using \(D\ll L_0\) now. The opposite zero-displacement gate contributes at most \(O(T)\). This gives (2). The axis and zero displacement are kept separate.

## Use the original real selector and both weights

Fix the true \(z\), near pair and full shared classes. In the simultaneous Cauchy expansion of #2667 the signed correlation on a difference \((h,k)\) has literal cuts
\[
 r\in I\cap(I-km'),\qquad v-r\in J\cap(J-(hm-km')) .
\]
The original arithmetic arguments are \(z-v=z-r-j\) and \(z-r\). The original real and shared linear twists subtract to constants under the true shifts. The exact indicator of the second cut is the circle integral of its Dirichlet factor times the two opposite linear twists on \(v,r\). Complete each of those two literal intervals on its full remaining modulus; the envelope of the length-\(O(T)\) Fourier kernels is \(E_T(\theta+a/n)\), \(E_T(-\theta+b/n')\), where \(E_D(t)=\min(CD,\|t\|^{-1})\). These envelopes are common to all displacement-dependent interval ends. Their sums over the respective complete modes, divided by \(n,n'\), are \(O(\log(2T))\), uniformly in the real selector twist. Use (1) at each pair of indices before this summation and integrate against the common \(E_B(\theta)\) majorant. This preserves the hard selector and both signed factors before applying the bounds. On the axes the literal interval in the nonzero variable is taken at each fixed value of the other variable; it needs no real selector twist.

Finally sum the actual near pairs, exact full shared classes and the two physical \(z\)-endpoint weights of \(G(z)\) on the hard \(q\) prefix. No arithmetic time has been identified with another, no endpoint sign has been suppressed in the exact sum, and no selector mode is deleted. The estimates concern this specified signed stripe.

For the exponent checks at full \(B\), \(H_0=X^{17/40}\), \(L_0=X^{27/80}\) up to constants. For opposite native atoms, even \((W_LW_R)^{1/4}/L_0\) is \(O(X^{-7/160})\). On each nonzero axis \(W_i^{1/4}/\sqrt{L_0}\ll X^{-7/320}\). For same-side product \(W\ll T\), the only potentially growing term is the one nonzero axis \(m'\sqrt n\,W^{1/4}/\sqrt{L_0}\) or its mirror. Its exponent is at most \(129/160\), giving the stated \(1/64\) saving. It is at most \(4/5\) when \(W\ll X^{31/40}\). More generally, for \(W_L\ll X^{\rho_L}\), \(W_R\ll X^{\rho_R}\) and \(\rho_L,\rho_R\le4/5\), the full-width saving exponent supplied by this argument is
\[
  \frac3{160}-\frac12\max\left(0,\frac{\rho_L+\rho_R}{4}-\frac{27}{80},
                   \frac{\rho_L}{4}-\frac{31}{160},\frac{\rho_R}{4}-\frac{31}{160}\right).
\]
In particular the unweakened saving follows from \(\rho_L+\rho_R\le27/20\), \(\rho_L,\rho_R\le31/40\). A positive saving follows whenever \(\rho_L+\rho_R<3/2\) within the stated individual caps. These are sufficient bounds. They do not assert a physical signed obstruction when the boundary exceeds a main-term scale.

## Availability and exact controls

For fixed admissible split primes there is a native growing-atom subfamily at total exponent \(0<\rho_L+\rho_R<13/160\). Put the two exact valuations on the appropriate original minus quotients, using \(2y+C\equiv pW_i\bmod\ell_iW_i\) on the left or \(2y+C+2\Delta\equiv pW_i\bmod\ell_iW_i\) on the right, with the distinct original shared prime \(p\). For same-side placement impose both congruences there at their disjoint primes. Require the same fixed cross-difference and native unit exclusions as in the one-atom result. The extra CRT classes are compatible and leave the other legs unit at those primes. In the previous sieve replace \(W\) by \(W_L W_R\): the main count has that reciprocal factor, and the two exceptional-square estimates require \(\rho_L+\rho_R<\gamma<13/80-(\rho_L+\rho_R)\). All unforced primes have unit steps. This gives native availability in the stated range under those gates. Larger-atom theorems are conditional on the original split and valuations.

Run `python3 -IB check_two_atoms.py --local-only` for the standalone CRT, multiplicity and finite slanted boundary counts. Its native mode forces both split cubes in the exact prior progression, verifies the full critical Fourier indices, and replays both hard windows and original endpoint signs. Run without flags for opposite sides, or with `--same-side` for both atoms on the left. The native checks require the q4-simultaneous-stripe-increment, q4-squareful-average-increment and q4-high-mask-increment directories as siblings. The native finite fixtures keep all large remaining quotients at full size; the growing-power sieve is analytic.
