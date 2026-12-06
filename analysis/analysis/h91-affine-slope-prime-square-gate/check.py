from fractions import Fraction as F
from hashlib import sha256
from math import gcd
from pathlib import Path
from runpy import run_path

base = Path(__file__).resolve().parent
o = base / "verify.py"
n = base / "verify_nine.py"
assert sha256(o.read_bytes()).hexdigest() == "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
assert sha256(n.read_bytes()).hexdigest() == "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"
d = run_path(str(o))
R,M,K,T,pell = (d[k] for k in ("R","M","K","T","powring"))
run_path(str(n))
ell = 2*(R+M*K)
q = 4259**2
z = pell(ell,q)[1]
assert pell(2*M*T,q) == (1,0)
assert (2*(500*z**4+180*z*z)+73)%q == 4259*4017

def W(z):
    return 100*z**4+36*z*z+5

def read(a,m):
    a = F(a)
    return a.numerator*pow(a.denominator,-1,m)%m

def check(B,A,C,L,z,x,w,p):
    n0,n1,N = A*A+C*C,2*(A*x+C*w),x*x+w*w
    c = 100*z*z+18
    E = 11*N+c
    f = N*E-4
    e0,e1 = 11*n0+100*B*B,11*n1+200*B*z
    assert L*L == n0*e0 and B%p == 0 and B%(p*p) and gcd(110*n0,p)==1
    g1 = F(n0*e1+n1*e0,2*L)
    G = (n0*E+n1*e1+N*e0-g1*g1)/(2*L)
    res = f-G*G
    model = -F(25*W(z),11) + F(100*B*B,n0)*(
        300*z*z+18-F(200*B*z*n1,n0))*(F(N,22)+F(c,484))
    assert read(res-model,p**4)==0 and pow(f%p,(p-1)//2,p)==1
    return f%p,read(G,p),read(res,p**2),read(res,p**3),read(res,p**4)

for B,z0,A,C,L,X,Y,p,want in (
    (119,0,600,320,1734000,642651922246840,95232996819,7,(4,3,2)),
    (901,782,5130,2736,123745176,1509241678565230807268500577701466910,
     1448714210346302573535916870300023073,53,(29,7,33))):
    assert pell(2*M*T,p*p)==(1,0)
    z=pell(ell,B*p**4)[1]
    assert z%B==z0 and W(z)%p
    V=(z-z0)//B
    v=check(B,A,C,L,z,A*V+X,C*V+Y,p)
    assert (v[0],v[1],v[2]%p)==want
    print("frozen",p,W(z)%p,v)

for x,w,want in ((1070,1,(36,6,0,89888,6789353)),
                 (1220,171,(10,40,0,0,6103957)),
                 (15530,171,(10,40,0,0,0))):
    assert gcd(x,w)==1 and x%5==0 and (x*x+w*w)%20==1
    assert W(214)%53**2==0
    assert check(901,5130,2736,123745176,214,x,w,53)==want
    print("off orbit",x,w,want)
