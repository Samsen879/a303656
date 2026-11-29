# Averaging the exact local two-square pair series on exponential boxes

Fix integer bases A,B≥2 and a height constant K. Take each of c,d,c',d'
independently uniform on any nonnegative consecutive integer interval of
length C≥2 (the four starts can differ). Assume |h|≤exp(K C) throughout
the box, where h=A^c+B^d−A^c'−B^d'. Average the exact local pair
series at h≠0, assigning zero contribution to h=0. Then the mean
converges to a constant depending only on A,B, uniformly in these
boxes, with error O_{A,K}((log(2C))^(-1/2)). This is a local-series
statement, NOT a claim about true integer norm-pair correlations.

## Exact local factors

For an inert odd prime p put k=v_p(h). The local bad odd-valuation
event has Haar measure 1/(p+1). The intersection of the two bad events
has common odd depths j<k and, only for odd k, a depth≥k contribution
p^(-k)(p−1)/(p+1). Summing gives (1−p^(-k))/(p+1) in both parities.
The normalized good-pair factor is therefore
(1−p^(-2)) times the sum of p^(-j) for 0≤j≤k. Split-prime factors
are one. At 2 the local norm test is that the odd part is 1 mod 4.
Odd shifts give raw pair measure 1/4: the even endpoint has measure
1/4 and, after its residue is fixed mod 4, the odd endpoint is
accepted on one of the two residue choices. For t=v₂(h)≥1, the
contribution at depths below t−1 is 1/2−2^(-t), depth t−1 gives
none, and depth≥t gives 2^(-t)/4 by rescaling the odd-shift case.
The normalized factor at 2 is thus 1 for odd shifts, 2−3·2^(-t)
for even shifts. See also [Smilansky's local density calculation](https://arxiv.org/abs/1208.2419).

Consequently the full local product is its fixed convergent odd-prime
baseline times the 2-factor and the divisor sum of 1/q over q|h with
only inert prime factors. Include inert prime powers.

## Uniform tail

Split inert-supported q=q0q1 with q0 supported on primes dividing A
and gcd(q1,A)=1. Fix the other three exponents. For q1>1 the possible
c lie in at most one progression of period ord_{q1}(A)≥log(q1+1)/log A.
Hence the fraction is at most the reciprocal order plus 1/C. By
Mertens in the fixed mod-4 arithmetic progression, the sum of 1/q
over inert-supported q≤Y is O(sqrt(log(2Y))). The order-weighted
tail over q1>sqrt(T) is O((log(2T))^(-1/2)), by log-dyadic summation.
The 1/C term only needs q1≤exp(K C) for h≠0, so it is O_K(C^(-1/2)).
For q0>sqrt(T), summability of q0^(-1/2) over this fixed finite
prime support bounds its reciprocal tail by O_A(T^(-1/4)); the
whole q1 average is bounded by the same argument. Multiplying by
the bounded 2-factor preserves the tail. Zero differences have
frequency ≤1/C because at most one c works for the other three.
Excluding identical exponent tuples alone would be insufficient,
as 3+5²=3³+1.

## Computing the limiting mean

Truncate q≤T and replace the 2-factor by 2 when 2^L divides h; the
change in the averaged series is O(2^(-L)) since the entire divisor
mean is bounded. For each q separately, the term is periodic in h
modulo M=q·2^L, not the lcm over all q. Powers of either base modulo
M eventually cycle (including nonunit cases). On any length-C
interval the residue distribution differs from that eventual cycle
by O(M/C) in total variation: at most M transient terms, plus an
incomplete period of length at most M. The four distributions
therefore give the same error order termwise. The summed error is
O(T·2^L·sqrt(log(2T))/C); excluding actual h=0 costs at most
O(sqrt(log(2T))/C) in that truncated expression. For fixed cutoffs
this gives an exact rational mean after factoring out the odd-prime
baseline. The uniform tails make those means Cauchy. Taking
T≈C^(1/4) and 2^L≈C^(1/4) gives the asserted rate, since the tails
dominate the period error. No independence across moduli is used.

Run `python replay.py` for literal prime power factor checks and
two differently based (3/5 and 7/13) exact periodic replays. The
same positive local series at shift 42 accompanies a true pair at
target 58 and a failed pair at 55; the local product is not a
target-wise decision rule.
