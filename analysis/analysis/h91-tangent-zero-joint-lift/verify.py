# python3 -B - FROZEN_VERIFY.py VERIFY_NINE.py
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from runpy import run_path
import sys

o, n = map(Path, sys.argv[1:])
assert sha256(o.read_bytes()).hexdigest() == "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
assert sha256(n.read_bytes()).hexdigest() == "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"
d = run_path(str(o))
R, M, K, T, pell = (d[k] for k in ("R","M","K","T","powring"))
run_path(str(n))
E, S = 2*(R+M*K), 2*M*T
p, z = 1439, pell(E+S*1010400,1439**4)[1]
q = p**3
assert pell(S*719*p**3,p**4) == (1,0)
e73 = pell(E+S*1010400,4259**2)[1]
assert pell(S,4259**2) == (1,0)
assert (2*(500*e73**4+180*e73**2)+73)%4259**2 == 4259*4017
c, W = 100*z*z+18, 100*z**4+36*z*z+5
assert pow(11,719,p) == p-1 and W%p**2 == 0 and W%p**3

def inv(x, m=p):
    return pow(x,-1,m)

h0, h1, ys = 1296, 280462, 405373908
assert (22*ys*ys+c)%q == 0
k = (9*inv(100,p*p)-z*z*inv(2,p*p)-ys*z*inv(5*h1,p*p))%(p*p)
a = (inv(100)-z*inv(110*h0*ys))%p
b = -inv(50*h0)%p
delta = (a*a-b*b*inv(11))%p
assert (a,b,delta,k//p) == (395,1407,1174,326) and k%p == 0
assert (326+a*1219+b*982)%p == (b*1219+11*a*982)%p == 0
other = (9*inv(100)-z*z*inv(2)+ys*z*inv(5*h0))%p
assert other == 313 and pow(other,719,p) == p-1

y,Y,U = 45379278,1413098,p*959593
assert (U*U-11*Y*Y-25*W)%p**4 == 0
assert (11*y*y+c*inv(2,q)-U)%q == 0
for hp,j,want in ((2454084847,808389013,1),(2880653373,2479460860,7)):
    xi = 2+F(j,p**4+1)
    m = 20*xi/(11-xi*xi)
    d = 10*(11+xi*xi)/(11-xi*xi)
    def rd(t):
        return t.numerator*inv(t.denominator,q)%q
    assert rd(m/d)==hp and hp%p**2==h1 and 25<m*m<50 and 15*m/17>5
    read = (9*inv(50,q)+11*y*y*inv(100,q)
            -(Y+10*y*z)*inv(50*hp,q))%q
    assert read==p*p*want
    if want==1:
        t=y*inv(10*hp,q)%q
        a,b,L=rd(15*m/17),rd(8*m/17),rd(m*d)
        x,w=(a*(z+t)-b*p)%q,(b*(z+t)+a*p)%q
        N,n0,n1=x*x+w*w,a*a+b*b,2*(a*x+b*w)
        E0,E1,E2=100+11*n0,200*z+11*n1,c+11*N
        g1=(n0*E1+n1*E0)*inv(2*L,q)%q
        G=(n0*E2+n1*E1+N*E0-g1*g1)*inv(2*L,q)%q
        assert (x,w,G)==(2367206101,963644778,1285477407)
        assert (N*E2-4-G*G)%q==0
    else:
        assert pow(want,719,p)==p-1
    print("tangent carry",want)
