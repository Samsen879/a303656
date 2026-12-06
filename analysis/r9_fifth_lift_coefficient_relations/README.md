# Carry transport across coefficient relations in a fifth lift

Let p be an odd prime, O=Z_(p), and let C be a polynomial column over O. In a fixed finite lift chart, suppose the next obstruction has the form Psi=delta_p(C)+P, considered only where C=0 mod p, with delta_p(s)=(s-s^p)/p for each full component. This quantity is O-valued on O points and equals s/p mod p whenever s=0 mod p.

If a polynomial matrix A gives a coefficientwise relation AC=pE, then on the zero set one has
`A Psi = E + A P mod p`. Also `A DC=0 mod p` there by differentiating the coefficient identity. The latter does not imply the former vanishes. In particular, eliminated fourth-layer rows can impose new fifth-layer constraints: retain E, which needs C modulo p². A merely pointwise-zero relation is not a coefficient syzygy.

More precisely, put B=F_p[z], I=(C mod p). Modulo I, the known projected right side `E+A P` is independent of lift of A; changing A by pB' changes E by B'C. The lift rule is B-linear and annihilates Koszul relations, for which one can choose the exact antisymmetric C-relations as lifts. Hence it factors through the first Koszul homology. This is a necessary test only: with C(z)=z²+p, P=0 and z=0 the syzygy module is zero but the next obstruction is 1. For a sufficient pointwise projection system, check that the evaluated relations span the required left kernel.

## Controls on actual integers

- Restrict x to 0 mod 3. The two functions x³+54 and 9x+54 agree mod 81 on the entire chart. At the unique cubic zero t=1 (x=3t) the divided carries both equal 1. Their coefficient derivatives differ and the counts mod 243 are 0 and 9. Thus a fourth-layer value table plus its zero carries is not enough.
- Let A=a², B=b³-p²b. For the original pair (A+B, 3A+2B+p⁴d), use the coefficient combination second-minus-twice-first, giving A+p⁴d. On a,b=0 mod p the first equation forces a=0 mod p²; the reduced new condition is u_a²+d=0 for a=p²u_a. Dropping it gives incorrect counts at both p=3 and p=5.
- Same coefficients even through mod p^5 need not determine the sixth lift. For x=0 mod p², x² and x²+p⁵ give respectively p³ and 0 roots mod p^6, since a square cannot have valuation 5.

Run `node verify.js` (Node 18+, no dependencies). The result supplements the fifth-layer quadratic gate in [#188](https://github.com/Samsen879/a303656/pull/188). It does not certify the native sextic catalogue, any infinite lifting, or integer solutions.
