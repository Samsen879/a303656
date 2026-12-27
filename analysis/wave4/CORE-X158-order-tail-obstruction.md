# CORE-X158 — Exact valuation-one obstruction to low-degree overlap bounds

A303656 remains unresolved. On the X155 physical grid, an odd-degree Bonferroni bound for the fraction of valuation-one-free cells can be strictly negative even after the cube screen. The obstruction extends to degrees of order log log log n. There is also an infinite prescribed subfamily with an exact complete screen through a constant times log n.

## Fixed physical grids for an exact CRT argument

Use the parameters of [X155, PR #3973](https://github.com/Samsen879/a303656/pull/3973), with fixed epsilon in (0,1), including its inner greedy even lifts, H by H grid, and B and X cutoffs. There are arbitrarily large bands [N,2N] in which B,H,j,ell are constant. Indeed, write L = log_5(n/2) and a = epsilon/4. The plateau H=h has L length (h+1)^(1/a)-h^(1/a) tending to infinity and endpoint ratio tending to one. B has at most one jump there. On a constant-B subinterval the Q factors are fixed and the defining upper bound for 3^(2j) is proportional to L, with ratio tending to one. It has at most one jump across a factor of nine. On a constant-j subinterval the upper bound for P=4*5^(ell-1) is affine in L and its endpoint ratio tends to one, so it has at most one jump across a factor of five. A remaining subinterval has length tending to infinity and contains a full doubling band in n.

Fix any one progression class modulo
`M0 = lcm(780, 3^(2j+1), 5^ell, product_{p in F} p^3)`
whose reduction modulo 780 is 379. Here F is X155's eligible inner palette. Run the inner construction with deterministic choices, such as choosing base 3 first when both qualify. The initial exponents and all greedy lifts are constant in the class because they depend only on those residues. The true powers in the grid and both neighbor offsets are fixed in the band. At all these targets the X155 height checks apply, and the anchor divisor has mass >> L^(2-epsilon) at every grid cell.

Let T be all inert primes B<p<=X. Let C be any fixed subset of T, in particular the eligible outer palette used in the X155 cube screen. Every tuple of residues n mod p^3 for p in T occurs in the band within the fixed inner class. The combined CRT modulus has logarithm O(log L + B log B + X log X) = o(L), while N is exponential in L. Take exactly one representative per tuple. Expectations below are finite means over this explicit set of actual targets. Each conclusion of existence concerns individual targets.

## The failed pointwise inequality

At a cell with actual offset s=3^c+5^d, put I=1 when p^3 does not divide n-s for every p in C. Let K be the count of p in T for which v_p(n-s)=1. If S is the set of cells surviving the cubes, the proposed sufficient inequality at odd degree k is

```
sum_{cell in S} sum_{r=0}^k (-1)^r binom(K,r) > 0.
```

This is the exact Bonferroni lower bound for the number of screened cells. It uses true overlap cardinalities. For k=1 it is the union bound on valuation-one hits. For each cell the translation n -> n-s is a bijection modulo each p^3. Thus Pr(I=1)=rho=product_{p in C}(1-p^-3), and conditional on I=1 the events counted in K are independent, with probabilities

```
alpha_p = (1/p - 1/p^2) / (1-p^-3)  for p in C,
alpha_p = (1/p - 1/p^2)              otherwise.
```

Let mu=sum alpha_p and e_r be their elementary symmetric sums, with e_0=1. The exact mean of the proposed left side is H^2 rho times sum_{r=0}^k (-1)^r e_r. Since r e_r >= (mu-r+1)e_{r-1}, the e_r are strictly increasing for 1<=r<=mu/2. Pairing e_0-e_1, e_2-e_3, and so on gives a strictly negative mean for every odd k<=mu/2. Some actual target in each band therefore has a strictly negative signed bound at that k. The target may depend on k. The same argument works on any nonempty row, column, or subset fixed before the outer residue tuple is chosen. It does not defeat a row or column chosen after seeing the tuple.

For completeness, mu tends to infinity at least on the scale log log L. For s>1, taking logs of the Euler products for zeta(s) and the alternating odd Dirichlet series for the character modulo 4 gives
`sum_{p=3 mod 4} p^-s = (1/2) log(1/(s-1)) + O(1)`
as s decreases to one. Indeed, integral comparison gives zeta(s)=1/(s-1)+O(1), the alternating series lies between 1-3^-s and 1, and higher powers in the Euler product logs are uniformly bounded by a convergent reciprocal-square sum. These product identities follow by absolute convergence and unique factorization. With s=1+1/sqrt(log X), the tail above X is bounded by the corresponding integer sum, which is o(1) by integral comparison. Hence the inert harmonic sum through X is at least (1/4) log log X-O(1). The harmonic sum of all primes through B is O(log log B), by comparing with e times the prime sum at s=1+1/log B and using the zeta Euler product. Subtracting these and the bounded reciprocal-square correction proves the claim since X grows as a power of L and B is proportional to log L.

The obstruction concerns complete outer screens and hence includes all outer inert primes. The proof does not require or establish a harmonic lower bound for the eligible primes alone. Greedy inner lifts impose exact even valuations individually. The outer signed calculation only counts hits and changes no exponent or valuation.

## Exact complete screen on an infinite subfamily

For sufficiently large N let L_b=log_b(N/2) and take j>=1 maximal with 12*3^(2j)<=L_5. Write A=3^(2j), W=4A, C0=2j+1. Take ell>=1 maximal with C0+4P<=L_3, where P=4*5^(ell-1). For any target in [N,2N] in the progression use the initial X155 exponents c in [C0,C0+3P) and d in [ell,ell+W). Explicitly, take c=0 mod 3 with 3^c=n mod 5^ell, and d=0 mod 4 with 5^d=n-A mod 3^(2j+1). The required power orders are P and 2A, respectively, by binomial lifting. The first order is coprime to 3, and the second discrete logarithm is even since n-A=1 mod 3. These conditions imply c=2 mod 4 and d=0 mod 4. Also n=2 mod 13 and 3^c+5^d=2 mod 13. Both neighbors fit since c+P<C0+4P<=L_3 and d+W<ell+2W<=L_5 for sufficiently large N, using 2W<=2L_5/3 and ell=O(log L_5). All three residuals used for the height check are positive as n is odd. The anchor has exact v_3=2j, has v_5>=ell, and is divisible by 13. Maximality gives A >> L_5 and P >> L_3, so the strongly safe mass 13*A*5^ell is >> (log N)^2.

Take Y=floor(log N/(8 log 2)). Prescribe n=0 mod p for every inert prime 3<p<=Y. These moduli are coprime to 780. The dyadic binomial argument in X155 gives sum_{p<=Y} log p <=4Y log 2, so the combined modulus is at most 780 sqrt(N), and there is a target in [N,2N] satisfying every prescription. At these targets 3^c and 5^d are nonzero squares modulo each p in this range. Their sum cannot vanish because -1 is a nonsquare. Thus v_p=0 there, and the exact even 3-adic valuation completes the screen. The result supplies a subfamily in the prescribed progression. Above Y, odd valuations may still occur.

## Checks and source

As a finite independent check on the local law, exhaustive enumeration modulo 7^3*11^3 after screening both cubes gives counts 366000, 84240, 4620 for K=0,1,2, respectively, at each of the true offsets 3^6+5^4, 3^18+5^4, 3^6+5^40. These match the product counts from local pairs (clean, hit)=(342,42),(1330,110). The finite check is separate from the band argument.

An exact integer check of the subfamily construction at N=10^180 used CRT to select the first target in the band and direct orbit enumeration to recover (j,ell,c,d,P,W)=(1,2,6,24,20,36). It checked positivity of both true neighbors, exact v_3=2, divisibility by the asserted safe divisor, and nondivisibility by all ten prescribed inert primes through Y=74.
