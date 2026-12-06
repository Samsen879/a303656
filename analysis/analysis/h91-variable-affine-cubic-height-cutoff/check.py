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
data = run_path(str(orbit))
R,M,K,T,pell = (data[k] for k in ("R","M","K","T","powring"))
run_path(str(nine))

b0,z0,a,b,L = 901,782,5130,2736,123745176
X,Y = 1509241678565230807268500577701466910,1448714210346302573535916870300023073
den,det = 8*L**3,abs(8*X-15*Y)
Q0 = lcm(b0*det,b0*den*857**2,b0*961147000,4259**2)
rest,H = Q0,1
for p in (2,3,5,7,11,17,19,23,29,53,131,313,857,4259,
          29572183,181669177149495966627439):
    power = 1
    while rest%p == 0:
        rest //= p
        power *= p
    H = lcm(H,power*(p*p-1))
assert rest == 1 and pow(31,H,Q0) == 1
Q,A = lcm(Q0,b0*31),lcm(H,31*(31**2-1))
assert pell(2*M*T*A,Q) == (1,0)
z = pell(2*(R+M*K),Q)[1]
V = (z-z0)//b0
assert z%b0 == z0 and V%31 == 12 and a%31
assert (2*(500*z**4+180*z*z)+73)%4259**2 == 4259*4017
n0 = a*a+b*b
assert n0*F(n0,L).denominator == 21160425096
assert n0*(100*b0*b0+11*n0) == L*L
assert 2*((F(a,b0)+F(1,100))**2+(F(b,b0)+F(1,100))**2) < 100

for s,t in ((0,0),(0,1),(1,2)):
    k = pow(31,H*s,Q)
    xx,yy = k*X+15*31*Q0*t,k*Y+8*31*Q0*t
    x,w = a*V+xx,b*V+yy
    assert x%5 == 0 and gcd(gcd(x,w),det) == 1
    assert not s or x%31
    n = x*x+w*w
    f = n*(100*z*z+18+11*n)-4
    assert n%20 == 1 and f%25 == 0
    assert [f//25%m for m in (8,5,11,29)] == [1,1,3,1]
    assert (f%23,4*f%131) == (12,84)
    n1,n2 = 2*(a*xx+b*yy),xx*xx+yy*yy
    e0,e1,e2 = 100*b0*b0+11*n0,200*b0*z0+11*n1,100*z0*z0+18+11*n2
    g1 = F(n0*e1+n1*e0,2*L)
    g0 = (n0*e2+n1*e1+n2*e0-g1*g1)/(2*L)
    assert (L*V*V+g1*V+g0).denominator == 1
    print("frozen controls",s,t)

k,j = 10,3
for _ in range(3):
    assert k*k-11*j*j == 1
    h,delta = F(4,15),F(9,50)-k*k+11*j*j
    r1 = 10000*h*j*delta
    r0 = 110000*j**4+1800*j*j-4-2500*h*h*delta*delta
    assert -r0/r1 == F(24750000*j**4+405000*j*j-27796,492000*j)
    print("sharp",j)
    k,j = 10*k+33*j,3*k+10*j
