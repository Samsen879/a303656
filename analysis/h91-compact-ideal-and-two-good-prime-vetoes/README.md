# Compact H91 ideal support and independent good-prime vetoes

Frozen base 21ca85cc4eb2058ea165ceedabeb60425532a54d. Run python3 -I -B replay.py. The proof uses the literal w1 cubic and an explicitly separate comparison offset. It does not compute a Cassels–Tate pairing or decide the rational Kummer membership of the known class.

Let ξ be the cubic generator, P(X)=X²+11X+40, α=10P(ξ), and U=1000e²+4895e+7921. Direct exact polynomial identities give λ·α=((ξ²+(11−200e)ξ+3600)/20)² and N(α)=(8000U)². Thus α is a compact representative of the same known class.

For each of the two specified offsets, P(ξ)/40 is integral: its characteristic polynomial has integer trace, middle coefficient and norm (the latter equals U²). It is a unit at 2 and 5, as U is prime to 10. At 3 there is a simple degree-one component and an unramified quadratic component; in the quadratic component ξ=2+3z and P(ξ)=3(22+15z+3z²), with a unit factor. The simple component reads a unit. At any q≥7 dividing U, the GCD of the two reduced coefficients of g mod P is 120 (checked exactly), and gcd(U,disc g)=3. Therefore the common root of P and g modulo q is a single simple linear factor. The norm forces its exact exponent to be 2v_q(U). Together these facts prove the ideal identity
$$
(\alpha)=(3,\xi-2)\left((20)\,(U/3,\alpha)\right)^2.
$$
In particular, the half-exponents are represented without factoring U. The checker includes the nonsquare simple residue at 11 that keeps the known class nontrivial.

Two new candidate square-norm representatives have independent good-prime vetoes. For the literal coefficients a,b,c let J=9ab−2a³−27c and L=391600e+782401. The candidates are γ1=J(3ξ+a) and γ2=−L(11ξ+40). Their norms are J^4 and (40L²)^2 respectively, as follows from the depressed cubic and its exact value at −40/11.
- At p=13, good reduction is verified, v13(J)=1 and the unique selected root is ξ=6 mod 13. The linear factor has norm J, so the selected valuation becomes even, while the other valuations are odd. γ2 is a unit there.
- At p=571, good reduction is verified, v571(L)=1 and the selected root is ξ=204. The same parity argument vetoes γ2 while γ1 is a unit there. Despite this global veto, γ2 has a genuine local point at −40/11 over Q_5 by the square-unit test.

The known class has even valuations at both these good primes. Thus the span of these three classes has Selmer intersection exactly the span of the known class, without assuming anything about other classes. Dependencies: #2411, #2417 and #2424.
