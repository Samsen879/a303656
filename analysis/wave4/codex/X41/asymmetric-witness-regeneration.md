# CORE-X41 · Regenerating large odd inert witnesses on an asymmetric family

For every sufficiently large odd integer U there is an explicit target n with
log n = Θ(U) such that both full exponent axes are blocked and at least
11/16 − O(log U/U) of the legal exponent pairs are blocked. On at least
1/16 − O(log U/U) of the legal pairs, every odd-valuation inert witness
exceeds U, and at least one exists. Here an inert prime is a prime p ≡ 3
(mod 4), and a pair is blocked if its positive residual has such a prime
to odd valuation. Counts are of exponent pairs.

## Construction and height

Let P be the product of the primes 7 ≤ p ≤ U with p ≡ 3 (mod 4).
Choose the unique A in [0,12P) such that

    A ≡ 8 (mod 12)
    A ≡ −(3^U)^(-1) (mod P).

The second condition is vacuous for P=1. These moduli are coprime.
Put n=1+A·3^U. Thus A≥8, v_3(A)=0, v_3(A−1)=0, n≡1 (mod 4),
and P divides n. The bound log P=O(U) is elementary: for every m≥1,
the product of the primes in (m,2m] divides the central binomial
coefficient binom(2m,m)≤4^m. Sum over successive power-of-two intervals
up to the first power of two at least U. Consequently
8·3^U<n<1+12P·3^U, proving the height claim.

## Exact valuations on the physical menu

Write R=n−3^c−5^d. Every legal residual is positive since n is odd
and both powers are odd. For every even c, R≡3 (mod 4), so there is an
odd-valuation inert prime. This also covers the whole c=0 axis.

For d=0 and odd c≠U, the two terms A·3^U and 3^c have unequal
3-adic valuations, so v_3(R)=min(U,c), which is odd. When c=U,
v_3(R)=U since A−1 is a 3-adic unit. This covers the whole d=0 axis
up to its actual last legal exponent.

For d=2j>0 put t=1+v_3(j). Then v_3(5^d−1)=t. Indeed
25−1=24 has valuation one. If x≡1 (mod 3), cubing increases
v_3(x−1) by one since x²+x+1 has valuation one, while raising
to a positive exponent coprime to 3 preserves the valuation
by the geometric sum. Every legal d is O(U), hence t<U for
all sufficiently large U. Thus for c≠t,

    v_3(R)=min(c,t).

If c and t are both odd, this gives an odd witness in addition
to the even-c rows already blocked.

If c and t are both even, c≠t, then v_3(R) is even.
For every p|P, the congruence p|R would imply that the sum of the
two nonzero squares (3^(c/2))² and (5^(d/2))² vanishes modulo p.
This is impossible because −1 is a quadratic nonresidue modulo p.
Meanwhile R≡3 (mod 4), so factoring the positive integer R must
give an inert prime to odd valuation. All such primes exceed U.
For any fixed even c and positive even d with even t≠c, this
witness exists for every sufficiently large odd U, and the witnesses
over those targets cannot be chosen from a fixed finite prime pool.

## Counting and boundary control

Set C=floor(log_3 n), D=floor(log_5 n). Both are Θ(U).
The legal menu lies in [0,C]×[0,D] and contains the rectangle
with respective endpoints floor(log_3(n/2)), floor(log_5(n/2)).
Each side endpoint drops by at most one, so the two physical
boundaries change rectangle counts by O(U). Positivity, the axis
claims and the valuation rules hold directly on the actual menu,
including pairs outside the inner rectangle.

Among 1≤j≤floor(D/2), the numbers with v_3(j) even and odd
respectively have counts 3D/8+O(log D) and D/8+O(log D).
Indeed the count with v_3(j)=k is the difference between the
floors after division by 3^k and 3^(k+1); summing the even and
odd geometric series gives the densities 3/4 and 1/4 in j.
Discarding the one possible tie c=t per d removes at most O(U)
pairs. Thus odd c with odd t adds 3/16−O(log U/U) to the
even-c half, and even c with even t supplies the stated
1/16−O(log U/U) family requiring a large witness.

## Scope relative to #3868

The construction changes the target and guarantees an exact
odd-valuation witness on the specified growing subsets. It makes
no assignment of witnesses to individual shifts in its CRT
conditions. In the even-even subset, those conditions exclude
the small primes and an independent mod-4 identity forces an
odd-valuation prime outside the exclusion range.

The construction applies to its own sequence of targets.
It does not move an arbitrary #3868 seed, guarantee avoidance
of the much higher #3868 pool, or certify the remaining legal
pairs (in particular the positive odd-d, odd-c interior).
