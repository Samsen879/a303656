from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from runpy import run_path
from sys import argv

f = run_path(argv[1])
E,S,BASE,pell,W = (f[k] for k in ("E","S","BASE","pell","W"))
assert sha256(repr((E,S,BASE)).encode("ascii")).hexdigest() == (
    "9b254a4e3e28856666a9993ff6d4da89c555ead21e78852a1a4f4af3fe936d31")

def mul(z,w):
    a,b = z
    c,d = w
    return a*c-11*b*d,a*d+b*c

def norm(z):
    a,b = z
    return a*a+11*b*b

u = (-178,40)
plus,minus = (-176,40),(-180,40)
delta = mul(plus,minus)
assert delta == (14080,-14240)
ns = [norm(z) for z in (plus,minus,delta)]
assert ns == [48576,50000,2428800000]
assert all(isqrt(n)**2 != n for n in ns)
assert norm(u) == 222**2 and 2**8 > 223 and 11 > 9

def trace_power(w,k):
    a,b = (2,0),w
    for _ in range(k-1):
        c,d = mul(w,b)
        a,b = b,(c-a[0],d-a[1])
    return b

points = [(F(a,2),F(b,2)) for a in range(-15,16) for b in range(-4,5)
          if b and (a-b)%2==0 and a*a+11*b*b<256]
assert len(points) == 104
assert trace_power((1,1),3) == (-35,-11) and (1,1) in points
assert all(trace_power(w,k) != u for w in points for k in (3,5,7))
print("104 traces, cube/fifth/seventh roots excluded")

p,T = 3061,1531
assert p%4==1 and pow(250,(p-1)//2,p)==p-1
assert pell(2*S*T,p)==(1,0)
roots = []
for t in (208,477,771,1445):
    x,z = pell(2*(E+S*t),p)
    assert (x*x-250*z*z)%p==1
    assert (4*x*x+712*x+49284)%p==0
    assert W(pell(E+S*t,p)[1])%p==0
    roots.append((x,z))
assert roots == [(2357,603),(2357,2458),(526,3016),(526,45)]
assert W(pell(E,p)[1])%p==2599
print("frozen norm-one torus specialization",roots)

p = 1439
assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
assert W(pell(E+S*205,p*p)[1])%(p*p)==276*p
assert W(pell(E+S*1010400,p**3)[1])%(p**3)==757*p*p
print("literal frozen valuations at 1439",1,2)