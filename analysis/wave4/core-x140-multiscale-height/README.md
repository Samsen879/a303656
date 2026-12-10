# CORE-X140 | Multiscale height bounds for witness covers

Fix the physical square of [X132](https://github.com/Samsen879/a303656/pull/3950), with side K and all residuals at least n/2. Put S(c,d)=3^c+5^d. A hole at cutoff T has no witness at 3 and has no exact odd inert valuation with certifying power at most T. All hole counts refer to the prescribed target n.

## An exact integer inequality

For a candidate witness cover, let E_p be the maximum assigned valuation at p. The least preserving step is H=product p^(E_p+1), by X132's exact lifting argument. For every integer cutoff T >= 3 write N(T) for the number of assigned primes with p^E_p > T. Each hole at T is assigned to one of these primes other than 3.

For each cutoff, partition the square into blocks, with m_b holes in block b. Give each block an integer capacity C_b for roots of any p^e > T, p other than 3 or 5. Then
```
A(T) = max(max_b ceil(m_b/C_b), ceil(sum_b m_b / sum_b C_b))
N(T) >= A(T).
```
The local bounds alone imply the total bound for a single partition. With several partitions, take the maximum; local bounds can also be applied on selected subwindows. With uniform h the global bound recovers X132.

Here is a heterogeneous capacity rule. In a block normalize the power coordinates to x=3^(c-c0), y=5^(d-d0). Take D_b to be the largest absolute nonzero difference in either coordinate among pairs of holes that share the other coordinate, or the largest absolute determinant of rows (1,x,y) among triples of holes, whichever is greater. Use zero for an empty maximum. If D_b <= T, then any p^e > T forces all determinants and coordinate differences of the relevant roots to vanish over the integers. Consequently the capacity is at most the largest intersection of the hole set with a line of finite nonzero slope, with capacity one for a singleton and empty blocks discarded. One may bound this by B(maximum exponent span) from X132. This test uses the actual normalized differences and determinants of surviving cells. For any block where the test fails, the hole count itself is a safe capacity. The proof applies at the smallest exponent assigned to that prime on the holes of the block, so changing valuations within a block causes no loss of validity.

For cutoffs T_1<...<T_r put a_j=max_{k>=j} A(T_k), and put a_(r+1)=0. Then
```
H >= product_{j=1}^r (T_j+1)^(a_j-a_(j+1)).
```
Indeed N(T_j) >= a_j by monotonicity. Sort the powers p^E_p in decreasing order. Powers at positions a_(j+1)+1 through a_j are integers at least T_j+1. The estimate even bounds the product of the maximum certifying powers, before multiplication by the radical. This is the sharp order-statistic product bound in the relaxation to arbitrary positive integer values with the given tail lower bounds, attained by taking exactly a_j-a_(j+1) copies of T_j+1 for each j. Distinct prime bases and exact digit constraints may strengthen it. The estimate dominates every single-cutoff test from the same capacities. For example, with a_1=3, a_2=1, T_1=6, T_2=16, it gives 833, versus max(343,17) from the separate tests.

## Joint parameter choice for the uniform square blocks

For h tending to infinity with h=o(K), take T=2*15^h and t=ceil(K/(h+1))^2. Dropping the ceiling in X132 and writing M=M(T) gives a lower bound on log H/log n asymptotic to
```
(log 15 / log 5) M h^3 / (K^3 B(h)).
```
The discarded ceiling adds at most O(h/K) to the normalized bound. Thus for M >= K^2/f(K), it is sufficient that h^3/(K B(h) f(K)) have lower limit greater than log 5/log 15. This gives the critical cube-root scale with a slowly varying correction. For fixed positive survivor density one may take h=ceil(K^(1/3) log K). For the subproportion M >= K^2/(log K)^alpha with fixed alpha >= 0, any h=ceil(K^(1/3)(log K)^beta) with 3 beta > alpha suffices, using B(h)=O(1+log* h). More generally h=ceil(K^(1/3+epsilon)) works with M >= K^(2-eta) for fixed 0<=eta<3 epsilon and 0<epsilon<2/3. In each case the lower bound for M must hold at the cutoff produced by the proposed h. These are conditional exclusions of covers whose step satisfies H<=n. The positive-proportion hypothesis is false uniformly at the X134 cutoff, and its proof also applies at the smaller cutoffs here since its palette only uses primes up to sqrt(K).

## Least representatives at the optimized cutoff

There are singleton high-witness windows even for h=ceil(K^(1/3) log K), with a least representative below H. More generally take integer h with log K=o(h) and h=o(K). Let X=4*5^(K-1), T=2*15^h and fix any progression n=a mod Q. For all sufficiently large K there are targets n in [X,5X) on the progression with a square window of size s^2=Theta(K/h), all of whose assigned witnesses are exact valuation one at distinct inert primes p>T. Each assigned prime divides just one residual in the entire physical square.

To prove this, adapt [X138](https://github.com/Samsen879/a303656/pull/3956) at the high cutoff. Discard primes dividing Q or the nonzero full-square product of sum differences. There are O_Q(K^5) excluded primes by the log-size bound for that product. The Mertens estimate in X134 gives a reciprocal sum at least 1 for inert primes in (T,T^A] for a sufficiently large absolute constant A. There are at least T such primes prior to exclusions. Hence there are more than enough remaining primes with log p between log T and A log T, both of order h. Take distinct primes until their product P first reaches X^(2/3) at a square count s^2. Then s^2=Theta(K/h), and the last batch adds at most O(sh)=o(K) to log P, giving P<=X^(3/4) eventually.

Use the window L<=c,d<L+s for L=2+floor(log_3 K). Its sums are unique in the full square by X138's gap argument: a duplicate would force the smaller c exponent below L by the 3-adic valuation of a 5-power gap. The smaller d exponent must then belong to the window, yet its 5-adic valuation bound from the corresponding 3-power gap forces it below L. Apply CRT modulo QP, assigning one prime to each window cell and requiring n=S mod p. There are N=4X/(QP)+O(1) candidate indices in the interval. One residue class of indices modulo p is forbidden for each assigned prime, since the progression step QP has valuation one at p. The total excluded is at most N sum 1/p+s^2=o(N). Every surviving n has exact valuation one at the assigned cell. The exclusions from the difference product give the singleton property. The least preserving step for the window is H=P^2>5X. The first-power product P itself is less than n. The residuals of the window all lie in [n-2*5^(L+s),n), of length exp(O(log K+sqrt(K/h))).

An exact fixed control with h=2 and T=450 uses n=30884900382, K=15 and P=55246131289. The window consists of (c,d) in {3,4}^2. In lexicographic order, the assigned primes are 467, 479, 503, 491 and the residuals modulo their prime squares are 8406, 76161, 91546, 12766. Trial division and direct evaluation on the 225 cells verify primality, exact valuation one and singleton occupancy. Here n<P<H. This finite control independently exercises the high-witness and least-representative assertions on a fixed target.

The least-representative construction handles only a window. The multiscale inequality supplies necessary compression if its product exceeds n. It neither excludes a complete cover at n<H nor establishes one. A303656 remains unresolved.
