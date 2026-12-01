from fractions import Fraction
from math import floor, gcd

W, a = 695533608, 644012603
s, t = 3**10 + 5**8, 3**12 + 5**8
u, v = 1000115191723, 1000197647431
assert gcd(u, v) == gcd(u*v, W) == 1

P = W*u*v
j0 = (a-s)*pow(u, -1, W) % W
d = (t-s)*pow(W*u, -1, v) % v
r = s + u*(j0 + W*((d-j0*pow(W, -1, v)) % v))
assert (r % W, r % u, r % v) == (a, s % u, t % v)
assert r == 79437732488646653921067867092651

def endpoint(T):
    return (Fraction(T-s, P) - Fraction(d, v)
            - Fraction(j0*pow(v, -1, W), W))

for lo, hi, expected in ((r-1, r, 1), (r, r+P-1, 0), (r, r+P, 1)):
    assert floor(endpoint(hi))-floor(endpoint(lo)) == expected
    assert (hi-r)//P-(lo-r)//P == expected
