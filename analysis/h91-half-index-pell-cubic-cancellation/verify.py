from fractions import Fraction as Q
from hashlib import sha256
from math import gcd, isqrt, lcm
from pathlib import Path
from runpy import run_path

orbit = Path(__file__).with_name("frozen_orbit.py")
assert sha256(orbit.read_bytes()).hexdigest() == (
    "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
)
src = run_path(str(orbit))
R,M,K,T,pell = (src[k] for k in ("R","M","K","T","powring"))
a,b,s = 2977540,595508,780987795287
A,lam = Q(-120435875,72),Q(-9686810,3)
pr = (3,5,7,29,31,53,97,457,1901,4549,6791,29251)
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in pr)
assert s-b == 3**2*53**2*6791*4549
assert s+b == 5*53**2*1901*29251
assert 48*s-7*a*b == 2**5*7*29*31*53**2*97*457
mod = lcm(1276000*7, *(7*p for p in pr))
period = 1776334215981231805029147637810876158154550533851224143104000000000
m0 = R+M*K
assert pell(M*T*period,mod) == (1,0) and m0%144 == M*T%144 == 0

def check(u,v):
    z = 2*u*v
    assert z%7 == 0
    x,y = 24*(z//7)+a*v,b*u+s
    D = 2*(x*x+y*y)
    F = D*(200*z*z+36+11*D)-16
    h,r = divmod(F,100)
    assert D%40 == 2 and r == 0
    assert [h%p for p in (8,5,11,29)] == [1,1,5,7]
    assert all(not(x%p == y%p == 0) for p in pr)
    return z,x,y,D,F

check(*pell(m0,mod))  # k = K + period*T*j

def residual(u):
    w = 2*u+lam
    N = (Q(53,12)*w+A)**2-11*w*w
    D = Q(u*u-1,125)*(Q(48*u,7)+a)**2+2*(b*u+s)**2
    z2 = Q(2*u*u*(u*u-1),125)
    return N*D-(200*z2+36)*w*w

c2 = Q(-35401728032391830449580317631,324)
c1 = Q(14398483304106921483564017290798985,162)
c0 = Q(5433907741097183524951553099707007586825,32)
# The difference has degree at most six.
assert all(residual(i) == c2*i*i+c1*i+c0 for i in range(7))
assert abs(c2)+abs(c1)+abs(c0) < 2*10**38

u,v = 1,0
for _ in range(144):
    u,v = 39480499*u+250*2496966*v,2496966*u+39480499*v
assert u*u-250*v*v == 1 and v%864 == 0 and v//864 > 10**1000
z,x,y,D,F = check(u,v)
p,q = 864*(Q(53,12)*(2*u+lam)+A),864*(2*u+lam)
assert p.denominator == q.denominator == 1
p,q = int(p),int(q)
g = gcd(p,q)
assert g == 12
p,q = p//g,q//g
d = 2*p*q
center = (200*z*z+36)*q*q
N = p*p-11*q*q
J = N*D-center
B = (p*p+11*q*q)*D+center
assert 4*q < p < 5*q and abs(J)*q < z*N
assert d*d*F == B*B-J*J-16*d*d and 0 < J*J+16*d*d < 2*B-1
assert gcd(x+y,x-y) == 1 and isqrt(F)**2 != F
