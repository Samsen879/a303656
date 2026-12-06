from fractions import Fraction as Q
from math import floor, gcd, lcm

W, a = 695533608, 644012603
s, t = 3**10 + 5**8, 3**12 + 5**8
u, u2, v = 23*107, 23*199, 59*67
assert gcd(u*v, W*(t-s)) == gcd(u, v) == 1

P = W*u*v
j = (a-s)*pow(u, -1, W) % W
k = ((t-s)*pow(W*u, -1, v)-j*pow(W, -1, v)) % v
r = (s+u*(j+W*k)) % P
assert (r, P) == (3685384231772939, 6766382551315464)
assert (r % W, (r-s) % u, (r-t) % v) == (a, 0, 0)

def endpoint(T):
    return (Q(T-t, P) + Q((t-s)*pow(v, -1, W*u), W*u)
            - Q(j*pow(v, -1, W), W))

for lo, hi, want in ((r-1, r, 1), (r, r+P-1, 0), (r, r+P, 1)):
    assert floor(endpoint(hi))-floor(endpoint(lo)) == want
    assert (hi-r)//P-(lo-r)//P == want

h = gcd(u, u2)
assert [gcd(e*(t-s)*(u2//h-u//h), lcm(u, u2))
        for e in (1, 107)] == [23, 23*107]

a0, a1, b0, b1 = (Q(j, 1000) for j in (390, 391, 790, 791))
kappa = Q(9, 1000)
E = max((3*a1+b1)/2, a1/2+b1)
assert a0+b0 == Q(118, 100) > Q(15, 13)
assert E == Q(1973, 2000)
assert max(1-kappa, E+kappa/2) == Q(991, 1000) < Q(992, 1000)
assert max(1+a1-b0, b1) == Q(791, 1000) < Q(4, 5)
