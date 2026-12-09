# X51 — Four canonical survivors per prime index and shared high witnesses

Use the same canonical target as [#3879](https://github.com/Samsen879/a303656/pull/3879).
For odd U >= 19, put H = 133^U times the product of primes p = 3 mod 4
in [7,U] other than 7 and 19. Set B = 12*3^U and take n = Hk,
where k is the least nonnegative residue of (1+8*3^U)/H modulo B.
Then 133^U <= n < BH, n = 1 mod 12, and log n is of order U
(by the prime number theorem, or the elementary Chebyshev bound for the
sum of log p). Every physical residual is odd, including on the axes.
Thus equality between n and any shift is impossible.

## A growing rectangle at the same n

Take primes U/2 < ell <= 3U/5 and the four pairs
(c,d) in {ell,7ell} x {ell,3ell}. The shifts are bounded above by
3^(21U/5) + 5^(9U/5) < 101^U + 19^U < 133^U. The last inequality
holds for U >= 19, for example by dividing by 133^U and bounding both
ratios at U=19. The residuals are 1 mod 4 and units modulo 3.
The four base sums 3+5, 3+125, 2187+5, 2187+125 are respectively
8, 128, 16*137, and 8*17^2. Consequently no inert p in [7,U] divides
any of those sums. If such a p divides x^ell+y^ell for one of the four
base pairs (x,y), then x/y has order exactly 2ell modulo p. This
contradicts 2ell > U. Since p divides n, all four residuals avoid p.

There are asymptotically U/(10 log U) such prime indices. The four
pairs for each index are distinct, and the exponent pairs for distinct
prime indices cannot coincide because their first coordinates are
ell or 7ell and ell > 7. Thus this gives asymptotically 2U/(5 log U)
legal exponent pairs, counting pairs separately even if shifts tie.

## Exact restrictions across the four corners

Let X = 3^ell, Y = 5^ell, D = X^7-X and E = Y^3-Y. The four
residuals are r, r-D, r-E, r-D-E with r = n-X-Y. For an inert
p > U, simultaneous divisibility on an edge parallel to the c axis
implies ord_p(9) is ell or 3ell. In fact p divides 9^(3ell)-1,
and the excluded orders 1 and 3 would force p to divide
9^3-1 = 8*7*13. An edge parallel to the d axis forces ord_p(25)
to equal ell because p divides 25^ell-1 and p cannot divide 24.
A prime shared by parallel edges at two different prime indices is
therefore impossible. Any three corners divisible by p^j force all
four divisible by p^j by the alternating sum identity. In particular
a prime that hits at least three corners can do so at only one index.

More precisely, set m = min(v_p(r),v_p(D),v_p(E)). This equals
the minimum of the four corner valuations: the four values are
integer combinations of r,D,E and each of r,D,E is an integer
combination of the corner values. If m >= 1, the corners of exact
valuation m are the nonzero entries of
(r/p^m, (r-D)/p^m, (r-E)/p^m, (r-D-E)/p^m) modulo p.
At least two entries are nonzero by the alternating sum identity.
The other corners must be tested at higher depth. In particular
when m is odd at least two corners are obstructed by p.

A simultaneous depth m also obeys the global constraint
  p^m | F(n), where F(n) = ((n-1)^6-1)((n+1)^6-1).
Indeed p^m divides E, so Y = epsilon mod p^m for epsilon = +/-1
(the factors Y-1 and Y+1 are coprime at p). Similarly X^6 = 1
mod p^m and n = X+Y mod p^m. As a result, for any collection of
these indices, the product over all distinct p > U with simultaneous
depth m >= 1 of p^m divides |F(n)|, using each prime at its unique
index. This uses n itself, and does not assume all four valuations
have the parity of their minimum.

## Repeated-gap bound within any one column pair

This also applies to the two families of #3879, or to a fixed pair of
slopes in the rectangle above. For fixed x,y let the indices lie in an
integer interval of length L (maximum minus minimum). A hit means
p divides n-(x^i+y^i). For p > U large enough that p is coprime to
xy(x+y), if p divides n it can hit at most one odd prime index:
a hit determines ord_p(x/y)=2ell.

If p does not divide n, put T = lcm(ord_p(x),ord_p(y)). For a fixed
gap h with 0 < h < T, two hit pairs (i,i+h) and (j,j+h) imply
i = j mod T. Indeed (x^h-1)x^i+(y^h-1)y^i = 0 modulo p. If
one of the two coefficients vanishes so does the other, contradicting
0 < h < T. Dividing the two equations gives x^(j-i)=y^(j-i).
The two hits at i and j also give n = x^(j-i)n mod p, proving that
both orders divide j-i.

Partition the interval into consecutive blocks of at most T integers.
Within each block the positive gaps between hits are all distinct.
Writing W = min(L,T-1), the number of hits per block is at most
floor((1+sqrt(1+8W))/2). The block count is ceil((L+1)/T).
For p >= exp(delta U), with fixed delta > 0, T is of order at least
U because p divides x^T-1 and x is fixed. For L = O(U), one such
prime therefore hits O_delta(sqrt(U)) rows, also bounding its odd
valuation hits. A cover of any of these prime-index families entirely
by such primes would require Omega_delta(sqrt(U)/log U) distinct
witnesses. This bound leaves medium primes and unrelated singleton
witnesses open. The rectangle does not settle the conjecture.
