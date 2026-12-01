from fractions import Fraction as F
from hashlib import sha256
from math import log, sqrt
from pathlib import Path
from runpy import run_path

base = Path(__file__).resolve().parent
orbit = base / "verify.py"
nine = base / "verify_nine.py"
assert sha256(orbit.read_bytes()).hexdigest() == "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
assert sha256(nine.read_bytes()).hexdigest() == "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"
o = run_path(str(orbit))
R,M,K,T,pell = (o[k] for k in ("R","M","K","T","powring"))
z = pell(2*(R+M*K),4259**2)[1]
assert pell(2*M*T,4259**2) == (1,0)
assert (2*(500*z**4+180*z*z)+73)%4259**2 == 4259*4017
run_path(str(nine))

def v5(x):
    assert x
    n = 0
    while x%5 == 0:
        x //= 5
        n += 1
    return n

def reciprocal(poly,c):
    d = len(poly)-1
    return tuple(poly[d-j]*c**(d-j) for j in range(d+1))

def ev(poly,x):
    return sum(c*x**j for j,c in enumerate(poly))

u,v,D = 4,15,5
C = 4*v*v*D**4
F0 = (C,0,u*u)
H0 = (-C,0,1800*v*v*D*D,0,110000*v*v)
polys = [F0,reciprocal(H0,C)]
z = [1,-25]
s = [F(v5(H0[0])-v5(H0[-1]),4)]
assert ev(F0,z[1])%z[0] == ev(H0,z[0])%z[1] == 0
assert F(u*u*z[1]**2-ev(H0,z[0]),200*u*v*z[0]*z[1]*D) == F(13721,600)

for i in range(8):
    p = polys[i]
    d = len(p)-1
    s.append(F(v5(p[0])-v5(p[-1]),d))
    assert all(v5(c)+j*s[-1]-v5(p[0]) == 0 for j,c in enumerate(p) if c)
    y,r = divmod(ev(p,z[i+1]),z[i])
    assert r == 0 and y
    z.append(y)
    polys.append(reciprocal(p,polys[i+1][0]))
    if i >= 2:
        assert abs(polys[i+2][0]) == abs(polys[i-2][0])*abs(polys[i+1][0])**d

q = [v5(x)-shift for x,shift in zip(z,s)]
assert q[:8] == [0,-1,-2,-7,-12,-41,-70,-239]
print("normalized v5",*[int(x) for x in q[:8]])

def g(r):
    return r-2/r+1/r**3

lo,hi = F(8),F(33,4)
assert g(lo) < 8 < g(hi) and hi**9 < F(29,5)**11
for _ in range(50):
    r = (lo+hi)/2
    if g(r) < 8:
        lo = r
    else:
        hi = r
rho,lam = float((lo+hi)/2),3+2*sqrt(2)
print("rho, theta",rho,log(rho/lam)/log(rho*lam))
