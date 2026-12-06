# Simultaneous divisor and spacing bound across many original state 191 gaps

Keep state 191 signed (222241,1), original j=1 and both roles, with
the exact physical endpoints, reduced stock and quotient of
[#3271](https://github.com/Samsen879/a303656/pull/3271). This excludes
the common odd high multiplier c=169,171,175, distinct large
p+1 labels, gap J>=3 and common smooth cofactor s with 34s>S_c.
The original 3-adic phase is independent of this gap parameter.

Set w=16416c, h=w/2, r=sJ, and t the midpoint of the two
original p-1 labels. Thus p=1+w(t-r), q=1+w(t+r), and
n_t=1+h*t. The two halves (p+1)/2,(q+1)/2 are n_t∓hr,
both odd. As gcd(n_t,h)=1, their gcd equals gcd(n_t,r).
With distinct unique large primes their gcd is exactly the common
smooth part s. Hence gcd(J,n_t/s)=1. Also the two different prime
order labels t∓r force gcd(J,t)=1. Neither condition by itself
replaces actual stock membership or the literal quotient.

Use p0=1+w*266663 and S_c=floor((floor(U/p0)-p0)/(2w)).
The exact native height gives

    L <= (1+w*t)^2-w^2*r^2 <= U,
    1 <= r <= min(S_c,t-266663).

This is a closed interval for r at each t. The opposite roles
p,q ≡ (8,9) or (9,8) mod 17 force 1+wt=0 mod 17. For the role
b of p, r≡1-t mod 2 and 2wr≡17-2b mod 17. Join this to r≡0
mod s. Since s is coprime to 34 in the native roles, the resulting
CRT step is 34s. In the stated high-s sector there can be at
most one r in the whole true height interval, for each t,s,b.
Dividing this r by s recovers the actual J without enumerating
any J's. At smaller s a Möbius sum over the radical of t*n_t/s
can instead count the remaining coprime lifts by CRT intersection
with these same closed endpoints; no low-s exclusion is claimed.

Midpoint integers form a step-17h progression. For each prime
coprime to the step, the verifier solves the unique progression
index modulo that prime and strips every power of it. Primes
dividing the step divide no midpoint integer here. This gives
all smooth divisors s, from 605 complete exact factorizations.
For the retained physical candidates, pq=1 modulo s, so the two
original square differences must pass their exact fixed tests.

|c|midpoints|minimum s from 34s>S_c|true-height J>=3 projections|fixed-square survivors|after coprimality, roles 8/9|
|---:|---:|---:|---:|---:|---:|
|169|219|588|65|15|5/5|
|171|204|483|71|17|5/7|
|175|182|284|30|5|2/3|

The two products of all 37 square-compatible height projections
are separately coprime to the actual reduced M33, before either
extra order coprimality test. This excludes the whole stated
sector. The 27 doubly coprime projections independently fail
the original small-prime masks. Neither count retires the whole
signed key; lower common s and other multiplier branches remain.

As in [#3271](https://github.com/Samsen879/a303656/pull/3271),
place the three exact pinned source records and #3255 replay.mjs
under the alias shared-replay.mjs alongside this package.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    node emit_axes.mjs | python3 -I -B replay.py | cmp ROOT_REPLAY.txt -
