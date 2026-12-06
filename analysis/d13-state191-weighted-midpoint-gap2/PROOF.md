# Weighted midpoint extraction for unequal smooth cofactors

Retain the original signed state 191 (222241,1), receiver 1694572635,
original 3-adic phase j=1, both physical roles, and both exact closed
product bounds of [#3268](https://github.com/Samsen879/a303656/pull/3268).
The normalized p-1 multipliers on both sides are the same odd c>=160.
Write the p+1 smooth cofactors as s*a and s*b with gcd(a,b)=1 and
large prime labels lambda_p,lambda_q. Equality of a and b is not
required; the large labels in this sector are assumed distinct and
not reused from the other p-1 order.

Put w=16416c and h=w/2. Since s divides both (p+1)/2 and (q+1)/2,
and gcd(s,w)=1, the two odd order labels differ by 2*s*J for some
positive integer J. At t=(ell_p+ell_q)/2 we obtain the exact identities

    n_t=1+h*t, s | n_t,
    p=1+w(t-s*J), q=1+w(t+s*J),
    a*lambda_p=n_t/s-h*J, b*lambda_q=n_t/s+h*J.

Thus one factors the midpoint integer, then the two shifted
quantities, instead of scanning the large labels. In the unequal
case the labels need not be ordered the same way as p and q.
The #3268 J=1 stock products were taken before using primality of
the shifted quantities, so already rule out every ratio there.
That prior out-of-kernel projection is recovered at an even
midpoint and is not misclassified into this J=2 certificate.

## Complete scoped J=2 calculation

Here t is odd because the order labels are odd and s is odd.
The original roles force 1+w*t=0 mod 17, hence only one class mod 34.
For p0=1+w*266663 and cap=floor((floor(U/p0)-p0)/(2wJ)), retain
only the t bounds from (1+w*t)^2-(wJs)^2=pq, 1<=s<=cap,
L<=pq<=U, and the exact original order floor. The original common
multiplier screen restricts c to 169,171,175. Each t needs only a
short exact factorization. Using s|n_t, retain the smooth divisors
and both original square conditions at pq=1 modulo s.

|c|midpoints|role divisors|fixed-square survivors|in height (8,9)/(9,8)|original small-mask survivors|
|---:|---:|---:|---:|---:|---:|
|169|110|45|25|18/2|0|
|171|102|45|25|2/19|0|
|175|91|105|95|4/86|2|

The 131 in-height projections cover both physical orientations.
For 89 the shifted quantities really split into unequal coprime
smooth ratios and distinct large labels, with both original
numeric nonreuse tests. The two surviving original small-mask
projections have ratios 5711:10307 and 719:9396263. Each fails a
large-label square test and its smaller p-1 label is divisible by 3.
Neither is a genuine pair. The decisive exclusion does not rely on
that last interpretation: the two products of all 131 projected
factors, separately for p and q, are both coprime to the exact M33
stock. Any genuine allocation would contradict these exact gcds.

No result is claimed for J>=3, smaller multipliers, other signed
keys, or the full conjecture.

## Replay

As in [#3268](https://github.com/Samsen879/a303656/pull/3268), use
the three exact archived files and the pinned #3255 shared-replay.mjs
alias. The emitter authenticates the native axes and emits only
the exact integer inputs for the independently replayed certificate.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    node emit_axes.mjs | python3 -I -B replay.py | cmp ROOT_REPLAY.txt -
