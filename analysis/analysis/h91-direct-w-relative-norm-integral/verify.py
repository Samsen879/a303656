from hashlib import sha256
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

def add(u,v):
    return tuple(a+b for a,b in zip(u,v))

def mul(u,v):
    a,b = u
    c,d = v
    return a*c-3*b*d, a*d+b*c+b*d

def beta(z):
    return -4*z*z-2, 6*z*z+1

def W(z):
    return 100*z**4+36*z*z+5

assert add(mul((1,1),(1,1)),mul((2,-1),(2,-1))) == (-1,0)
z = 1188
a,b,c,d = 261,-40,-1676,-1685
assert add(mul((a,b),(a,b)),mul((c,d),(c,d))) == beta(z)
gx = a*a-c*c+a*b-c*d+3*(b*b-d*d)
gy = 2*a*c+a*d+b*c+6*b*d
assert (gx,gy) == (-14088230,-843217)
assert gx*gx+gy*gy == W(z)

pell,R,M,K,T = (src[k] for k in ("powring","R","M","K","T"))
E = 2*(R+M*(K+712015*T))
p,q = 1439,1439**2
z = pell(E,q)[1]
a,b = beta(z)
assert z == 1183763 and W(z)%q == 271*p
for r,val in [(737079,308*p),(1333643,294524)]:
    assert (r*r-r+3)%q == 0 and (a+b*r)%q == val
assert 294524%p == 968 and p%4 == 3
for i,p,c in src["rows"]:
    z = pell(E,p*p)[1]
    assert ((10*i-4)*z*z+i*i+i-1)%(p*p) == p*c
z = pell(E,4259**2)[1]
assert (2*(500*z**4+180*z*z)+73)%4259**2 == 4259*4017
print("Integral relative norm verified; frozen oriented valuation one.")
