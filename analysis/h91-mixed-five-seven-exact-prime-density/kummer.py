from math import gcd, isqrt, lcm
from runpy import run_path

v = run_path("verify.py")
M, pell = v["M"], v["pell"]
p = 967751
n, B = p-1, 2*M
C = lcm(8,B,625,343)
assert all(p%d for d in range(2,isqrt(p)+1)) and p%8 == 7
assert gcd(p,C*250*3036*3125*11) == 1
assert gcd(B,n) == 350 and n%625 == 250 and n%343 == 147
assert n%6125 == 0

theta,s = 439796,83456
assert theta*theta%p == 250 and s*s%p == p-11
units = []
for sign,(u,z) in zip((1,-1),((912199,57538),(316544,860485))):
    assert u*u%p == (-44+sign*10*s)%p
    assert (u*u-250*z*z)%p == 1
    assert (100*z**4+36*z*z+5)%p == 0
    units.append((u+theta*z)%p)

eta = (19+6*theta*pow(5,-1,p))%p
u,z = pell(1,p)
assert pow(eta,5,p) == (u+theta*z)%p
units.append(eta)
assert units == [173548,116805,334224]
tests = [[pow(x,n//q,p) for x in units] for q in (5,7)]
assert tests == [[383152,383152,531657],[685,685,685]]
print(tests)
