# Route the frozen H91 short norm into six exact order sectors

This is an order-routing and certificate-size theorem for the frozen H91 origin. It does not evaluate the six period/rank gcds, decide the full H_B, or produce a tenth physical integer.

Let E,S be the frozen arrays in the checker, g=gcd(E,S), B=S/g, and s=657. In the short lattice L={(a,b): aE−b is divisible by S}, let (a,b) be its first pinned weighted short row as reconstructed by the checker. Set A=a/s, C=b/s, and n=(aE−b)/S. The exact integer replay gives gcd(a,B)=gcd(a,b/g)=s, gcd(s,B/s)=1, B odd, and gcd(n,s)=1. In particular A and C are positive integers. Write D_j(x+x^−1)=x^j+x^−j.

## Exact physical factor

Let β be the native unit with trace 4·39480499²−2. At an active prime, embed its reduction into an algebraic closure and suppose the physical order d of β^g divides B but does not divide s. Define x=β^(AE), y=β^C in this residue field. Then x/y=(β^g)^((B/s)n) has order gcd(d,s): the entire prime-power part of s is saturated in B and n is a unit on it. Meanwhile (xy)^s=(β^g)^((aE+b)/g). Modulo B this exponent is 2a(E/g), whose gcd with B equals s. Thus (xy)^s is not 1.

For each divisor ℓ of s, define the monic two-variable polynomial by
$$
P_\ell(X,y+y^{-1})=
\prod_{\operatorname{ord}(\zeta)=\ell}(X-\zeta y-\zeta^{-1}y^{-1}).
$$
Galois invariance and inversion of y give integral symmetric Laurent coefficients, hence integral polynomial coefficients in Y=y+y^−1. The product is D_s(X)−D_s(Y). At the physical specialization X=x+x^−1, the factor labeled gcd(d,s) is the only vanishing factor: equality of reciprocal traces forces x=ζy or x=(ζy)^−1; the latter would give (xy)^s=1. The literal active gate F(D_E(Tr β)) is nonzero at 3, 11 and 73, and we leave 2 and 5 to the existing integral short-minor certificate. At every remaining physical factor all other P_ℓ are units at the selected place, so the full local valuation of the original difference stays in its assigned factor. This is an exact physical-prime routing, not an assertion about unrelated conjugate norm factors.

## Expansion sizes

Let θ be a complex root of F(X)=X²+356X+49284. Then |θ|=222. Its outer reciprocal lift has modulus 221<r<223, by r−1/r≤222≤r+1/r. The positive real native unit β satisfies 1<β<2^54. For any |ζ|=1, the triangle bounds and the checked integer inequality 54C+1≤7A−2 give
$$
2^{7A-2}< |D_A(\theta)-\zeta\beta^C-\zeta^{-1}\beta^{-C}|
 < 2^{125A/16+2}.
$$
For the upper estimate use 223^16<2^125. For the lower estimate use r^A−r^−A>2^(7A), since r>221 and A≥1, then subtract at most 2^(54C+1). Taking both θ conjugates and all primitive roots of unity yields the following strict bounds for the binary logarithm of the absolute norm of each factor:

| ℓ | lower | upper |
|---|---:|---:|
| 1 | 2^396 | 2^397 |
| 3 | 2^397 | 2^398 |
| 9 | 2^398 | 2^399 |
| 73 | 2^402 | 2^403 |
| 219 | 2^403 | 2^404 |
| 657 | 2^404 | 2^405 |

The smallest raw factor is already far too large to expand. These are size bounds on the factors, not lower bounds for the associated gcds. The next relevant tool is a compressed prime-ideal or recurrence computation, not an expansion of these norms.

Replay with standard Python: the short-frame checker verifies the integral rebasing, 2/5 valuations, native exclusions and exact bounds. The second checker verifies p=189377 as a changed-origin, valuation-one comparison with unique factor P_9, and the non-vanishing at the literal origin. This comparison does not add a frozen integer. Dependencies: #2400, #2403, #2406, #2413.
