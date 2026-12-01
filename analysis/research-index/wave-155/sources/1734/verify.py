from fractions import Fraction as Q
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
from runpy import run_path

root = Path(__file__).resolve().parent
for name, digest in [
    ("verify_nine.py", "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"),
    ("verify_frozen.py", "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"),
]:
    path = root/name
    assert sha256(path.read_bytes()).hexdigest() == digest
    src = run_path(str(path))

pell,R,M,K,T = (src[k] for k in ("powring","R","M","K","T"))
B,D = 2017,116*217**3
S = 1009*prod(p**20*(p*p-1) for p in (2,5,7,29,31))
E = 2*(R+M*(K+T*(346+1760575151*S)))
for i,p,c in src["rows"]:
    z = pell(E,p*p)[1]
    assert ((10*i-4)*z*z+i*i+i-1)%(p*p) == p*c
z = pell(E,4259**2)[1]
assert (2*(500*z**4+180*z*z)+73)%4259**2 == 4259*4017

H = 2**8*5**6*7**4*29**4*31**4*B**4
q = D*H
z = pell(E,13*q)[1]
x,w = 3958373336118539342081564437505,3911112059225496106263359515654

def read(x,w):
    N = x*x+w*w
    assert gcd(x,w) == 1 and x%5 == 0 and N%20 == 1
    A,C,L = 11252,3016,507719240
    n,n1 = A*A+C*C,2*(A*x+C*w)
    e0,e1,e2 = 100*B*B+11*n,200*B*z+11*n1,100*z*z+18+11*N
    g1 = Q(n*e1+n1*e0,2*L)
    G = (n*e2+n1*e1+N*e0-g1*g1)/(2*L)
    y,j = Q(97*x+26*w-580*z,217),Q(97*w-26*x,58)
    d = Q(29,217)*(18+11*y*y-j*j)
    assert all(a.denominator == 1 for a in (G,y,j,d)) and G%5 == 0
    F = 11*y**4+18*y*y-4
    err = N*e2-4-G*G
    assert 11*F == (11*y*y+9)**2-125
    assert err == F-d*(d-20*y*z) and err%H == 0
    assert d%10 == (d-20*y*z)%10 == 7
    return tuple(a%13 for a in (y,j,d,F,err))

assert read(x,w) == (6,8,4,2,12)
assert z%13 == 0
# The target coordinate residues (8,4) give (y,j)=(1,4) mod 13.
if w%13 == 0:
    w += q*x
x += q*w*((8-x)*pow(q*w,-1,13)%13)
w += q*x*((4-w)*pow(q*x,-1,13)%13)
assert read(x,w) == (1,4,0,12,12)
print("Protected local pass retained; 13 divides d but not P(y).")
