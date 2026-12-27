# CORE-X12 — Split-prime contraction with adaptive exponents

Base: wave4/integration at 9c69fcd8a0f6f9f1526a9056943cc17cf2435bdd.
This is an unconditional contraction of a sufficient family of norm tests. It does not close induction on A303656.

## Theorem

For every integer n >= 4*3^15, let k >= 1 be maximal with
4*3^(16*17^(k-1)-1) <= n. Set Q=17^k and E=16*17^(k-1).
Let D be the greatest d >= 0 with 4*5^d <= n. Form the set T(n) of
(n-3^c-5^d)/Q for 0 <= d <= D and odd 1 <= c < E with
3^c+5^d == n (mod Q).

The set is nonempty. Every m in it satisfies
n/(2Q) <= m < n/Q < 16*n/(1+log_3(n/4)).
If h is the least integer >= 1 with 4*5^(h-1) >= E, then
|T(n)| >= max(1,floor((D-h+1)/16)).
For n == 21 or 45 (mod 60), every m in T(n) is coprime to 30.

If any m in T(n) is a Gaussian norm, n has an original witness.
Conversely, for each retained (c,d) separately, its residual is
a Gaussian norm if and only if its quotient m is a Gaussian norm.

## Proof

Modulo 17 the odd powers of 3 form A={3,5,6,7,10,11,12,14}.
For residues 0 through 16, an admissible d in {0,1,2,3} is respectively
1,2,1,2,0,2,0,0,0,3,1,0,0,0,2,0,1, as verified by subtracting 5^d
and checking membership in A.

The order of 3 modulo 17 is 16 and 3^16 == 171 (mod 289).
If 3^(16*17^(j-1))=1+17^j*u with 17 not dividing u, the binomial theorem
shows its 17th power is 1+17^(j+1)*u modulo 17^(j+2). Thus at each step
exactly one of the 17 additions t*16*17^(j-1), 0 <= t < 17, to the
current exponent attains the requested lift of 3^c modulo 17^(j+1).
This gives exactly one odd c in [1,E-1] for every d with
(n-5^d) mod 17 in A. The initial d is legal, since D >= 3.
The budget bounds on the two powers give the interval for m. Maximality
of k gives n/4 < 3^(16Q-1), yielding the strict logarithmic bound.

All d congruent to the initial d modulo 16 are admissible because
5^16 == 1 (mod 17). Among h through D there are at least floor((D-h+1)/16)
such d when the interval is nonempty. If d<d' in that interval gave
equal shifts, then 5^d would divide 3^c-3^c'. The order of 3 modulo 5^d
is 4*5^(d-1), by the same binomial argument starting from
3^4=1+5*16 and order 4 modulo 5. Since |c-c'| < E <= 4*5^(d-1),
this would force c=c', and consequently d=d'. Thus the count is a
count of distinct quotient integers.

On the two specified classes, n and the residual are odd, and the
residual is -5^d modulo 3. Modulo 5, 3^c is 2 or 3. Adding 5^d gives
one of 2,3,4, distinct from either target residue 0 or 1. Dividing by
Q preserves coprimality to 30. Given m=N(z), multiply z by (4+i)^k to
lift the norm to Q*m. Conversely, if Q*m is a Gaussian norm, the
two-square criterion gives even valuations at all primes 3 modulo 4.
Their valuations in m are identical because Q is a power of 17.
So m is a Gaussian norm as well.

## Adverse control and open step

For n=57396441, k=1 and D=10. The complete retained set is the set of
five rows below. Each rightmost prime divides m exactly once and is
3 modulo 4. Yet n=3646^2+6641^2+3^5+5^0. That witness uses a residual
outside the retained set. This control excludes the converse for the
restricted family, even when all d through D are used. The proof
provides no norm-positive quotient for arbitrary n and no closure
under iterating the contraction on smaller A303656 targets.

Replay with Python 3:

```python
from math import isqrt
A = {pow(3, c, 17) for c in range(1, 16, 2)}
ds = [1, 2, 1, 2, 0, 2, 0, 0, 0, 3, 1, 0, 0, 0, 2, 0, 1]
assert all((r - pow(5, d, 17)) % 17 in A for r, d in enumerate(ds))
assert min(c for c in range(1, 17) if pow(3, c, 17) == 1) == 16
assert pow(3, 16, 289) == 171
assert pow(5, 16, 17) == 1
n = 57396441
assert n % 60 == 21 and 4 * 3**15 <= n < 4 * 3**271
assert 4 * 5**10 <= n < 4 * 5**11
rows = [
    (1, 0, 3376261, 7),
    (5, 8, 3353269, 43),
    (7, 7, 3371537, 223),
    (11, 5, 3365657, 487),
    (13, 10, 2708029, 691),
]
assert [row[:3] for row in rows] == [
    (c, d, (n - 3**c - 5**d)//17)
    for c in range(1, 16, 2) for d in range(11)
    if (n - 3**c - 5**d) % 17 == 0
]
for _, _, m, p in rows:
    assert p % 4 == 3 and all(p % j for j in range(2, isqrt(p)+1))
    assert m % p == 0 and m % (p*p) != 0
assert n == 3646**2 + 6641**2 + 3**5 + 1
assert (n-3**5-1) % 17 != 0
```
