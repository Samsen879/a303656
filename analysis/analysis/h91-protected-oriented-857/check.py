from fractions import Fraction as F
from hashlib import sha256
from math import gcd, isqrt, lcm
from pathlib import Path
from runpy import run_path

base = Path(__file__).resolve().parent
orbit = base / "verify.py"
nine = base / "verify_nine.py"
assert sha256(orbit.read_bytes()).hexdigest() == "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
assert sha256(nine.read_bytes()).hexdigest() == "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"
d = run_path(str(orbit))
R, M, K, T, pell = (d[k] for k in ("R", "M", "K", "T", "powring"))
run_path(str(nine))

x0, w0, p, lead = 642651922246840, 95232996819, 857, 1734000
det, den = 8*x0-15*w0, 8*lead**3
parts = {2:15, 3:3, 5:9, 7:2, 11:1, 17:7, 23:1, 29:1, 83:1,
         131:1, 401:1, 857:2, 4259:2, 4412194027:1}
assert all(all(r%i for i in range(2,isqrt(r)+1)) for r in parts)
q = lcm(*(r**e for r,e in parts.items()))
A = lcm(*(r**e*(r*r-1) for r,e in parts.items()))
assert q % (119*den*p*p) == q % (119*det) == q % (119*961147000) == 0
assert pell(2*M*T*A,q) == (1,0)
ell = 2*(R+M*K)
z = pell(ell,q)[1]
assert z%119 == 0 and (2*(500*z**4+180*z*z)+73)%4259**2 == 4259*4017

v = z//119
x, w, u = 600*v+x0, 320*v+w0, v+x0//5
assert gcd(x,w) == 1 and 8*x-15*w == det and x == 5*(z+u)
N = x*x+w*w
E = 100*z*z+18+11*N
t, f = E-15*N, N*E-4
assert N%20 == 1 and f%25 == 0
assert [f//25%m for m in (8,5,11,29)] == [1,1,3,1]
assert (f%23,4*f%131) == (12,84)

lam, j = 1600*u*u, 100*u*u-4*w*w+18
a, C = 2*j-t, j*j+lam*w*w
S, W, J = t*t+240, C*C+16*a*(15*a-lam), t*C+240*a-8*lam
assert tuple(y%p**2 for y in (N,lam,S,W,J)) == (536453,279327,353084,587902,334626)
assert S%p == W%p == 0 and S%p**2 and W%p**2 and lam%p
assert (29**2+4**2,29**2-4**2,2*29*4) == (p,825,232)
h = -J*232*pow(4*lam*825,-1,p*p) % (p*p)

n0, n1, n2 = 462400, 2*(600*x0+320*w0), x0*x0+w0*w0
e0, e1, e2 = 6502500, 11*n1, 18+11*n2
assert e0 == 100*119**2+11*n0 and n0*e0 == lead**2
b = F(n0*e1+n1*e0,2*lead)
c = (n0*e2+n1*e1+n2*e0-b*b)/(2*lead)
assert b > 0 and c > 0 and den%b.denominator == den%c.denominator == 0
assert abs(n1*e2+n2*e1-2*b*c)+abs(n2*e2-4-c*c) < lead*10**80
assert ell > 100
assert 2*((600+F(x0,10**80))**2+(320+F(w0,10**80))**2) < 100*119**2
v %= den*p*p
g = lead*v*v+b*v+c
lo = g.numerator//g.denominator
assert g-lo == F(561169,867000)
res = [lo%(p*p),(lo+1)%(p*p)]
assert res == [128863,128864] and h == 625297
assert set(x%p for x in res) & {h%p,(-h)%p} == {313}
assert not set(res) & {h,(-h)%(p*p)}
print("CRT",res,(h,p*p-h))
