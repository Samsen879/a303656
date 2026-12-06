**The signed Brun weight in #2276 has an unavoidable cost in the absolute spectral-budget method, even if all its terms are first regrouped into signed, mixed-modulus packets.** At \(H=F X^{2/3}\) for fixed \(F\), that cost exceeds the sieve main term by a factor \(\gg v^{2/3}/(F\log v)\) as the sieve cutoff \(v\) grows. This holds for each original mod-216 phase and every window in the draft’s range. It is a lower bound on the proof budget. The actual signed spectral error and the critical Boolean density remain open. [O4 draft #2276](https://github.com/Samsen879/a303656/pull/2276)

### The obstruction for the actual signed weight

Write \(w_v(N)=\sum_{d\mid N}\rho_v(d)y_0(d)\) for the draft’s signed Brun polynomial, with \(y_0(p)=(p+1)/(2p-1)\) for split primes \(p\le v\). Use it on literal determinant-24 matrices \(M=\gamma H_0\), with \(4m+48=\|M\|_F^2\). Fix one admissible class of \(\gamma\bmod216\) in each of the phases \(m\equiv73,181\bmod216\). These classes exist in the actual matrix orbits, as the replay below verifies.

In a common finite congruence quotient containing \(216\prod_{p\le v,\ p\equiv1(4)}p\), put \(I_p=1_{p\mid m(m+24)}\). Condition on the chosen native class and use uniform measure on that finite slice. Each split coordinate is uniform and the coordinates are independent **on the quotient**. This is a group calculation; it supplies no independence assertion about integer points in a window. The exact event density is
\[
G_p=\frac{2(2p-1)}{p(p+1)},\qquad y_0(p)G_p=\frac2p .
\]
Indeed the determinant-24 parametrization is invertible modulo \(p\). In each of the disjoint zero-norm branches there are \(2p-1\) choices for the zero-norm vector and \(p-1\) for the vector with prescribed nonzero norm. Division by \(p(p^2-1)\) gives \(G_p\). The event is divisibility by \(p\), with no restriction on its higher valuation.

Let \(\Delta_p\) be conditional expectation on the \(p\)-coordinate minus the constant expectation. The **signed** polynomial has the exact single-prime component
\[
\Delta_p w_v=C_p\,y_0(p)(I_p-G_p),
\qquad
C_p=\partial_p\mathcal L(g),\quad g_p=2/p ,
\]
where \(\mathcal L=\prod_i U_i-\sum_i V_i\prod_{j\ne i}U_j\) is the actual Brun bin polynomial from #2276. Its signs matter. In the bin containing \(p\), with \(k\ge6\), the derivative of \(U_i\) is minus the odd Bonferroni sum through degree \(2k-1\), with \(p\) omitted. The magnitude of that sum is at least
\[
e^{-5}-3^{12}/12!>0 .
\]
This uses the draft’s bin bounds \(\sum g_p<3\) and \(\prod(1-g_p)\ge e^{-5}\). Also \(\partial_p V_i\ge0\) and \(\sum_{j\ne i}V_j/U_j<1/2\), so the two derivative contributions have the same sign. Consequently, uniformly for every split \(p\le v\),
\[
C_p<-\frac1{1000}\prod_{q\le v,\ q\equiv1(4)}(1-2/q).
\]
Since \(G_p\asymp1/p\) and \(1-G_p\ge2/5\), the normalized \(L^3\) masses satisfy
\[
\sum_{p\le v,\ p\equiv1(4)}\|\Delta_p w_v\|_3
\gg \frac{v^{2/3}}{(\log v)^2}.
\tag{1}
\]
Here the product is \(\asymp1/\log v\) and the reciprocal prime sum on a sufficiently wide fixed-ratio interval below \(v\) is \(\gg1/\log v\). Both follow from the fixed-progression Mertens estimate with its \(O(1/\log v)\) relative remainder. [O4 Brun construction](https://github.com/Samsen879/a303656/blob/c21deff8c7304091901ac2a68da5b0ac48c4526a/analysis/web4-o4-gap24-boolean-two-thirds/O4_round4_proof.md), [Williams, Theorem 1](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf)

### Mixed-modulus regrouping cannot remove this cost

Allow an exact representation of the signed sieve as a sum of packets. A packet is a function constant with arbitrary signed coefficients \(b_i\) on disjoint cosets of a congruence subgroup of index \(J\). Its modulus may mix primes or use prime powers. Different packets may use different subgroups. The equality is an equality of congruence functions on the native gate.

For one packet, restrict to the fixed mod-216 class above. Nonempty intersections are cosets of a single subgroup of the slice, of index \(J'\gg_{216}J\). Let \(J_p\) be the index of its image in the split \(p\)-coordinate. Then \(\prod_pJ_p\le J'\). The single-prime component vanishes if \(J_p=1\). Otherwise conditional expectation has \(L^\infty\) norm at most \((J_p/J')^{1/2}\|b\|_2\), by Cauchy–Schwarz over the \(J'/J_p\) cosets above that coordinate. Its \(L^2\) norm is at most \(J'^{-1/2}\|b\|_2\). Interpolation and centering give
\[
\|\Delta_p{\rm packet}\|_3
\le 2(J_p/J')^{1/6}J'^{-1/3}\|b\|_2.
\]
If \(n\) coordinates are active, \(J_p/J'\le2^{-(n-1)}\) at each of them. Hence their sum is \(O(J^{-1/3}\|b\|_2)\), with a constant independent of the common level and the number of active primes. Apply this to any packet decomposition and use (1):
\[
\boxed{\displaystyle
\sum_{\rm packets}J^{-1/3}\|b\|_2
\gg_{216}\frac{v^{2/3}}{(\log v)^2}.}
\tag{2}
\]

The absolute pretrace route charges a packet
\[
X\delta\,\frac{\|b\|_1}{J}
+\sqrt X\,\delta^{-1/2}\|b\|_2 .
\]
The \(\ell^2\) spectral charge allows a signed packet to be treated jointly. It comes from the small-kernel Gram matrix: its absolute row and column sums are \(O(T^2)\), so Schur gives spectral mass \(O(T^2\|b\|_2^2)\). This is more permissive than charging its cosets individually. Even allowing each packet an unrestricted optimal \(\delta\), its numerical budget is \(\gg X^{2/3}J^{-1/3}\|b\|_1^{1/3}\|b\|_2^{2/3}\). By (2), the total is at least
\[
\gg X^{2/3}\frac{v^{2/3}}{(\log v)^2}.
\]
This covers charging the sharp endpoints separately and the draft’s absolute two-endpoint annulus estimate. For the latter the physical radii are exactly \(R(T)=\operatorname{arcosh}(1+T/12)\). At both endpoints \(R(Z+H)-R(Z)\asymp H/X\), and the dyadic band at \(1/\delta\) has no small-frequency gain when \(\delta\le [R(Z+H)-R(Z)]/4\). [Draft and two-endpoint budget](https://github.com/Samsen879/a303656/pull/2276), [Petridis–Risager, §5](https://arxiv.org/pdf/1408.5743)

The signed sieve main term is \((8/27)H\mathcal L(g)\asymp H/\log v\). At fixed \(F=H/X^{2/3}\), the ratio of the absolute budget to this main term tends to infinity for **every** \(v\to\infty\). Thus changing levels, grouping more cosets, or optimizing smoothing within this absolute packet method cannot improve the critical logarithmic density by growing \(v\). A lower estimate for the true combined signed endpoint remainder, such as the draft’s SG, is still a separate possible route.

### Exact native replay

The verifier constructs a literal determinant-24 pair in each phase with a **negative** signed Brun weight and a split square dividing \(m(m+24)\). It checks all prime flags through \(v=200\), rather than deleting prime powers. The marked term is included at the upper endpoint of one critical-length interval and excluded at the lower endpoint of the next. This checks that term and its Boolean support. It does not enumerate the two whole windows.

I ran the standard-library verifier below. It reported negative weights in phases 73 and 181, at marked integers of 86 and 89 digits respectively. The the standalone verifier has SHA-256 `a78dc21120e630c08d26035c21103b370baebbca2832b56de460fb1dddd1b5c3`.


Root independently reran both native endpoint controls. This is a strict obstruction for an absolute proof budget, not an estimate for the actual signed endpoint remainder or a disproof of the critical Boolean bound.
