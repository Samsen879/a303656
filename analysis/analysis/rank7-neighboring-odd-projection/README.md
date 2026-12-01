# Prove odd-class projection injectivity for canonical saturated divisors

Uses the certified neighboring prime N=C−2370² and a sharp small-norm argument. Every proper saturated divisor projects nontrivially to the odd neighboring class group, with projections distinct except 1 and C. Controls exercise a failed hypothesis as well. No factor or literal C/T decision.

**The literal \(C\) and genus-16 \(T\) remain UNKNOWN.** In the neighboring order \(\mathbb Z[\sqrt{-N}]\), with \(N=C-2370^2\) the certified prime, every proper saturated divisor of \(C\) has a **nonzero odd class component** in its canonical orientation. More strongly, distinct saturated divisors have distinct odd projections, except for \(1\) and \(C\). This rules out recovering a proper divisor by identifying its oriented class with either of the two classes in the neighboring two-primary subgroup.

### Neighboring-prime obstruction

Let \(N\equiv5\bmod8\) be prime, \(c\) even, and \(C=N+c^2\), with \(\gcd(c,N)=1\) and \(2C<3N\). Put \(\theta=\sqrt{-N}\). For each saturated divisor \(d\mid C\), the ideal
\[
I_d=(d,c+\theta)
\]
has norm \(d\). This fixes the orientation at every prime of \(d\), since \(-N\equiv c^2\bmod C\). In particular \(I_C=(c+\theta)\) is principal.

The neighboring class group has exactly two ambiguous classes. In the reduced-form boundary formulas, an ambiguous class gives a saturated factorization of \(N\), which is prime. The two classes are the identity and the dyadic class \(\tau\) of norm \(2\). The represented-norm character \((\,\cdot\,/N)\) is well defined on classes because the norm of a principal generator prime to \(N\) is a square modulo \(N\). It takes value \((2/N)=-1\) on \(\tau\). Thus \(\tau\) is not a square, and the entire two-primary subgroup is \(\{1,\tau\}\). Squaring kills that subgroup and is bijective on the odd subgroup.

For two saturated divisors, cancel their common oriented prime powers in \(I_d I_e^{-1}\), using conjugate ideals for negative exponents. The resulting integral ideal is primitive and has norm \(m\), the product of the full prime-power blocks in their symmetric difference. If the difference is nonempty and omits a block, then \(1<m\le C/3<N/2\).

* A principal class would give \(x^2+Ny^2=m\). The bound forces \(y=0\), which contradicts primitivity at \(m>1\).
* The class \(\tau\) would give \(x^2+Ny^2=2m<N\) after multiplication by the ideal of norm \(2\). Again \(y=0\), but \(2m\) has \(2\)-adic valuation one.

Thus the odd projections differ. If the symmetric difference contains every block, \(d\) and \(e\) are complementary, so their odd projections are inverses. Equality would make both projections trivial. For a proper nontrivial divisor this is already excluded by comparison with \(1\). Consequently the neighboring odd class group contains at least \(2^{\omega(C)}-1\) distinct classes from these subsets. The same norm argument gives a quantitative check on a supplied odd annihilator \(j\) of any nontrivial signed oriented ideal of norm \(m\): necessarily \(2m^j\ge N\).

For the literal input there is also a direct arithmetic consequence. The element \(2370+\theta\) is **irreducible but not prime** in \(\mathbb Z[\theta]\). An integer dividing it divides its coefficient \(1\). Two noninteger factors would have norm product at least \(N^2>C\). Yet the quotient by this element is \(\mathbb Z/C\mathbb Z\), and the literal Fermat test certifies that \(C\) is composite. This explains why searching for element factors, or restricting ideal factors to the two-primary subgroup, cannot extract the desired divisor.

I reran the existing 38-row ECPP certificate for the same literal \(N\). Its decoded SHA-256 is `ac3551d1695ea8ec8a4767d0477db4ffde7dcb555a7096ea689f5417f9636d30`. The replay below takes that independently certified primality as input. Its exact controls distinguish a true norm \(145\), an odd-inert nonnorm \(33\), and a collision at \(209=13+14^2\) outside the size hypothesis. At \(209\), \(3+\sqrt{-13}\) has norm \(2\cdot11\) with the required orientation at \(11\), so the proper block really does project to the identity.

### Portable arithmetic replay

Run `python3 -I -B check.py` in this directory.
