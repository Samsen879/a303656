# A complete j=1 squarefree-kernel subfamily in native state 191

Use the exact equal odd c and equal smooth s, distinct large
p+1 labels, fixed original j=1 signed (222241,1) state 191
of [#3261](https://github.com/Samsen879/a303656/pull/3261).
We impose gap parameter j=1 from
that result, restricting to the upper s band which forces it to be
one; the original 3-adic chart itself remains unchanged.
The result excludes this full subfamily with c>=160 and squarefree
kernel of s dividing the fixed product 5*7*13*41*47*67*71.

Set d=16416, p0=1+d*c*266663 and
Sc=floor((floor(U/p0)-p0)/(2*d*c)). If floor(Sc/2)<s<=Sc,
the gap is q-p=2*d*c*s. Write s=K*t^2, K squarefree and t odd
since (p+1)/2 is odd. For each permitted K, and each first-factor
role r=8,9 modulo 17, solve

    2*d*c*K*t^2 = 17-2*r (mod 17).

The r condition is necessary for the other factor to occupy the
opposite role. Taking each mod-17 root and imposing odd parity
gives one mod-34 t interval. This enumerates the entire specified
kernel subfamily without enumerating any large label interval.

Next gcd(s,d*c)=1 is necessary, and p,q=-1 modulo s, so pq=1
modulo each prime divisor of s. The two original square differences
therefore reduce to the authentic sigma/sigma+52A minus the same
cleared square at pq=1. Requiring both to be squares at every
such prime gives a necessary screen, not a witness assertion.

For the surviving t's the exact congruences of p are

    p=1+d*c (mod 2*d*c), p=-1 (mod 2*s), p=r (mod 17).

An integer-square-root inversion of L<=p(p+2*d*c*s)<=U plus
p>=p0 gives its genuine closed interval. The CRT first lift
is compared to the right endpoint, without relaxation of either cut.
Of 50 candidate squarefree kernels in the global cap, there are
17 role addresses, 8 coprime, 6 compatible with both necessary square
characters, and zero first CRT lifts inside the exact physical cut.
The replay checks all six endpoint pairs and CRT values individually.

An out-of-kernel adverse at c=171,s=9697 does have a projection
inside both physical cuts with the original signed role. Its q is
composite, the companion order label is 7*41411, gcd with the actual
stock is 1, and the literal quotient does not exist. This tests
the interval extraction without implying a stock or square witness.
The rest of state 191 remains open.

Place the three original pinned source files in the replay directory
as specified in [#3255](https://github.com/Samsen879/a303656/pull/3255);
also place that draft's exact replay.mjs under the name
shared-replay.mjs. Its bytes are pinned before executing the
bounded extension.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    node replay.mjs | cmp ROOT_REPLAY.txt -
