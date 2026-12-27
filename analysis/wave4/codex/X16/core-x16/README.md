# CORE-X16: exact geometric lifting at cubic 5-levels

For n>1, c,j>=0, r=5^j, lambda in {1,2}, put A=lambda(n-3^c-r^3). When A>=0 the proposed equation is equivalent to finding an integer B in [0,isqrt(A)] with B^2 congruent to A modulo r^2 and (A-B^2)/r^2 a square. For a 5-adic unit A and j>=1, there are zero or two classes for B modulo r^2 by simple-root lifting. The two classes, when present, are negatives of one another. Hence there is at most one candidate if 2 isqrt(A)<r^2. At lambda=2, B and ru have equal parity, and (B+ru)/2 and (B-ru)/2 are integer coordinates for the original norm. In original coordinates the extra restriction across both lambda choices is that r divides at least one of a,b,a+b,a-b.

## An obstruction at every positive level of one actual target

On n congruent to 5 modulo 180, even c is excluded for all j: the original residual is 3 modulo 4. Odd j is excluded for all c: 125^j is -1 modulo 9, so for c>=2 the residual is 6 modulo 9 and for c=1 it is 3 modulo 9. The resulting valuation at 3 is one. For odd c and j>=1, n-3^c is 2 or 3 modulo 5, so lambda=1 cannot work and lambda=2 always has two simple roots modulo r^2. The original residual is 1 modulo 4, so B and u are odd when lambda=2.

Take n=57965=201^2+44^2+3+5^6. The only physical positive even level is j=2. For its admissible c=1,3,5,7,9, the only odd B within the square-root bound that passes the congruence is B=243 at c=1. Its quotient is 41. This single B also passes simultaneous congruence tests of arbitrarily high depth at 2 and 5 after choosing u locally: 41 is 1 modulo 8 and 1 modulo 5, and the local roots combine by CRT. The exact quotient is still a nonsquare. In particular, exact local compatibility at the lifting prime and at 2 can coexist with failure at every positive level, even when the same cubic shift is an actual norm. The control makes no claim about j=0 or the unrestricted menu.

Replay (standard library):

```python
from math import isqrt
n = 57965
assert n == 201**2 + 44**2 + 3 + 5**6
assert n % 180 == 5
assert 5**9 > n and 3**9 + 5**6 <= n < 3**11 + 5**6
rows = []
for c in (1, 3, 5, 7, 9):
    A = 2 * (n - 3**c - 5**6)
    for B in range(1, isqrt(A) + 1, 2):
        q, rem = divmod(A - B**2, 625)
        if rem == 0:
            rows.append((c, B, q))
assert rows == [(1, 243, 41)]
assert isqrt(41)**2 < 41 and 41 % 8 == 41 % 5 == 1
```

## Growing scale obstruction

For X>=2 and real R>=1, among n<=X congruent to 5 modulo 180, the number admitting a positive level with r>=R is at most

    (25/12) X (1+floor(log_3 X))/R.

Indeed each (c,r) uses lambda=2 and positive B,u. There are at most sqrt(2X) choices for B and sqrt(2X)/r for u; each pair determines at most one n. The allowed r form a geometric sequence of ratio 25, so their reciprocal sum above R is at most 25/(24R). There are at most 1+floor(log_3 X) physical c. In particular any cutoff R(X)/log X tending to infinity leaves all but o(X) targets in the progression uncovered by the positive levels above the cutoff. This count bounds the success set of a restricted method and leaves pointwise coverage by small levels, alternative coordinate embeddings, and the conjecture open.

Multiplying a residual by a positive Gaussian norm, including a split prime or 2, preserves every inert-prime valuation modulo 2. Exact division by such a factor preserves the same parity. Such operations alone cannot eliminate an unknown odd inert valuation.
