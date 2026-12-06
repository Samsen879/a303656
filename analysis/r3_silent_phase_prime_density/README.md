# Exact zero-label classification and its density

This is a statement about the fixed infinite label phase

`S(u,v)=3^(5+18u)+5^(200+9v)`, `u,v>=0`.

It is not a statement that a prime never divides `N-S(u,v)` for arbitrary N. A zero-avoiding prime makes every residual a unit only when the constructed target is chosen to satisfy `N=0 mod p`.

## Exact finite-field criterion

Fix a prime `p=3 mod4`, `p!=3,5`, put `s=v3(p-1)`, and let r be the largest integer `0<=r<=s` such that 3 and 5 are both `3^r`-th powers in `F_p^*`. Let

`k=min(s,r+2)`, `A0=3^5*5^7`.

Then some actual phase label is zero modulo p if and only if:

1. 3 and 5 are not both quadratic residues modulo p; and
2. A0 is a `3^k`-th power modulo p.

All tests can be evaluated by modular exponentiation; no discrete logarithm is required.

### Proof

For proof only, choose a primitive root g and write `3=g^a`, `5=g^b`, `p-1=2m` with m odd. Zero-label existence is equivalent to solvability in nonnegative u,v of

`18a u - 9b v = m+200b-5a mod p-1`.

Nonnegative indices cover the same finite subgroup as arbitrary integer indices. Thus the condition is divisibility of the right side by

`D=gcd(18a,9b,p-1)`.

Every prime-power part of D away from 2 and 3 divides a, b and m, hence imposes no further condition. Its 2-part is present exactly when b is even; then the right side is even exactly when a is odd. This is precisely condition 1.

Its 3-part is `3^min(s,r+2)`. The term m is divisible by this power, and

`5a-200b = 5a+7b - 207b`,

where `v3(207b)>=r+2`. Therefore the remaining condition is divisibility of `5a+7b` by `3^k`, which is condition 2.

## The 9th-power subcriterion and its precise failure boundary

If A0 is not a ninth power modulo p, zero labels are impossible. However this condition does not exhaust zero avoidance.

At p=6211, both 3 and 5 are ninth powers, A0 is a ninth power, but A0 is not a 27th power:

`3^690=5^690=A0^690=1 mod6211`, whereas `A0^230=136 mod6211`.

Here `(s,r,k)=(3,2,3)`. The complete actual 3/5 orbit supports have sizes 115 and 23, and their additive zero intersection is empty. This prime is missed by the ninth-power subcriterion.

A genuine opposite control is p=43: the actual label `(c,d)=(5,290)` is divisible by 43 to exact valuation one. At p=67, `(c,d)=(5,200)` likewise has exact valuation one.

## Exact natural density

The set of zero-avoiding primes within the rational primes has natural density

`delta = 97/312`.

For primes `p=3 mod4` and `p=2 mod3`, quadratic reciprocity gives `(3/p)=1`. The obstruction is exactly `(5/p)=1`, i.e. `p=11 or59 mod60`, of density 1/8.

For `p=3 mod4` and `s=v3(p-1)>=1`, `(3/p)=-1`, so the quadratic condition is automatic. Conditional on this exact s, the 3-primary logarithms a,b are uniformly distributed in `(Z/3^s)^2`, up to a common unit scaling that does not affect the criterion.

For a uniform pair, the minimum r of its 3-adic valuations has probability `8/9^(r+1)` for `0<=r<s`, and probability `9^-s` for `r=s`. Conditional on `r<=s-2`, divisibility of `5a+7b` by `3^(r+2)` has probability 1/12: among the 72 pairs modulo9 not both divisible by3, exactly6 solve the linear equation. Conditional on `r=s-1`, the probability is 1/4: two of the eight nonzero pairs modulo3 solve it. At `r=s`, it is automatic.

Thus the probability of an actual zero label is

`z_s = 1/12 + 1/(4*9^(s-1))`.

The prime set with `p=3 mod4` and exact s has density `1/(2*3^s)`. Therefore the 3-primary zero-avoiding contribution is

`sum_(s>=1) [1/(2*3^s)]*(1-z_s) = 29/156`.

Adding 1/8 yields `97/312`. The ninth-power-plus-quadratic sufficient subset has density `67/216`; the difference is exactly `1/1404`.

### Field-theoretic independence behind the counting

Put `n=3^s`, `K_s=Q(zeta_n)` and

`L_s=K_s(3^(1/n),5^(1/n))`.

The classes of 3 and 5 in `K_s^*/K_s^{*n}` generate a group `C_n^2`. Indeed any relation `3^a5^b in K_s^{*n}` has n dividing b by valuation at a prime over5, which is unramified in K_s. The class of3 has exact order n: if its order were smaller, the root-of-unity adjustment available in K_s would make3 a cube in K_s. This is impossible because `Q(cuberoot(3))` is a non-Galois extension of Q and cannot lie in an abelian extension of Q.

Kummer theory therefore gives `[L_s:K_s]=n^2`. Cyclotomic automorphisms extend by fixing both chosen positive radicals, producing

`Gal(L_s/Q)=(Z/n)^2 semidirect (Z/n)^*`.

The commutator with the unit -1 acts by multiplication by -2 on the translation subgroup. Since n is odd, the full translation subgroup is the commutator subgroup. Hence the maximal abelian subextension is exactly K_s. In particular

`L_s intersect Q(zeta_(3n)) = K_s`.

The extra cyclotomic digit specifying exact s therefore does not bias the two Kummer translations. All these fields ramify only at3 and5, so they are also disjoint from Q(i), which ramifies at2. Chebotarev gives the finite-level densities above. The tail `s>=T` is contained in `p=1 mod3^T`, whose natural density tends to0; this justifies passing to the infinite sum without an Artin primitive-root assumption.

Author sources checked for the standard inputs:

* J. S. Milne, *Class Field Theory*, Theorem V.3.23, Remark V.3.26(d), and the Kummer theory appendix: https://www.jmilne.org/math/CourseNotes/CFT.pdf.
* A. V. Sutherland, *Number Theory and the LMFDB*, slide 9, Frobenius fixed points and polynomial roots: https://math.mit.edu/~drew/CMSA2022.pdf.

## Independent finite replay

`silent_orbit_replay.py` checks every inert prime `7<=p<=100000` against complete actual 3-power and 5-power orbit supports. This does not enumerate all pairs of support points: it tests the negative of one orbit against the other. It uses no discrete logarithm and no input from the density calculation.

Result: 4807 primes tested, 2985 zero-avoiding; exact match throughout. Eleven additional zero-avoiding primes beyond the ninth-power criterion occur in this range:

`6211,15391,35803,38287,53731,55351,77167,78571,79111,81163,91099`.

SHA256 of the ordered `prime:zero_avoiding` sequence:

`bd23621d834f8c60f014518cc464f3137a9510e1bc22feb26c82f70c845b1955`.

This finite verification is a control for the exact criterion. The density follows from the theorem, not from extrapolation of these counts.

Run `python3 silent_orbit_replay.py` without optimization to regenerate the independent full-orbit checks.
