from hashlib import sha256
from pathlib import Path
from runpy import run_path

base = Path(__file__).resolve().parent
for name, digest in [
    ("verify_nine.py", "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"),
    ("verify_frozen.py", "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"),
]:
    path = base/name
    assert sha256(path.read_bytes()).hexdigest() == digest
    src = run_path(str(path))

z,u,v = 1188,843217,14088230
A,W = 100*z*z+18,100*z**4+36*z*z+5
D,H = A//2+5*u,5*v
x,s = 155,8663
w,rw = divmod(x*H-2*s,D)
t,rt = divmod(s*H-22*x,D)
assert rw == rt == 0
N,c = x*x+w*w,x*s+w*t
assert (x,w,s,t,N,c) == (155,146,8663,8160,45341,2534125)
assert x*t-w*s == 2 and s*s+t*t == 11*N+A
assert x%5 == 0 and N%20 == 1 and c*c == N*(11*N+A)-4
assert u*u+v*v == W
assert (u-2*v)**2+(2*u+v)**2 == 500*z**4+180*z*z+25

pell,R,M,K,T = (src[k] for k in ("powring","R","M","K","T"))
E = 2*(R+M*(K+205*T))
p = 1439
z = pell(E,p*p)[1]
assert (z,(100*z**4+36*z*z+5)%(p*p)) == (1847142,276*p)
for i,p,c in src["rows"]:
    z = pell(E,p*p)[1]
    assert ((10*i-4)*z*z+i*i+i-1)%(p*p) == p*c
z = pell(E,4259**2)[1]
assert (2*(500*z**4+180*z*z)+73)%4259**2 == 4259*4017
print("Auxiliary +25 verified; frozen phase 205 excluded at every height.")
