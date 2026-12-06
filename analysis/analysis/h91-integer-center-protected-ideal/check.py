from fractions import Fraction as F
from hashlib import sha256
from math import gcd, lcm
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

B, z0, a0, b0, L = 901, 782, 5130, 2736, 123745176
X, Y, p = 1509241678565230807268500577701466910, 1448714210346302573535916870300023073, 857
den, det = 8*L**3, abs(8*X-15*Y)
q = lcm(B*det, B*den*p*p, B*961147000, 4259**2)
rest, A = q, 1
for r in (2,3,5,7,11,17,19,23,29,53,131,313,857,4259,
          29572183,181669177149495966627439):
    power = 1
    while rest % r == 0:
        power *= r
        rest //= r
    if power > 1:
        A = lcm(A, power*(r*r-1))
assert rest == 1 and pell(2*M*T*A, q) == (1,0)

ell = 2*(R+M*K)
z = pell(ell,q)[1]
assert z%B == z0 and (2*(500*z**4+180*z*z)+73)%4259**2 == 4259*4017
v = (z-z0)//B
x, w = a0*v+X, b0*v+Y
assert x%5 == 0 and gcd(x,w) == 1 and abs(8*x-15*w) == det
u, N = x//5-z, x*x+w*w
E = 100*z*z+18+11*N
t, f = E-15*N, N*E-4
assert N%20 == 1 and f%25 == 0
assert [f//25%m for m in (8,5,11,29)] == [1,1,3,1]
assert (f%23,4*f%131) == (12,84)
assert pow(f%p,(p-1)//2,p) == 1

lam, j = 1600*u*u, 100*u*u-4*w*w+18
a, C = 2*j-t, j*j+lam*w*w
S, W, J = t*t+240, C*C+16*a*(15*a-lam), t*C+240*a-8*lam
assert (S%p**2,W%p**2,J%p**2) == (309377,288809,74098)
assert S%p == W%p == 0 and S%p**2 and W%p**2 and lam%p
assert (29**2+4**2,29**2-4**2,2*29*4) == (p,825,232)
root = -J*232*pow(4*lam*825,-1,p*p) % (p*p)

n0, n1, n2 = a0*a0+b0*b0, 2*(a0*X+b0*Y), X*X+Y*Y
e0, e1, e2 = 100*B*B+11*n0, 200*B*z0+11*n1, 100*z0*z0+18+11*n2
assert n0*e0 == L*L
b = F(n0*e1+n1*e0,2*L)
c0 = (n0*e2+n1*e1+n2*e0-b*b)/(2*L)

def G(y):
    return L*y*y+b*y+c0

assert b > 0 and c0 > 0 and den%b.denominator == den%c0.denominator == 0
vstar = v%den
assert vstar == 11088845676677454191261002 and G(vstar).denominator == 1
assert abs(n1*e2+n2*e1-2*b*c0)+abs(n2*e2-4-c0*c0) < L*10**160
assert ell > 100 and X//5 > z0 and a0//5 > B
assert 2*((a0+F(X,10**160))**2+(b0+F(Y,10**160))**2) < 100*B**2
assert G(v).denominator == 1
center = int(G(v)) % p**2
assert (center,root,(-root)%p**2) == (615763,297066,437383)
assert center%p not in (root%p,(-root)%p)
print(center,root,(-root)%p**2)
