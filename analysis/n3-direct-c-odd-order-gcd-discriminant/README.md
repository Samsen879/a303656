The literal 832-bit \(C\) remains **UNKNOWN**. I checked one simultaneous relation among its native powers of \(3\) and \(5\). It gives a restriction on **every** prime divisor of \(C\), but returned no proper divisor.

For each prime \(p\mid C\), project \(\mathbb F_p^\times\) onto its odd-order subgroup by raising to \(2^{832}\). Then

- The projections of \(3^{540},5^{270},3^{113},5^{200},7986363\) are pairwise distinct.
- The projections of \(3^{427}\) and \(5^{70}\) are distinct even up to inversion.

In particular, the odd part of \(|\langle3,5\rangle\bmod p|\) is at least \(9\). The projections of \(1,3^{427},3^{-427},5^{70},5^{-70}\) are five distinct elements of that subgroup. Orders \(5\) and \(7\) would make the projection of \(5^{70}\) trivial.

**Certificate.** Compute the five projections \(z_i\) modulo \(C\), and put \(A=z_0/z_2\), \(B=z_1/z_3\). The two gcds
\[
\gcd\left(C,\ \prod_{i<j}(z_i-z_j)\right),\qquad
\gcd\left(C,\ (A-B)(AB-1)\right)
\]
are both \(1\). Since \(v_2(p-1)<832\) for every \(p\mid C\), these two computations cover all \(2\)-power-order ratios in the specified relations, irrespective of the multiplicity of \(p\) in \(C\).

The test can produce a decisive certificate. On the negative control \(737=11\cdot67\), it extracts the unitary divisor \(11\equiv3\bmod4\). Its limit is also exact. Both \(35249=32^2+185^2\) and \(4577=23\cdot199\) return \((1,1)\), although the latter has two inert primes of odd valuation. These controls preserve the native exponents, the five-term congruence, \(C\equiv1\bmod16\), and \(C\equiv2\bmod3\).



A separate exact finite mask verifies more: for **every** prime divisor of literal C, the odd parts of the orders of 3 and of 5 individually each contain some prime power greater than 1,000,000 (not necessarily the same power). Let E be the least common multiple of the odd positive integers through 1,000,000, obtained by multiplying the greatest admitted power of each odd prime. The two exact gcds `gcd(C,3^(2^832 E)-1)` and `gcd(C,5^(2^832 E)-1)` are both 1. Otherwise, a prime whose odd order divides E would divide the gcd. This is a condition on actual prime divisors, not the factorization of C or a sum-of-two-squares proof. Run `python3 verify.py` to check both the new mask and the native collision and counter-controls.
