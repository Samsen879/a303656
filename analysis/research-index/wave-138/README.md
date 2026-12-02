# A303656 independent audit · Wave 138

## #1666 · Actual rational Mumford degrees zero through three excluded

**Verified for the #1658 class** \(s_*=[-F(0)/d]\) on the literal Jacobian. Here \(d=X-t\), \(F=Jg\), and \(g(d)=G(t+d)\). In the odd-degree chart \(x=-F_0/d\), \(F_0=F(0)\), the base branch point \(B\) is the point at infinity. In a reduced divisor it is absent from the finite support. The two points at old \(d=\infty\) are conjugate over \(\mathbb Q(i)\) and form a hyperelliptic pair. A rational reduced divisor contains neither. The other branch points have rational coordinate degrees 6 and 27 by #1658, so a rational divisor of degree at most three does not meet them. This last restriction uses rationality over \(\mathbb Q\).

If the \(d\)-coordinates of the effective divisor are the roots \(d_i\) of a primitive \(\mathbb Z_2\) polynomial \(u\) of degree \(r\) with \(E=u(0)\ne0\), then the descent value at a branch root \(\theta\) is
\[
\prod_i\bigl(-F_0/d_i+F_0/\theta\bigr)
=(F_0/\theta)^r\,u(\theta)/E .
\]
The two signs in the product and in \(E\) cancel. Division by the target gives the required square tests \(-u/E\) for odd \(r\) and \(-F_0\theta u/E\) for \(r=2\). The independent checker also excludes degree zero since the target is not square on the \(g\) algebra, using the equivalent test at \(-F_0d/4\).

### Independent finite sieve

The binary factorization of \(g\) has two distinct irreducible factors of degrees 8 and 19. Hensel lifting gives two unramified fields. A primitive polynomial of degree at most three evaluates to a unit in both because its nonzero reduction has degree below both residue degrees. Since \(F_0/4=5\bmod8\), the valuation \(c=v_2(E)\) must be even. Write \(E=2^c z\), \(z\) odd. In each unramified field a root modulo 8 of a unit lifts because \(v_2(2w)=1\) at a unit \(w\). The independent algorithm inverts binary Frobenius, then tests Artin–Schreier trace zero in each residue field for the second digit. This differs from the pinned matrix-elimination algorithm and gives the same full surviving coefficient sets.

| Degree | \(c=0\) | \(c=2\) | Even \(c\ge4\) |
|---:|---|---|---|
| 1 | 0 | 0 | 0 |
| 2 | 0 | 4 | 4 |
| 3 | 0 | 8 | 8 |

In degree 2 write \(u=Ad^2+Bd+E\), and in degree 3 write \(u=Ad^3+Bd^2+Ld+E\). For degree 2 the survivors have \(B=3z\bmod8\), and \(A=4\) at \(c=2\) or \(0\) at \(c\ge4\). For degree 3 they have \(B=-z\bmod8\). At \(c=2\), \(A,L\) are \(0,4\) in either order, and at \(c\ge4\) they are equal in \(\{0,4\}\).

### Exhausting the two branch evaluations and every remote depth

Bit-by-bit Hensel lifting independently gives \(\rho_0=4937452\bmod 2^{25}\) and \(r_\infty=11080815\bmod 2^{25}\), where \(\rho_0=12\bmod32\) and \(\rho_\infty=r_\infty/16\) with \(r_\infty=-1\bmod8\). The second lift uses \(J_\infty(r)=2^{20}J(r/16)\), whose quotient by \(r-r_\infty\) is \(r^5\bmod8\). Both lifts start from simple roots. At \(c=2\) the quadratic survivors give \(u(\rho_0)=8z\bmod16\); \(v_2(-F_0\rho_0u(\rho_0)/E)=5\) is odd. The cubic survivors give \(u(\rho_0)/E=1\bmod4\), so its negative is nonsquare.

At \(c\ge4\) let \(s=v_2(A)\) and \(h=A/2^s\). Quadratics have \(s\ge3\), and cubics have \(s\ge2\). Substitute \(d=x/2^s\) and scale to an integral polynomial. Its reduction is \(x^{r-1}(h x+B)\) modulo 2, with a unique simple unit root. Hence exactly one \(d\)-root has valuation \(-s\), and it belongs to \(\mathbb Q_2\). On that root write \(r_*=2^s d_*\). Division by \(x^{r-1}\) gives
\[
h r_*+B+e(r_*)=0,\quad
 e(x)=2^s E/x\ \text{(quadratic)},\qquad
 e(x)=2^s L/x+2^{2s}E/x^2\ \text{(cubic)}.
\]
All correction terms vanish modulo 8, including the cubic \(s=2\) case because \(4\mid L\). Thus \(r_*=-B/h\bmod8\). A simple coordinate root fixes a single point of the divisor over \(\mathbb Q_2\), so \(-d_*F(d_*)\) must be a square.

- At \(s=3\), \(J/d_*^5\) and \(g/d_*^{27}\) are units, giving odd valuation \(-99\) for the curve value. At \(s\ge7\), \(J/(J_6d_*^6)\) and \(g/d_*^{27}\) are \(1\bmod8\). After removing the square \(J_6d_*^{34}\), the curve unit is \(-1\bmod8\).
- At \(s=5,6\), the Kummer value at \(\rho_\infty\) has normalized base unit \(-5B/z=1\bmod8\) in degree 2 or \(-B/z=1\bmod8\) in degree 3. Its correction relative to that unit is \(A\rho_\infty/B\) of valuation \(s-4\). The lower terms are divisible by 8. Both depths therefore change the unit away from \(1\bmod8\).
- At \(s=4\), the curve square class is \(-r_*(r_*-r_\infty)\), by the quotient \(r^5\bmod8\) and the even total scale \(2^{-132}\). At \(\rho_\infty\) the Kummer expression relative to its base unit factors as \((h/B)(r_\infty-r_*)\) times a unit \(1\bmod8\). To see this, subtract the remote-root equation and factor \(e(r_\infty)-e(r_*)\) by \(r_\infty-r_*\); the quotient has valuation at least 4. Since \(h/B=-1/r_*\bmod8\), the resulting class is \(r_*(r_*-r_\infty)\). The signs are incompatible in \(\mathbb Q_2\). Equality of the roots would give a degree-six branch coordinate in a rational polynomial of degree at most three, which is impossible.
- At \(s=2\), only the cubic survives. The two leading normalized units are \(J/d_*^5=5\bmod8\) and \(g/d_*^{27}=5\bmod8\). Thus the curve square condition is \(-r_*=1\bmod8\), equivalently \(h/z=7\bmod8\). The Kummer expression instead has unit \(5h/z\bmod8\): its dominant \(A\rho_\infty\) term has valuation \(-2\), with the relative \(B/(A\rho_\infty)\) correction \(4\bmod8\). Its square condition is \(h/z=5\bmod8\).

These cases exhaust the finite table and all coefficient heights and denominators. A rational trace realizing \(s_*\) must have reduced Mumford degree 4–16 if it exists. The dyadic local image of the full class remains verified by #1655. Selmer membership, global realization, and literal \(C\) remain open. [Pinned #1666 proof](https://github.com/Samsen879/a303656/blob/567627925ae8c2bad4ade5f2ee76bb59c1a72b62/analysis/analysis/genus16-low-degree-kummer-image/README.md)

## #1664 · Complete conditional-mean projection and squared-energy tail

For each fixed CRT modulus, the normalized true Boolean conditional means have the stated Haar projection. The fixed progression asymptotic uses the inert valuation factor \(\ell_p=(1+1/p)1_{\mathrm{even}}\) after scaling off prescribed even powers, and its average on the zero residue class at finite depth. The inner rectangle keeps weight 1 and shifts each endpoint by only \(O(X/\log X+1)\) integers. Its complement contains \(O(\log X\log\log X)\) labels and contributes \(o(1)\) after the one-form Landau upper bound and normalization. The \(c\) parity \(1/2\) cancels the odd allowed residue factor 2. The mod-27 target coset remains in the expectation, with the same exponent variables at every prime. The finite-modulus limits precede the tail estimate. [Prachar, fixed arithmetic progressions](https://onlinelibrary.wiley.com/doi/10.1002/mana.19530100103)

Under uniform Haar measure at \(p\ge7\), \(u_p=\ell_p-1\) has mean zero and norm squared \(1/p\). If \(p\nmid h\) the odd-valuation events for the two shifts are disjoint, giving correlation \(-1/p^2\); this also holds at each projected depth \(k\ge1\). Cauchy–Schwarz gives the \(1/p\) bound, including every overlap depth. Orthogonality across supports in the target coordinates gives the energy expansion. In an absolute bound on a single support, split each factor into \(p^{-2}\) and \(p^{-1}\mathbf1_{p\mid h}\). For the collision part \(a\), fixing three exponent coordinates leaves at most one class for the fourth modulo \(\operatorname{ord}_a(9)\). This uses a joint congruence on the same exponent and does not assume independent label phases. The 3-coordinate can be bounded uniformly by \((4/3)^2\) in the squared expression. The replay obtained the weighted joint \(7\cdot23\) collision \(6749/898425\), distinct from the product of its two marginals.

Write \(O(a)=\operatorname{ord}_a(9)\) on the squarefree inert support. The summations are bounded by \(\prod_p(1+p^{-2})\sum_a 1/(aO(a))\). For \(a>1\), \(O(a)\ge\log a/\log9\). The Euler product bound \(\prod_p(1+p^{-1-u})\ll u^{-1/2}\) follows by squaring and comparing with \(\zeta(1+u)/L(1+u,\chi_4)\) up to an absolutely convergent factor. It implies \(\sum_{a\le T}1/a\ll\sqrt{\log(2T)}\). Partial summation makes the \(1/\log a\) budget summable. The background-prime tail above \(Y\) costs at most a constant times \(\sum_{p>Y}p^{-2}\). For the collision-prime tail select one such \(p\) and write \(a=pe\). The maximum inequality for \(O(pe)\) implies
\[
O(pe)\gg_\delta O(p)^\delta(\log(2e))^{1-\delta}.
\]
The \(e\)-sum converges for \(0<\delta<1/2\). On \([T,2T]\), primes with \(O(p)\le T^\eta\) divide a product of \(\lfloor T^\eta\rfloor\) integers \(9^j-1\), whose logarithm is \(O(T^{2\eta})\). Their count is \(O(T^{2\eta}/\log T)\); the other primes pay \(T^{-\eta\delta}\) in the dyadic bound. Balancing at \(\eta=1/(2+\delta)\) and summing dyadic blocks gives the tail exponent \(\delta/(2+\delta)\). This proves the **squared** \(L^2\) tail for every \(\rho<1/5\).

A depth-\(k\) replacement differs only on \(0\bmod p^k\), and the corresponding two-shift inner product is bounded by \((1+1/p)^2 p^{-k}\) for every shift. This bound is uniform before reading any other exponent phases, so the same absolute budget applies to the untouched coordinates. At 3 in the target coset the support cost is \(3^{3-k_3}\). Conditional-expectation increments along nested refinements are orthogonal, so their squared costs add. This proves the \(L^2\)-Cauchy limit and the advertised finite-depth error. The independent control checked three depths each at 7, 11 and 23.

On an omitted inert \(p\), the mod-\(p\) kernel centered at zero is \(1/p-\mathbf1_0\). The old-phase integer mass is \(D_p=45(p-1)^2/4\) since half the first-axis addresses are even and each 18-step second-axis block contributes 45 units. With \(p\nmid D_p\), the minimum variance of the \(p\) occupancy counts comes from the two nearest integers to \(D_p/p\). This gives the normalization \(v(p-v)/(p^2D_p^2)\) for \(v=D_p\bmod p\), times \((5K/6)^2\). It survives subtraction of any fixed \(Q\) missing \(p\) by CRT orthogonality. It measures omitted conditional-mean energy. The fully projected true covariance still requires the matching distinct-value moment constant. [Pinned #1664 proof](https://github.com/Samsen879/a303656/blob/ac355b91da74bad52030bc287cc7196a08e19565/analysis/analysis/native-complete-local-l2-projection/README.md)

## Reproduction and retained records

Run **python3 -I -B check.py --full** in this directory. It validates the five pinned blobs and reruns the three stored command receipts. The optional standalone #1662 and #1665 audits were outside this wave. The original #367, #356, #693 and #765–774 scopes, #1529 asymptotic bound, and #1629 effective records carry forward.
