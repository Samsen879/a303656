# CORE-X52 — Mixed CRT residues at a physical corner

Fix 0 < beta < 1 and C > 0. There are arbitrarily large T=3^c, with c even, for which the following construction works. Put H=log T, Z=C log H, and let P consist of every prime 7 <= p <= Z congruent to 3 modulo 4. The CRT assignment can prescribe any partition of P into units and nonunits, with both parts nonempty. For each nonunit prime, any residue modulo p² is allowed subject to divisibility by p. At one designated nonunit prime prescribe valuation exactly one. For each unit prime, allow every reduced residue modulo p² except the lifts of one forbidden residue modulo p, specified below.

Uniformly for all such choices there are actual targets with one small positive boundary residual carrying the designated exact witness. Yet H^(2-o(1)) interior rows survive every prime in P and also 3, independently of the odd-valuation depth used. In particular a completion to O(log n/log log n) uncovered rows within this growing mixed class is impossible using this screen alone.

## Exact physical menu

Use even c tending to infinity with 9/25 < 5^k/T < 23/50, where k=floor(log_5 T). Such c exist by density of the multiples of 2 log_5 3 modulo 1, since log_5 3 is irrational by unique factorization. Let d be the least nonnegative even exponent with 5^d > 2(2T)^beta, and S=T+5^d. For large T, d<k and 5^d=O_beta(T^beta). Choose an integer r in [T^beta/5,T^beta/2] with r=5 modulo 12, and set n=S+r. Then n=3 modulo 12 and n/T tends to 1.

The entire legal menu is the rectangle 0 <= i < c, 0 <= j <= k, together with the boundary i=c, 0 <= j <= d. In the rectangle the residual is greater than T(1-1/3-23/50), hence greater than n^beta for large T. The next 5-power is greater than 9T/5 and the next 3-power is 3T, so neither occurs. At i=c, j>d is illegal since 5^(d+1)>5^d+r. At i=c and j<d the residual exceeds (4/5)5^d>n^beta. The corner (c,d) has residual r, which is strictly positive and at most n^beta. Thus there are no zero residuals or ties at the small boundary, and exponent-zero rows are included in the menu.

## Mixed assignment and simultaneous survivors

Take the forbidden residue at p to be 8T modulo p. This is nonzero for every p in P, so all nonunit choices are available without qualification. Apply CRT modulo 12 times the product of p² over P. The logarithm of this modulus is O(Z) by the Chebyshev bound, and the modulus is H^O_C(1). Each prescribed class has a lift in the real r interval for all sufficiently large T, since its length grows like T^beta. The designated valuation one is exact at every lift. No primality restriction on the cofactor of r is needed.

As in #3880 let D=lcm{ell-1 : ell <= Z prime}. Its log is o(Z). For completeness, for fixed K >= 2 the prime factors at most Z/K contribute O(Z/K)+O(sqrt(Z) log² Z), by Chebyshev and the contribution from higher prime powers. Each prime factor t>Z/K must have mt+1 prime for some 1 <= m<K and contributes only once for Z>K². For each m, sieve prime t by any fixed set of odd primes s not dividing m. Apart from finitely many exceptions, among the s-1 reduced residues one is forbidden at every s. The prime number theorem in fixed progressions gives an upper limiting proportion at most the product of (1-1/(s-1)). The divergent prime reciprocal sum sends that product to zero. Thus these large t contribute o_K(Z), and K can tend to infinity. Consequently D=H^o(1).

Use the actual interior rows i= c+2 modulo D and j=d modulo D with i,j>=1. Fermat's theorem makes their residual congruent to r-8T modulo every p in P. It is therefore a unit at all of them, including the primes where the corner is an exact odd-valuation nonunit. These rows are even in i since D is even, so their residual is 1 modulo 4. It is coprime to 3 since n=0 modulo 3 and j>=1. Their number is (c/D+O(1))((k+1)/D+O(1))=H^(2-o(1)). The reference c+2 only specifies a congruence. Every counted i is strictly below c.

There is a second family obtained by using i=c-2 modulo D. Its forbidden residue is -8T/9 modulo p, interpreted using the inverse of 9, and is different from 8T modulo every p in P. In particular if all primes but one avoid both forbidden residues, the remaining prime's class can be completely arbitrary, and one of the two families still works. Either sign accommodates any number of actual odd witnesses at the corner, given the respective unit exclusion.

## Repair cost and check

If additional prime-square assignments have product at most H^A and each additional prime divides at most B residuals on the surviving grid, they remove at most BA log H/(2 log 2) rows. This applies even when the additional primes divide the corner. For B <= H^(2-delta) with fixed delta>0 this still leaves H^(2-o(1)) rows, since the bound uses only incidence and ignores valuation parity. This is a modulus-budget statement. It does not preclude unrestricted unit assignments that hit both reference grids, or primes with larger incidence.

An exact integer check at beta=1/2, c=408, k=278, d=140 used the first r >= floor(3^204/2) satisfying r=5 modulo 12, r=7 modulo 49, r=11 modulo 121, and r modulo 19 avoiding 0 and 8T. With D=90 the check enumerated the full physical menu. The only nonnegative residual whose square was at most n was at (408,140), and all 12 tested interior grid residuals were positive, 1 modulo 4, and coprime to 3, 7, 11, and 19.

The screen obstruction does not decide whether any survivor is a sum of two squares.
