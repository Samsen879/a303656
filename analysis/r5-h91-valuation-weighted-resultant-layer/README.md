A valuation-weighted resultant bound gives a uniform exclusion for two unbounded families of finite H91 panels. One allows both the largest period prime and its depth to grow. The other fixes the known label \(197\) and allows arbitrary depth from \(12\) onward. Neither requires a new prime scan.

### A sharper maximal-layer inequality

In an inclusion-minimal hit cover, let \(\ell^a\) be a maximal primary coordinate of the period lcm. Freeze every digit except its top \(\ell\)-digit at a common unit phase for the rows below that layer. The maximal-depth rows must cover all \(\ell\) choices.

The previous resultant \(R_m\) gives a stronger bound than counting the primes that divide it. For reciprocal roots \(\alpha,\alpha^{-1},\beta,\beta^{-1}\), it factors in the splitting field as
\[
R_m=\prod_{z\in\{\alpha^2,\beta^2,\alpha\beta,\alpha/\beta\}}
       \frac{(z^m-1)^2}{2z^m}.
\]
Each factor accounts for at most two unordered root pairs. If \(k\) roots occupy one order-\(m\) coset, their \(\binom{k}{2}\) collisions therefore cause at least \(k-1\) distinct factors to vanish modulo the physical prime \(r\). Each contributes at least two to \(v_r(R_m)\) at a good prime. Consequently
\[
\kappa_r(m)\le1+\tfrac12v_r(R_m).
\]

Put \(A=a+\nu_\ell(2SB)\) and \(M=\ell^A\), where \(B\) is the chart step. An exact phase period with \(\ell\)-depth \(a\) forces \(M\mid r-\chi_r\) by the order formula for \(\gamma^{2SB}\). Thus each maximal row has \(r\ge M-1\). If there are \(n\) distinct physical primes in that layer, a necessary condition for coverage is
\[
\boxed{\ell\le n+\frac{\log|R_\ell|}{2\log(M-1)}.}
\]
The outer conjugate roots have modulus at most \(223\), so the displayed factorization gives \(|R_\ell|\le16\cdot223^{6\ell}\). The collision cost is therefore \(O(\ell/\log\ell)\), uniformly in depth and anchor.

### Two uniform exclusions

**Growing largest label.** For each Pell character \(\chi\), inertness, \((-11/r)=1\), and \((10/r)=\chi\) select exactly 20 reduced classes modulo \(440\). Combining with \(r\equiv\chi\pmod M\) and applying Brun–Titchmarsh gives
\[
n\le \frac{X}{2\varphi(M)\log(X/(440M))}
\]
if all maximal rows have \(r\le X\). Hence \(X=(2-\epsilon)M\ell\log\ell\), for fixed \(0<\epsilon<2\) and sufficiently large \(\ell\), cannot supply a maximal layer of a minimal cover. The explicit choice \(\ell\ge2^{64}\), \(X=M\ell\log\ell\), also suffices. [Montgomery–Vaughan, *The large sieve*](https://doi.org/10.1112/S0025579300004708)

This excludes any finite cover by a family in which each nonconstant row satisfies that envelope for **its own largest period prime**. In a hypothetical minimal subcover, take its largest period prime \(\ell\). Every row reading its top digit is tagged by that same \(\ell\), so the estimate applies without assuming the original panel stays intact under minimization.

**Fixed label \(197\), unbounded depth.** Take \(M=197^A\), \(A\ge12\), and cap the physical rows by \(1576M\). Counting only congruence classes gives at most \(145,144,143,144\) candidate pairs \((\chi,(r-\chi)/M)\) for the four exponents \(A\bmod4\). This count does not test primality. Exact quadratic-ring arithmetic gives
\[
|R_{197}|<(197^{12}-1)^{104}.
\]
Thus the collision cost is less than \(52\), and \(145+52=197\) rules out coverage strictly. In particular, no finite cover exists when every row has largest period prime \(197\) and satisfies these depth and physical-prime bounds. This family needs no analytic sieve input.


### Independent replay and scope

`python3 -B verify.py` checks the exact congruence-class counts and the fixed 197 resultant magnitude. The growing-label assertion uses the cited Brun–Titchmarsh prime estimate; the 197 branch does not. Both conclusions are explicitly size/depth-restricted exclusions of finite cover patterns, not a complete all-prime argument or a tenth witness.
