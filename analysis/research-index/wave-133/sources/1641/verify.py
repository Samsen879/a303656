from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

orbit = Path(__file__).with_name("frozen_orbit.py")
assert sha256(orbit.read_bytes()).hexdigest() == (
    "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
)
s = run_path(str(orbit))
R,M,K,T,pell = (s[x] for x in ("R","M","K","T","powring"))
p,w,m,J = 131,2552059,1276000,6513005139480
c = m*w
assert p%4 == 3 and all(p%d for d in range(2,isqrt(p)+1))
assert pell(2*(R+M*K),p) == pell(2*M*T*J,p) == (1,0)
assert pell(2*M*T*J,c) == (1,0) and pow(w,448000,m) == 1
assert gcd(5*pell(2*(R+M*K),c)[1],w) == 1

g = pow(w,448000,p)
assert (c%p,w%p,g) == (129,48,39) and g != 1 and pow(g,13,p) == 1
phases = {}
for j in range(13):
    W = w*pow(g,j,p)%p
    roots = [r for r in range(p) if (275*(c*r)**2+11*W*W+18)%p == 0]
    if roots:
        phases[j] = roots
assert phases == {0:[1,130],1:[18,113],4:[55,76],5:[5,126],8:[61,70]}

q = 4259**2
z = pell(2*(R+M*K),q)[1]
assert (2*(500*z**4+180*z*z)+73)%q == 4259*4017

Y,Z = 1,0
for _ in range(12):
    Y,Z = 39480499*Y+250*2496966*Z,2496966*Y+39480499*Z
assert Y*Y-250*Z*Z == 1 and Z%p == 0
for r,expected in ((1,115),(4,84)):
    u = c*r
    x = 5*(Z+u)
    D = 2*(x*x+w*w)
    F = D*(200*Z*Z+36+11*D)-16
    v,rem = divmod(F,100)
    assert gcd(x+w,x-w) == 1 and D%40 == 2 and rem == 0
    assert [v%t for t in (8,5,11,29)] == [1,1,3,1] and F%p == expected
    assert 54*(2+u)*w*w < Z and w*w <= Z and isqrt(F)**2 != F
assert pow(115,65,131) == 130 and 52**2%131 == 84
