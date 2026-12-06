from fractions import Fraction as Q
from hashlib import sha256
from math import gcd, isqrt, lcm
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
E,step = 2*(R+M*K),2018*2*M*T
assert E > 2_000_000
assert pell(E,201700)[1] == 48408 and pell(step,201700) == (1,0)
for p in (7,29,31):
    assert pell(E,p)[1] == 0 and pell(step,p) == (1,0)

y,j0,q = -27,1696304,43768900
def coords(z,j):
    mu,J = 217*y+580*z,58*j
    x,w = 97*mu-26*J,26*mu+97*J
    assert x%10085 == w%10085 == 0
    return x//10085,w//10085

assert coords(48408,j0) == (16345,1018666)
assert (18+11*y*y-j0*j0)%217 == 0
for p in (2,5,7,29,31,2017):
    zp = pell(E,p)[1]
    assert (217*y+580*zp)%p or ((58*j0)%p and q%p == 0)

m = lcm(201700,4259**2,*(p*p for _,p,_ in src["rows"]))
z = pell(E,m)[1] + m*10**20
for i,p,c in src["rows"]:
    assert ((10*i-4)*z*z+i*i+i-1)%(p*p) == p*c
    assert pell(step,p*p) == (1,0)
assert (2*(500*z**4+180*z*z)+73)%4259**2 == 4259*4017
assert pell(step,4259**2) == (1,0)

j_floor = isqrt(8037+117180*z//29)
j = j0+q*((j_floor+1-j0+q-1)//q)
x,w = coords(z,j)
assert gcd(x,w) == 1 and x%5 == 0 and (x*x+w*w)%20 == 1

A,C,B,L = 11252,3016,2017,507719240
n,n1,N = A*A+C*C,2*(A*x+C*w),x*x+w*w
e0,e1,e2 = 100*B*B+11*n,200*B*z+11*n1,100*z*z+18+11*N
g1 = Q(n*e1+n1*e0,2*L)
G = (n*e2+n1*e1+N*e0-g1*g1)/(2*L)
d = Q(29,217)*(18+11*y*y-j*j)
f = N*e2-4
assert G.denominator == d.denominator == 1 and G%5 == 0
assert f-G*G == 11*y**4+18*y*y-4-d*(d-20*y*z)
assert abs(d)>300*z and abs(f-G*G)<100*z*z and isqrt(f)**2!=f
print("Second band verified; protected auxiliary target bits:", z.bit_length())
