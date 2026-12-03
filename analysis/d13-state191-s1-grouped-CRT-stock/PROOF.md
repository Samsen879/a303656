# Grouped CRT stock closure for the original state 191 s=1 sector

Retain the original signed chart, physical product cuts, exact
quotient and both physical roles of [#3275](https://github.com/Samsen879/a303656/pull/3275).
This proves the complementary common smooth cofactor s=1 branch
for gap J>=3, high common odd multiplier c=169,171,175, and
distinct large labels with no reuse. Original 3-adic phase j=1
is not the gap parameter J. No whole signed key is retired.

For w=16416c and n=1+w*t/2 the actual labels and candidates are

    ell_p=t-J, ell_q=t+J, p=1+w*ell_p, q=1+w*ell_q.

At each original midpoint t impose the closed J bounds from
L<= (1+wt)^2-w^2 J^2<=U and ell_p>=266663. The original parity
and physical roles give one class mod 34 per role. At primes
3,11,23,37,61 drop local addresses where either large order label
or a proposed p or q vanishes. A genuine pair of prime factors
and prime orders is far above these primes, so this is necessary.
At the latter four primes retain both genuine cleared square
tests with the original signed source constants.

A left mask on 34*3*11*23, or independently 34*37*61, has
period larger than the entire original J interval. Each accepted
left class admits at most one candidate; apply the complementary
masks and gcd(J,t*n)=1 to that candidate. Both groupings produce
the exact same 772 height projections. The grouping is not
equivalent to imposing only separate mean densities.

For a second simultaneous count, apply Möbius inversion to the
radical of t*n on the original mod-34 class, joining each divisor
condition by CRT and counting inclusive endpoints. Primes 2
and 17 divide no eligible J when they divide t*n, by the role
and parity restrictions. This independently reproduces
427,442 original J addresses and 323,175 coprime ones. The
frozen t=274265, c=175 counts are 223/224 and 168/169 before
imposing J>=3; that cutoff removes the role-9 address J=2.

| c | original addresses | Möbius coprime | CRT and coprime | both order labels prime, roles 8/9 |
|---:|---:|---:|---:|---:|
|169|192078|143916|345|11/26|
|171|153308|114196|262|17/18|
|175|82056|65063|165|11/6|

The 772 projected left and right stock products are separately
coprime to the actual reduced M33, and this also holds after
testing exact order primality, with 89 remaining projections.
A genuine allocation would require both factors to divide
that stock, a contradiction. This is an exact stock exclusion
on the stated branch, not a distribution conjecture.

A genuine pair of projected primes in role (8,9) has actual
prime order labels, two distinct large plus labels, s=1 and
no reuse. It passes the original small masks but both exact
stock/quotient tests fail, as do actual large-label square
reads. The (9,8) adverse shows that both order labels may be
prime even when the ordinary factor candidates are composite.

As in [#3271](https://github.com/Samsen879/a303656/pull/3271),
place the three exact pinned native records and #3255 replay.mjs
under the alias shared-replay.mjs alongside the delta.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    node emit_axes.mjs | python3 -I -B replay.py | cmp ROOT_REPLAY.txt -
