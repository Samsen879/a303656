"""Exact constants and native strict-enlargement row for the BT endpoint."""
from fractions import Fraction as F
from math import factorial, isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def has_order(g, p, n, factors):
    return pow(g, n, p) == 1 and all(pow(g, n//q, p) != 1 for q in factors)


assert sum(F(3, 4)**j/factorial(j) for j in range(4)) == F(269, 128) > 2
# Hence log2<3/4 and log4095<9.
tail = F(202, 4095) + F(1, 2*4095**2)
assert tail == F(1654381, 33538050) < F(1, 20)
assert F(3, 5) + tail < F(13, 20) < F(2, 3)
# log2 > 2/3 by its positive atanh series, hence exp(13/20)<2.
assert 2*(F(1, 3)+F(1, 81)) == F(56, 81)
glue = F(10769, 9040) / (1 - F(3697, 69696) - tail)
assert glue == F(17480689005780, 13171870260359) < F(4, 3)
p, ell = 37850167, 4099
a, b = 3**5*19*ell, 3**2*19*ell
assert prime(p) and prime(ell) and prime(19)
assert p % 4 == 3 and p-1 == 2*a
assert has_order(9, p, a, (3, 19, ell))
assert has_order(pow(5, 18, p), p, b, (3, 19, ell))
# 8 < logell < 9, with both strict bounds certified by finite series.
assert sum(F(9**j, factorial(j)) for j in range(10)) > ell
assert ell >= 4096 and 12*F(56, 81) > 8
assert 4*p > 9*ell*ell       # Outside the quarter-log wing.
assert 27*p < 112*ell*ell    # Inside the half-log wing.
print("endpoint cost tail", tail, "; total < 13/20 < log2: PASS")
print("with #166 prefix B: inverse bound", glue, "< 4/3: PASS")
print("half-log-only native row", p, "L=", ell, "a=", a, "b=", b)

# A genuine depth-two row in the endpoint wing, not merely a possible depth.
ell=200009
p=6*ell*ell+1
a,b=3*ell*ell,ell*ell
assert p==240021600487 and prime(ell) and prime(p)
assert p%4==3 and has_order(9,p,a,(3,ell))
assert has_order(pow(5,18,p),p,b,(ell,))
assert p>2*ell*ell
assert ell>3*2**16 and 1+16*F(56,81)==12+F(5,81)
assert F(2,ell*ell)<F(5,81)  # logell > 12 + 2/ell^2
print("genuine depth-two row",p,"L=",ell,"a=",a,"b=",b)
