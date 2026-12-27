# CORE-X37 · Absolute holes after a CRT stage with many lifts

This extends [#3866](https://github.com/Samsen879/a303656/pull/3866). Use natural logarithms. Fix 0 < δ ≤ 1. For an integer X tending to infinity put L = log X and Z = floor(exp(δL / (1000 log L))). The witness pool P consists of the primes p ≡ 3 mod 4 in (L^6, Z]. The outer target interval is [X, 2X), and W is the set of distinct shifts 3^c + 5^d ≤ 2X with c,d nonnegative integers.

## Theorem

Let I be the integers in any subinterval of [X, 2X) satisfying n ≡ a mod M, where M is a positive integer. Put N = |I| and suppose N ≥ X^δ. Let S be any fixed subset of W ∩ [2,X) with m elements such that every s in S avoids a modulo each prime in P dividing M. Put

    ρ = product over p in P, p not dividing M, of (1 − 1/p).

Then ρ ≍_δ (log L)/sqrt(L). With at most the following proportion of exceptions in I,

    O(1/(mρ) + L^(-5)),

each target has at least mρ/2 distinct legal shifts from S whose residuals are positive and have no divisor in P. In particular these shifts have no odd-valuation witness in P, even when the witnesses are chosen after inspecting the target and its entire menu.

If the pool primes dividing M hit only O(L/log L) distinct shifts below X, one may take m ≍ L². The conclusion then leaves ≫_δ L^(3/2) log L holes at all but O_δ(1/(L^(3/2) log L)) of the actual lifts in every such CRT progression. This applies, in particular, to a CRT stage whose pool primes are each private modulo p on W.

## Proof

For a half-open interval [U,V) inside [X,2X), the lift parameter j in n = a+Mj runs through consecutive integers from ceil((U−a)/M) through ceil((V−a)/M)−1. Thus N ≤ 1+X/M, so M ≤ X/(X^δ−1) and log M = O(L). The number of primes from P dividing M is O(L/log L). Their deletion changes the product over P by a factor 1+O(L^(-5)/log L). The reciprocal-prime formula in the class 3 mod 4 used in #3866, with the convergent correction from sum 1/p², gives ρ ≍ sqrt(log(L^6)/log Z) ≍_δ (log L)/sqrt(L).

Take T to be a set of one or two distinct elements of S. For each p in P with p not dividing M, let ν_p be the number of residues of T modulo p. The event that p divides at least one n−s, s in T, occupies ν_p residue classes of j modulo p because M is invertible modulo p. For an intersection indexed by a set D of these primes, CRT gives exactly product(ν_p : p in D) residue classes of j modulo product(D). The count on the consecutive interval of j differs from N product(ν_p/p : p in D) by at most product(ν_p : p in D). This accounts for both endpoints regardless of the location of the least nonnegative lift.

Use successive Bonferroni truncations at k = floor(100 log L) and k+1. Their cumulative counting error divided by N is at most (k+2)(2Z)^(k+1)/N = O_δ(X^(−δ/2)) for sufficiently large X. For the independent residue model with the same local probabilities, the gap between these truncations is at most λ^(k+1)/(k+1)!, where λ = sum ν_p/p ≤ 2 log L for sufficiently large X by the same reciprocal-prime formula. The gap is O(L^(-20)) by (eλ/(k+1))^(k+1). Therefore the exact probability on I that all T residuals avoid P equals

    product(1 − ν_p/p : p in P, p not dividing M) + O_δ(L^(-20)).

The omitted primes cannot hit T, by definition of S.

For a singleton this gives ρ+O_δ(L^(-20)). For a pair {s,t}, the ratio of the displayed product to ρ² has logarithm O(L^(-5)). Indeed the factors with p not dividing s−t contribute O(sum_{p>L^6} p^(-2)) = O(L^(-6)), while the factors with p dividing s−t contribute O(sum_{p>L^6, p|s−t} 1/p) = O(L^(-5)/log L). The latter uses 0 < |s−t| < X and hence at most L/log(L^6) prime divisors exceeding L^6. In particular the proof uses the actual pair differences and does not postulate independence of the two shifts.

Let H count shifts of S avoiding P. The first and second moments just proved give

    E H = m(ρ + O_δ(L^(-20))),
    Var H ≪_δ mρ + m²ρ² L^(-5).

Here the additive O_δ(L^(-20)) error for each pair is absorbed using the estimate for ρ. Chebyshev gives the stated exception bound. Every shift counted satisfies s<X≤n, so zero is excluded and each exponent pair giving that shift is legal. For the corollary, W ∩ [2,X) has Θ(L²) distinct values by the separated-power rectangle in #3866. Removing O(L/log L) values preserves this order.

The bounds apply separately to every fixed CRT stage and every fixed subinterval of the indicated size. They do not give an exclusion for a lift chosen from the exceptional set, or for a stage with only a few lifts. Primes outside P are also unrestricted. The lower bound concerns missing witnesses, not two-square representations.

## Preserving selected private witnesses at a seed

Suppose n₀ in [X,2X) has distinct selected witness primes p_s > L^6 on K distinct shifts, with v_{p_s}(n₀−s)=1. If n in the same interval keeps the same prime on each of k selected shifts, even without requiring the valuation to stay one, then

    product of the k selected primes divides n−n₀.

Consequently k ≥ ceil(L/(6 log L)) forces n=n₀. The product exceeds X, while any two integers in the interval differ by less than X. This argument allows every nonzero digit modulo p_s² and does not charge a prime-square CRT modulus. In particular a seed from #3866 with Θ(L²) selected private witnesses cannot be moved within the interval while retaining more than an O(1/(L log L)) fraction of those assignments. A procedure keeping most shifts covered by changing their assigned primes is outside this obstruction.

The direct preserving lift is thus immobile, and stages with polynomially many lifts and moduli formed from private pool primes have an absolute hole count on almost every lift. A full-menu counterexample would still need exact witnesses for every remaining legal shift at one target.
