from fractions import Fraction as Q
from hashlib import sha256
from math import gcd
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
period = 166385151305747147238212506744998631080000
for q,z0 in [(16,0),(5,3),(29,0)]:
    assert pell(E,q)[1] == z0 and pell(S,q) == (1,0)
for i,p,c in src["rows"]:
    z = pell(E,p*p)[1]
    assert ((10*i-4)*z*z+i*i+i-1)%(p*p) == p*c
    assert pell(S*period,p*p) == (1,0)
z = pell(E,4259**2)[1]
assert (2*(500*z**4+180*z*z)+73)%4259**2 == 4259*4017
assert pell(S*period,4259**2) == (1,0)

A,C,B,L = 11252,3016,2017,507719240
y,j,d = 1000427,3318041,-9628
assert d == Q(29,217)*(18+11*y*y-j*j) and abs(d) <= 10*y
m = 10085*20*58*j
assert pell(S*period,m) == (1,0)
z = pell(E,m)[1]
u,v = 217*y+580*z,58*j
x,w = Q(97*u-26*v,10085),Q(26*u+97*v,10085)
assert (z,x,w) == (11355658816608,63348476061155,16980005876664)
assert gcd(int(x),int(w)) == 1 and x%5 == 0 and (x*x+w*w)%20 == 1

n,n1,N = A*A+C*C,2*(A*x+C*w),x*x+w*w
e0,e1,e2 = 100*B*B+11*n,200*B*z+11*n1,100*z*z+18+11*N
g1 = (n*e1+n1*e0)/(2*L)
G = (n*e2+n1*e1+N*e0-g1*g1)/(2*L)
a,b,g,c0,k = Q(251720,2017),Q(168186,2017),Q(276892,10085),Q(226548,10085),Q(84093,10085)
assert g-b*b/(4*(a-55)) > Q(5,2) and k < 9 and c0 > 0
assert G.denominator == 1 and G == a*z*z+b*y*z+g*y*y+c0-k*d
F = 11*y**4+18*y*y-4
assert N*e2-4-G*G == F-d*d+20*y*d*z
assert E > 3*y.bit_length() and F-d*d+20*y*d*y**3 < 0
print("Infinite protected chart verified; every nonnegative square root excluded.")
