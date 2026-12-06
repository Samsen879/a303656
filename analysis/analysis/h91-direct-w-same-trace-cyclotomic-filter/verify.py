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
B = S//gcd(E,S)

def g(t):
    return t*t+356*t+49284

def W(z):
    return 100*z**4+36*z*z+5

def trace(t,n,q):
    a,b = 2%q,t%q
    for bit in bin(n)[2:]:
        aa,ab,bb = (a*a-2)%q,(a*b-t)%q,(b*b-2)%q
        a,b = (aa,ab) if bit == "0" else (ab,bb)
    return a

def packet(m,t,q):
    h = (m-1)//2
    return (trace(t,h+1,q)-trace(t,h,q))*pow(t-2,-1,q)%q

for p,n,e,d,r,z0,tr,w0 in [
    (587,293,70,293,195,578,583,407),
    (823,824,272,103,793,68,388,283),
]:
    assert pell(n,p) == (1,0)
    for prime in ((293,) if p == 587 else (2,103)):
        assert pell(n//prime,p) != (1,0)
    n0 = n
    while gcd(n0,B) > 1:
        n0 //= gcd(n0,B)
    assert (e%n0,(e-E)%(n//n0),n//gcd(e,n)) == (0,0,d)
    assert g(r)%p == packet(d,r,p) == 0
    assert trace(r,d,p) == 2 and trace(r,1,p) != 2
    z = pell(e,p)[1]
    assert (z,(2+1000*z*z)%p,W(z)%p) == (z0,tr,w0)

p,m,t = 1439,719,712015
q,a = p*p,E+S*t
assert a%p == 0 and a%m == 37 and pell(m*a,q) == (1,0)
z = pell(a,q)[1]
tr = (2+1000*z*z)%q
assert (z,tr,W(z)%q) == (1183763,1789561,271*p)
for r,v in [(985914,592),(1084451,868)]:
    assert g(r)%q == 0 and (2*r+356)%p
    assert packet(m,r,q) == v*p
assert tr%p == 884 and packet(m,tr,q) == 0

for i,p,c in src["rows"]:
    z = pell(a,p*p)[1]
    assert ((10*i-4)*z*z+i*i+i-1)%(p*p) == p*c
z = pell(a,4259**2)[1]
assert (2*(500*z**4+180*z*z)+73)%4259**2 == 4259*4017
print("Same-trace controls verified; the frozen phase has v_1439(W)=1.")
