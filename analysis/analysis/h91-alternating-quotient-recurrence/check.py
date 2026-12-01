from fractions import Fraction as F
from hashlib import sha256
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
ell0 = 2*(R+M*K)
p = 4259**2
z = pell(ell0,p)[1]
assert pell(2*M*T,p) == (1,0)
assert (2*(500*z**4+180*z*z)+73)%p == 4259*4017

def polys(u,v,D):
    C = 4*v*v*D**4
    return (C,0,u*u),(-C,0,1800*v*v*D*D,0,110000*v*v)

def ev(poly,x):
    return sum(c*x**i for i,c in enumerate(poly))

def reciprocal(poly,c):
    m = len(poly)-1
    return tuple(poly[m-i]*c**(m-i) for i in range(m+1))

def advance(x,y,F0,H0):
    assert x*y and ev(F0,y)%x == ev(H0,x)%y == 0
    xp = ev(F0,y)//x
    H1 = reciprocal(H0,F0[0])
    assert xp and ev(H1,xp)%y == 0
    return y,xp,H1,F0

u,v,D,a,b = 4,15,5,1,4
F0,H0 = polys(u,v,D)
P = 9*D*D-50*b*b+550*a*a
root = F(u*u*P*P-ev(H0,a),200*u*v*a*P*D)
assert P == -25 and root == F(13721,600)
x,y = a,P
first = []
for k in range(8):
    x,y,F0,H0 = advance(x,y,F0,H0)
    if k < 2:
        first.append(y)
assert first == [572500,-138694913322363281250000000000]

exponents = []
for steps in range(1,5):
    r = F(2 if (steps-1)%2 == 0 else 4)
    for k in range(steps-2,-1,-1):
        r = F(2 if k%2 == 0 else 4)-1/r
    exponents.append(3-1/r)
assert exponents == [F(5,2),F(17,7),F(29,12),F(99,41)]
print(first,root,exponents)

u,v,D = 171,626,21160425096
F0,H0 = polys(u,v,D)
H1 = reciprocal(H0,F0[0])
Pmax = sum(map(abs,H1))*(10**1000)**4
amax = F0[0]+u*u*Pmax**2
bound = u*u*Pmax**2+sum(map(abs,H0))*amax**4
assert bound < 10**40000 and ell0 > 10000
print("bounded quotient: |Z| < 10^40000")
