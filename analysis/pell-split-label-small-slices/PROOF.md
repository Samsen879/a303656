# Split labels: exact classification on b≤2 or a≤7

For nonnegative integers a,b with s=3^a+5^b>32, the condition 15(s−4)(s−32) square holds on the union b≤2 or a≤7 exactly for (2,2),(3,2),(6,2). No claim is made for a≥8 and b≥3.

We use the [three-seed parametrization](https://github.com/Samsen879/a303656/commit/c3bef98c92001be945ee1c1ab7df1cb5714771d7), the [exact elementary exponent gates](https://github.com/Samsen879/a303656/commit/daa1ac524b6d45545eb3ee2b945322316003e7c7), and the [Bilu–Hanrot–Voutier primitive-divisor theorem](https://doi.org/10.1515/crll.2001.080): for a Lucas or Lehmer pair the sequence term at every index n>30 has a primitive prime divisor, so cannot have absolute value 1.

## Shared quadratic ideal reduction

For (D,q)=(14,3) or (46,5) use K=Q(√−D) and its full ring of integers Z[√−D] (−D is squarefree and 2 mod 4). Suppose β=2v+√−D has norm 2 q^(2k), k≥1. Since 2 ramifies, the unique prime ideal above 2 occurs exactly once by norm. Prime q splits because −D is a nonzero square mod q. The two primes above q cannot both divide β, for then the rational integer q would divide both its coefficients. Choose β₀=2±√−D, of norm 2q², with the same prime ideal above q as β. By unique factorization of ideals,
(β)=(𝔭₂)(𝔮)^(2k), (β₀)=(𝔭₂)(𝔮)^2, and (2)=𝔭₂².

If k is even, β₀^k/2^(k/2) generates 𝔮^(2k), so dividing β by it gives an integral generator of 𝔭₂ of norm 2. No x²+D y²=2 exists in either ring. Hence k is odd. The same ideal identities then give β=±β₀^k/2^((k−1)/2), since the quotient is a unit and the only units are ±1.

Set A=√2+√(−D/2), B=√2−√(−D/2), choosing the radical sign to match β₀. This is a Lehmer pair: both are algebraic integers, (A+B)²=8 and AB=q² are nonzero coprime rational integers, and A/B is not a root of unity because A/B+B/A=(4−D)/q² is rational nonintegral. For odd k, the coefficient of √−D in β₀^k/2^((k−1)/2) is precisely L_k=(A^k−B^k)/(A−B) (up to the chosen radical sign). Thus |L_k|=1. The odd-index recurrence is L_(k+4)=(4−D)L_(k+2)−q^4 L_k, starting with L₁=1 and L₃=8−q². By the primitive-divisor theorem it suffices to check odd k≤29.

## Application to b=2 and a=2

The prior gates give b≥2 and solve odd a at b=2 as a=3 only. For even a at b=2 they give a=2 mod 4 and 3^a−7=2v² as a necessary condition. Put a=2k; β=2v+√−14 has norm 2·3^(2k). The shared reduction and exact recurrence leave only k=1,3, hence a=2,6. Both pass the original square test.

For a=2 the parity gate forces positive even b. Set X=5^b+5 and Y=5^b−23. Their gcd divides 28, v₂(Y)=1, and neither 3 nor 5 divides Y (reduce modulo 3 and 5). The test 15XY square forces Y=2v² or 14v² because other primes dividing Y alone have even valuation. The second case is impossible mod 5, since Y=2 mod 5. With b=2k, β=2v+√−46 has norm 2·5^(2k). The shared reduction and recurrence leave k=1, hence b=2.

## The remaining a≤7

At a=3, the prior mod-1650 gate excludes odd b≥3. At even b≥2, write X=5^b+23, Y=5^b−5. Their gcd divides 28, Y is 2 mod 3, 3 divides X, 5 does not divide X, and v₂(Y)=2. Thus X=3w² or 21w². Since X=3 mod 5, only X=3w² is possible. The square condition then says Y=5u², or u²+1=5^(b−1). In Z[i], the factors of 5 cannot both divide u+i because its imaginary coefficient is one. Unique factorization gives a unit times (2+i)^(b−1) or its conjugate. The exponent b−1 is odd and u is even, so the unit cannot be ±i: the power has even real part and odd imaginary part by reduction mod 2. Thus the ordinary Lucas pair 2±i has |L_(b−1)|=1. Its sum 4 and product 5 are coprime; its ratio plus inverse is 6/5, nonintegral. The odd terms start 1,11 with recurrence coefficients 6,−25. The exact check leaves b−1=1, hence b=2.

The earlier gates already exclude a=0 and settle a=6. For a=1,4,5 use the complete mod-120 seed periods; for a=7 use mod 504. The replay checks all states against all positive powers of 5 at each modulus and checks the state returns. Finally 34,52,754 give square roots 30,120,2850 of the original test quantity. All arguments apply without a height cutoff on the specified slices.

Run `python3 -I -O -B replay.py`. The replay covers the finite parts of the proof; the ideal argument and published theorem discharge the unbounded indices.
