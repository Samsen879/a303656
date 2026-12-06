from hashlib import sha256
from math import gcd, isqrt, lcm
from pathlib import Path
from runpy import run_path

orbit = Path(__file__).resolve().with_name("verify.py")
assert sha256(orbit.read_bytes()).hexdigest() == (
    "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
)
src = run_path(str(orbit))
R,M,K,T,pell = (src[k] for k in ("R","M","K","T","powring"))
J,w,m,r = 6513005139480,2552059,1276000,397
u = m*w*r
mod = lcm(169,131,m*w)
ell = 2*(R+M*K)
assert pell(2*M*T*J,mod) == (1,0)
assert ell > 10**30 and r%131 == 4

def check(z, expected):
    x = 5*(z+u)
    N = x*x+w*w
    F = 2*N*(200*z*z+36+22*N)-16
    q,rem = divmod(F,100)
    assert gcd(x,w) == 1 and 2*N%40 == 2
    assert rem == 0 and [q%a for a in (8,5,11,29)] == [1,1,3,1]
    assert F%131 == 84 == 52**2%131
    assert (3*x+2*w)%13 == (3*w-2*x)%13 == 0
    assert N%169 == expected and expected%13 == 0 and expected != 0
    a,ra = divmod(5*x+12*w,13)
    b,rb = divmod(5*w-12*x,13)
    assert ra == rb == 0 and a*a+b*b == N
    return F

check(pell(ell,mod)[1],91)
q = 4259**2
z = pell(ell,q)[1]
assert (2*(500*z**4+180*z*z)+73)%q == 4259*4017

Y,Z = 1,0
for _ in range(12):
    Y,Z = 39480499*Y+250*2496966*Z,2496966*Y+39480499*Z
assert Y*Y-250*Z*Z == 1
F = check(Z,39)
assert isqrt(F)**2 != F
