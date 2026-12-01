from fractions import Fraction as Q
from hashlib import sha256
from math import gcd, lcm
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
E,S = 2*(R+M*K),2*M*T
for q,z in [(16,0),(5,3),(29,0)]:
    assert pell(E,q)[1] == z and pell(S,q) == (1,0)
for i,p,c in src["rows"]:
    z = pell(E,p*p)[1]
    assert ((10*i-4)*z*z+i*i+i-1)%(p*p) == p*c
z = pell(E,4259**2)[1]
assert (2*(500*z**4+180*z*z)+73)%4259**2 == 4259*4017

A,C,B,L,D = 11252,3016,2017,507719240,116*217**3
x = 3674997037289195228931098888365548840102514234375
w = 3347057996213749631301567785688426209626962750466
H = 2**8*3**3*5**6*7**4*11**3*29**4*31**4*B**4
U = lcm(D*B*H,abs(A*w-C*x))
z = pell(E,B*U)[1]
# Actual coordinates are (x,w)+(A,C)*(Z-z)/B.
N = x*x+w*w
assert gcd(x,w) == 1 and x%5 == 0 and N%20 == 1
n,n1 = A*A+C*C,2*(A*x+C*w)
e0,e1,e2 = 100*B*B+11*n,200*B*z+11*n1,100*z*z+18+11*N
g1 = Q(n*e1+n1*e0,2*L)
G = (n*e2+n1*e1+N*e0-g1*g1)/(2*L)
f = N*e2-4
assert G.denominator == 1 and G%5 == G%29 == 0
assert (z%B**4,G%B**4) == (5759815159645,7968666425381)
err = f-(G+10)**2
assert err%H == 0 and (err%B**5)//B**4 == 49
assert ((f-(G-5)**2)%16,(f-(G+5)**2)%16,(f-(G-10)**2)/25%5) == (5,9,1)
assert not any((11*y**4+18*y*y-229)%29 == 0 for y in range(29))
print("r=10 joint pass; next digit 49; protected controls verified")
