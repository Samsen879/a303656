from fractions import Fraction
from math import floor, gcd, lcm

W0, a, s = 695533608, 644012603, 754
W = W0 * 43**3
aw = a + W0 * ((s-a)*pow(W0, -1, 43**3) % 43**3)

cases = [
    (244199674, 43*67*23, 67*47,
     (3444840007541134667, 4005197931704358312)),
    (449674, 43*67*23, 67*47, None),
    (449674, 43*23, 43*47,
     (1819746784164851, 59779073607527736)),
]

for t, u, v, expected in cases:
    v0 = gcd(v, 43)
    U, V = u//43, v//v0
    h = gcd(U, V)
    if (aw-t) % v0 or (t-s) % h:
        assert expected is None
        continue
    m, n = U//h, V//h
    cell = (aw-s)*pow(h, -1, W) % W
    j0 = cell*pow(m, -1, W) % W
    d = ((t-s)//h)*pow(W*m, -1, n) % n
    k = (d-j0*pow(W, -1, n)) % n
    period = W*h*m*n
    r = (s+h*m*(j0+W*k)) % period
    assert (r, period) == expected
    assert period == lcm(W0, 43**2*u, v)
    assert (r % W0, (r-s) % (43**2*u), (r-t) % v) == (a, 0, 0)

    def endpoint(T):
        return (Fraction(T-s, period) - Fraction(d, n)
                - Fraction(j0*pow(n, -1, W), W))

    for lo, hi, want in ((r-1, r, 1), (r, r+period-1, 0),
                         (r, r+period, 1)):
        assert floor(endpoint(hi))-floor(endpoint(lo)) == want
        assert (hi-r)//period-(lo-r)//period == want
