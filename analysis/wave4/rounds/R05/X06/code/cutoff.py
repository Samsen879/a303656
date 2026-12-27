"""Certified signs of four R05 cofactor cutoff comparisons."""
from fractions import Fraction


def log_bounds(x):
    # Tail of the atanh series bounded by a geometric series.
    x = Fraction(x)
    r = (x-1)/(x+1)
    partial = 2*sum(r**(2*j+1)/(2*j+1) for j in range(48))
    tail = 2*r**97/(97*(1-r*r))
    scale = 1 << 40
    return Fraction((partial*scale)//1, scale), Fraction(-(-(partial+tail)*scale//1), scale)


def weight_bounds(x):
    lo, hi = (1+v for v in log_bounds(x))
    return x*lo*(1+log_bounds(lo)[0])**2, x*hi*(1+log_bounds(hi)[1])**2


for k, a, phi, b, excluded in ((16, 1, 1, 3, False), (17, 1, 1, 3, True),
                                (20, 5, 4, 5, False), (21, 5, 4, 5, True)):
    # Compare after clearing positive denominators on both sides.
    left = 100*(2304*Fraction(a, phi)**2+160)*b
    k_lo, k_hi = weight_bounds(k)
    a_lo, a_hi = weight_bounds(a)
    b_lo, b_hi = log_bounds(b)
    lower = left*k_lo*a_lo - 3**k*(1+b_hi)**2
    upper = left*k_hi*a_hi - 3**k*(1+b_lo)**2
    assert upper < 0 if excluded else lower > 0
    print(k, a, phi, b, "excluded" if excluded else "bound does not exclude")
