# CORE-X35 — Deterministic selection of a target with full-menu singleton witnesses

Input: [#3864](https://github.com/Samsen879/a303656/pull/3864), which constructs isolated witnesses on a prescribed panel. Here the shifts and the witness primes can be selected after the target is fixed.

## Theorem

For all sufficiently large integers X there exists an integer n in [X,2X) for which at least half of the distinct legal shift values s=3^c+5^d <= n have distinct primes p_s=3 mod 4 satisfying

- v_(p_s)(n-s)=1;
- p_s does not divide n-t for any other distinct legal shift value t<=n.

In particular K=Theta((log n)^2) such witnesses are possible, so log n=o(K log K). One can deterministically find such an n with bit complexity polynomial in log X, using a large fixed exponent. Also, for all but O(X/sqrt(log log X)) targets in this interval, at least 1-O(1/sqrt(log log X)) of the full menu has such witnesses. These statements concern partial covers.

## Exact counts

Write L=log X, W for all distinct shift values <=2X, and S for those <X. All exponents are nonnegative. We have |W|=O(L^2), |W minus S|=O(L) and |S|=Theta(L^2). For the shell bound, one of the two powers lies in [X/2,2X], which gives O(1) choices for its exponent and O(L) for the other. For the lower bound, take 3^c<=X^(1/4) and X^(1/2)<=5^d<=X^(3/4). The 5-power gaps exceed the full width of the 3-power range, and every resulting sum is below X for large X.

Take primes p=3 mod 4 with L^6<p<=Z. For s in S define T_s(n) to be the number of these primes for which v_p(n-s)=1, and put mu=sum_p (p-1)/p^2. The condition at p occupies exactly p-1 residue classes modulo p^2. For distinct p,q the joint condition occupies exactly (p-1)(q-1) residue classes modulo p^2 q^2 by CRT. In an interval of X consecutive integers the count of any one residue class differs from X divided by its modulus by at most 1. Consequently, writing E for the exact interval average,

    E (T_s-mu)^2 <= mu + O(Z^4/X).

Indeed, each joint count divided by X differs from the product of its two local densities by at most pq/X. The diagonal and first-moment errors are bounded using sum_p p <= Z^2 and mu <= Z. This estimate is uniform in s and does not require independence of the conditions over the actual interval.

Let H(n) count triples (p,s,t), with p in the same range, s<t both in W, and p dividing both n-s and n-t. Each such p divides t-s. For each pair there are at most log(2X)/log(L^6) such prime divisors. Each one contributes an interval proportion at most 1/p+1/X. Thus

    E H = O((L^5/log L)(L^(-6)+1/X)) = o(1).

At any n with H(n)=0, a prime counted by T_s hits no other value anywhere in W. This tests even those outer shifts that happen to become legal only after n is chosen. It also includes any shift equal to n in the collision check. For s in S the residual is strictly positive.

## Deterministic construction

Define the nonnegative rational score

    F(n) = H(n) + (1/|S|) sum_(s in S) (T_s(n)-mu)^2/mu^2.

Use a fixed sufficiently large integer A and take Z=floor(L^A). The reciprocal-prime asymptotic in the class 3 mod 4 gives mu=(1/2)log(A/6)+o(1). This is the Mertens formula for the fixed progression, a standard consequence of the prime number theorem in that progression used in #3864. The subtraction of the sum of 1/p^2 is o(1). For implementation the cutoffs can use the integer bit length of X in place of L, with the same estimates. Choose A with (1/2)log(A/6)>4. Then E F<1/3 for all sufficiently large X.

On any subinterval of [X,2X), the mean of F is exactly computable. Expand T_s^2 into its single-prime and two-prime terms and count each residue class by floor differences. For H, enumerate prime-shift pairs of divisibility conditions as above, testing p|(t-s) before counting the single class n=s mod p. Bisect the integer interval, keeping a nonempty half with the smaller mean, breaking ties by choosing the left half. The parent mean is the size-weighted average of the child means. The final singleton interval therefore gives an n with F(n)<1/3. Since H is a nonnegative integer, H(n)=0. Each shift with T_s(n)=0 adds 1/|S| to the score, so more than two thirds of S have a witness. Since W minus S has O(L) values, at least half the entire physical menu has a witness for sufficiently large X. Choose the smallest eligible prime at each covered shift. These primes are all distinct since H(n)=0.

For fixed A all enumerations, including enumerating the relevant primes by trial division and enumerating the residue classes for the two-prime terms, have size polynomial in the bit length of X. The rational arithmetic has polynomial bit complexity too. For example, all terms can be combined using products of the prime-square moduli and the numerator of mu, whose bit lengths are polynomial. This construction does not scan targets or adjoin all chosen prime-square congruences to a single CRT lift.

## Density version

Take Z=floor(exp(sqrt(L))). The same reciprocal-prime estimate gives mu=(1/4+o(1))log L. Now E F=O(1/log L), as Z^4/X=o(1). The proportion with F>(log L)^(-1/2) is O((log L)^(-1/2)) by Markov's inequality. At every other target H=0 and at most a (log L)^(-1/2) fraction of S is missed. The outer shell changes that fraction by at most O(1/L).

The distinction from the prescribed-panel scale in #3864 is the choice of congruences after the target is selected. Each selected prime witnesses one actual residual globally within the physical menu, and each valuation is exactly one. The argument leaves open whether any target has every legal shift obstructed.
