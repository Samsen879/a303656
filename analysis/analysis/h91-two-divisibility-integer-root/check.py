from fractions import Fraction as F
from hashlib import sha256
from math import gcd, lcm
from pathlib import Path
from runpy import run_path

base = Path(__file__).resolve().parent
o = base / "verify.py"
n = base / "verify_nine.py"
assert sha256(o.read_bytes()).hexdigest() == "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
assert sha256(n.read_bytes()).hexdigest() == "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"
d = run_path(str(o))
R,M,K,T,pell = (d[x] for x in ("R","M","K","T","powring"))
run_path(str(n))

B,z0,A,C,L = 901,782,5130,2736,123745176
X,Y = 1509241678565230807268500577701466910,1448714210346302573535916870300023073
det,den = abs(8*X-15*Y),8*L**3
Q0 = lcm(B*det,B*den*857**2,B*961147000,4259**2)
Q = lcm(Q0,31*B,43*B)

def period(q):
    out = 1
    for p in (2,3,5,7,11,17,19,23,29,31,43,53,131,313,857,4259,
              29572183,181669177149495966627439):
        pe = 1
        while q%p == 0:
            q //= p
            pe *= p
        out = lcm(out,pe*(p*p-1))
    assert q == 1
    return out

H = lcm(period(Q0),42)
assert pow(31,H,43*Q0) == 1
assert gcd(31,det) == 1 and pell(2*M*T*period(Q),Q) == (1,0)
z = pell(2*(R+M*K),Q)[1]
V = (z-z0)//B
assert z%B == z0 and (V%31,V%43) == (12,4) and A%31
assert (2*(500*z**4+180*z*z)+73)%4259**2 == 4259*4017

n0 = A*A+C*C
h = F(n0,L)
D = n0*h.denominator
j0 = h*(F(B*(A*X+C*Y),n0)-z0)
stride = h*F(B*31*Q0,342)
assert (D*j0).denominator == (D*stride).denominator == 1
assert (int(D*j0)%43,int(D*stride)%43) == (2,14)
assert gcd(43,2*h.denominator*D) == 1

for s,t in ((0,6),(1,6),(2,-37)):
    k = pow(31,H*s,Q)
    xx,yy = k*X+15*31*Q0*t,k*Y+8*31*Q0*t
    x,w = A*V+xx,C*V+yy
    assert gcd(gcd(x,w),det) == 1 and (not s or x%31)
    N = x*x+w*w
    f = N*(100*z*z+18+11*N)-4
    assert N%20 == 1 and f%25 == 0
    assert [f//25%m for m in (8,5,11,29)] == [1,1,3,1]
    assert (f%23,4*f%131,N%43,f%43) == (12,84,25,11)
    tau = F(B*(A*xx+C*yy),n0)-z0
    j,kappa = h*tau,F(B*(A*yy-C*xx),n0)
    delta = F(9,50)-kappa*kappa+11*j*j
    G = F(L,B*B)*((z+tau)**2+kappa*kappa)-100*j*(z+tau)+50*h*delta
    assert G.denominator == (D*j).denominator == 1 and int(D*j)%43 == 0
    assert pow(11,21,43) == 1
    assert (f%43,int(G)%43,(f-G*G)%43) == (11,37,18)
    print("mod43", f%43,int(G)%43,(f-G*G)%43)
