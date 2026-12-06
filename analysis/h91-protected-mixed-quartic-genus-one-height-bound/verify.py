from fractions import Fraction as Q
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
w,m,J = 2552059,1276000,6513005139480
u = m*w
assert pell(2*M*T*J,u) == (1,0) and pow(w,448000,m) == 1

def check(z):
    x,y = 5*(z+u)+w, 5*(z+u)-w
    D = x*x+y*y
    F = D*(200*z*z+36+11*D)-16
    v,r = divmod(F,100)
    assert gcd(x,y) == 1 and D%40 == 2 and r == 0
    assert [v%p for p in (8,5,11,29)] == [1,1,3,1]
    return F

check(pell(2*(R+M*K),u)[1])
q = 4259**2
z = pell(2*(R+M*K),q)[1]
assert (2*(500*z**4+180*z*z)+73)%q == 4259*4017

e = 2*w*w
N,B,C = 37500,1300*e+1800,11*e*e+36*e-16
assert [v%11 for v in (N,B,C,B*B-4*N*C)] == [1,5,3,2]
assert (4**2+5*4+3)%11 == 6

y,z = 1,0
for _ in range(12):
    y,z = 39480499*y+250*2496966*z,2496966*y+39480499*z
assert y*y-250*z*z == 1
F = check(z)
a,b,c = 50,100*u,50*u*u+2*w*w
H,N = 100+11*a,a*(200+11*a)
Q0 = H*c+18*a-Q(5000*b*b,N)
R1 = 2*b*(Q(1800*a-10000*c,N)+Q(5000*H*b*b,N*N))
R0 = 11*c*c+36*c-16-Q0*Q0/N
assert R1 != 0 and F == (N*z*z+H*b*z+Q0)**2/N+R1*z+R0
assert isqrt(F)**2 != F
