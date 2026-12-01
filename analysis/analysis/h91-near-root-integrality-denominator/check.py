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

B,z0,a,b,L = 901,782,5130,2736,123745176
X,Y = 1509241678565230807268500577701466910,1448714210346302573535916870300023073
den,det = 8*L**3,abs(8*X-15*Y)
Q0 = lcm(B*det,B*den*857**2,B*961147000,4259**2)
Q = lcm(Q0,B*31)
n0 = a*a+b*b
h = F(n0,L)
D = n0*h.denominator
aux = 31*Q0*B*D*h.numerator

def period(m):
    result = 1
    for p in (2,3,5,7,11,17,19,23,29,31,53,131,313,857,4259,
              29572183,181669177149495966627439):
        power = 1
        while m%p == 0:
            power *= p
            m //= p
        result = lcm(result,power*(p*p-1))
    assert m == 1
    return result

A,H = period(Q),period(aux)
assert pell(2*M*T*A,Q) == (1,0)
assert pell(H,aux,11,(10,3)) == (1,0)
z = pell(2*(R+M*K),Q)[1]
assert z%B == z0 and z%31 == 0
assert (2*(500*z**4+180*z*z)+73)%4259**2 == 4259*4017

V = (z-z0)//B
xx,yy = X+60*Q0,Y+3132*Q0
tau = F(B*(a*xx+b*yy),n0)-z0
j,kappa = h*tau,F(B*(a*yy-b*xx),n0)
J,K0 = D*j,D*kappa
assert J.denominator == K0.denominator == 1 and int(J)%31 == 0
assert int(K0)*pow(D,-1,31)%31 == 28
assert gcd(31,2*D*h.denominator) == 1
delta = F(9,50)-kappa*kappa+11*j*j
assert j > 1 and kappa > 0 and delta < 0

x,w = a*V+xx,b*V+yy
assert x%5 == 0
N = x*x+w*w
f = N*(100*z*z+18+11*N)-4
assert N%20 == 1 and f%25 == 0
assert [f//25%m for m in (8,5,11,29)] == [1,1,3,1]
assert (f%23,4*f%131,f%31,N%31) == (12,84,10,7)
assert pow(10,15,31) == 1

n1,n2 = 2*(a*xx+b*yy),xx*xx+yy*yy
e0,e1,e2 = 100*B*B+11*n0,200*B*z0+11*n1,100*z0*z0+18+11*n2
assert n0*e0 == L*L
g1 = F(n0*e1+n1*e0,2*L)
g0 = (n0*e2+n1*e1+n2*e0-g1*g1)/(2*L)
G = L*V*V+g1*V+g0
assert G.denominator == 1 and int(G)%31 == 24
residual = 10000*h*j*delta*z+110000*j**4+1800*j*j-4-2500*h*h*delta*delta
assert f-G*G == residual
u,v = h.as_integer_ratio()
P = 50*D*D*delta
assert P.denominator == 1
assert int(residual*v*v*D**4)%31 == (-4*v*v*D**4-u*u*int(P)**2)%31 == 11
print("31:",f%31,int(G)%31,int(residual*v*v*D**4)%31)
