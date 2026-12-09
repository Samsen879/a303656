# CORE-X66 — Fixed-power witness bounds in the original mixed lift

Use the physical interval, survivor grid and one fixed allowed assignment of [#3883](https://github.com/Samsen879/a303656/pull/3883), as in [#3892](https://github.com/Samsen879/a303656/pull/3892). Let X be the upper target endpoint, H = log X, I the target interval, W its length, M the modulus and n0 its assigned residue. Then W is comparable to X^beta, M = H^O(1), and K = W/M + O(1) is the number of lifts. For every interior survivor shift s, throughout I one has

    X/10 < n-s <= X,     gcd(n-s,M)=1

at the assigned lifts for all sufficiently large X. Indeed the rectangle bound in #3883 is (1-1/3-23/50)T, and X/T tends to 1. We may count distinct surviving shifts or count rows with multiplicity. The estimates below apply in either interpretation.

## Fixed-power band and prescribed order divisors

Fix 0 <= b < a < beta and eta >= 0 with a+eta < beta. Let m <= X^eta be a positive integer coprime to M. For each survivor shift s, the fraction of assigned lifts for which n-s has a prime divisor p in [X^(1-a), X^(1-b)] satisfying p = 1 modulo m is at most

    C_{beta,a,eta} ((a-b) + 1/H) / phi(m).

The same bound therefore holds for odd inert witnesses in the band. If a < 1/2 then every counted prime divisor has valuation exactly one. The case m=1 is the unrestricted band. In particular the one-row estimate works on a fixed-power intermediate band and has no growing log-log loss.

Write u = (n-s)/p. Necessarily

    X^b/10 < u <= X^a,     gcd(u,M)=1.

For a fixed u, the prime p lies in the interval (I-s)/u of length W/u, in the single reduced class specified by

    p = (n0-s) u^(-1) modulo M,     p = 1 modulo m.

The class is reduced modulo Mm. Moreover W/(uMm) >= X^(beta-a-eta+o(1)), uniformly in the stated range. The upper-bound sieve in #3892 specialized to this single progression gives

    # p <= C W / (u phi(M) phi(m) H).

Here are details retaining the modulus factor. Set delta=beta-a-eta and z=X^(delta/20). In the progression parameter, each prime ell<=z with ell not dividing Mm gives one forbidden class. Every desired p exceeds z. The Selberg bound from #3892 gives O((W/(uMm)+2)/G(z)+z^6). Its denominator is bounded below by a constant times the Euler product over ell<=z^epsilon, ell not dividing Mm, of (1-1/ell)^(-1), by the same expectation argument with k=1 and fixed small epsilon. By Mertens this product is at least c H phi(Mm)/(Mm). The z^6 error is absorbed because z^6=X^(3 delta/10) whereas W/(uMm)>=X^(delta+o(1)). This proves the bound with phi(Mm)=phi(M)phi(m).

To sum it, the coprimality in the cofactor condition is crucial. For real t>=1, inclusion-exclusion gives

    #{1<=u<=t : gcd(u,M)=1} = t phi(M)/M + O(2^omega(M)).

For b>0 fixed, partial summation over (X^b/10,X^a] gives a reciprocal sum bounded by

    (phi(M)/M) ((a-b)H + log 10) + O(2^omega(M) X^(-b)).

The error is o(phi(M)/M) since M is polylogarithmic. For the endpoint b=0, a direct upper bound suffices. Every u<=X^a coprime to M has prime divisors <=X^a outside M, and for fixed a>0 all prime divisors of M are <=X^a for sufficiently large X. The Euler product thus bounds the reciprocal sum by O((phi(M)/M) aH). Both estimates give the claimed lift fraction after division by K. For b>0 the starting height must be sufficiently large for that fixed b. The multiplicative constant can be taken independent of b.

## Implications at actual lifts

For m=1 and 0<a<=min(beta/4,1/4), take eta=0. The constants can be chosen uniformly in a by using z=X^(beta/40). For any fixed small a>0 the average fraction of survivor shifts at a lift with a prime >=X^(1-a) is O_beta(a). Consequently outside an O_beta(sqrt(a)) fraction of lifts, at most sqrt(a) of the survivor shifts have any prime in that entire range. This is a fixed-power cutoff on most rows at the same lift. One can also take a=1/log H in the b=0 argument: all modulus prime factors are still below X^a and the Markov conclusion tends to one in both proportions. This latter cutoff is X/exp(H/log H), below X/exp(H^theta) for every fixed theta<1.

There is a stronger statement for prescribed divisors of witness orders. For any set of moduli in the allowed range, the fraction of lifts with even one survivor shift witnessing any of these congruences is at most

    O_{beta,a,eta}(H^2 ((a-b)+1/H) sum_m 1/phi(m)).

This follows by the union bound since there are O(H^2) rows. For example fix eta>0 with a+eta<beta and, before choosing the lift, prescribe one prime m between H^3 and 2H^3. Almost every assigned lift then has no prime anywhere on the survivor grid in the fixed-power band whose order for any multiplicative base modulo that prime is divisible by m. This follows because every multiplicative order modulo p divides p-1. The same conclusion applies if a proposed cover requires a particular common order divisible by m.

## Limit of this argument

The unrestricted cofactor sum is of order H when the band has fixed positive logarithmic width. More precisely, for 0<b<a the displayed partial summation gives the matching main term for that sum, irrespective of whether the quotients are prime. Its H factor cancels the prime sieve saving. For k simultaneous quotients, the product Euler estimate in #3892 has the same power H^k for an unrestricted polynomial cutoff, and the tuple-wise error budget there also scales with the number of tuples (up to X^(ak) for cofactors bounded by X^a). A prescribed order divisor buys a separate 1/phi(m) saving but the proof has no mechanism forcing such a divisor on witnesses at a given lift. An order selected after observing the prime is outside the prescribed-modulus conclusion unless covered by its explicit reciprocal sum bound.

The conclusions concern large factors at positive interior residuals. Medium and smaller odd inert valuations can still obstruct those residuals. The full menu and the absence of zero in this odd-target progression are as in #3883. No exact norm or full-menu counterexample follows.
